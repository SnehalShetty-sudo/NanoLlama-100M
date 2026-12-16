"""
NanoLlama inference server (FastAPI) + web front end.

Run from the slm-v2 folder:
    python server.py                                   # loads slm_checkpoints/pilot_200M_step61035.pt
    python server.py --checkpoint slm_checkpoints/x.pt # any checkpoint saved by slm_scripts/train_pilot.py
Then open http://127.0.0.1:8000

What this file adds on top of the existing code (the model itself is NOT changed):
  * Loads DecoderTransformer from slm_scripts/benchmark_throughput.py.
  * KV-cached decoding (forward_cached) that reuses the model's own weights and submodules.
    At startup it is checked against the plain model forward; if the two disagree the server
    falls back to the plain (uncached) forward and says so in /api/info.
  * Context window guard: prompts are cut to the last 511 tokens, and when generation reaches
    512 positions the context is re-encoded from the last 256 tokens (RoPE tables stop at 512).
  * UTF-8 safe streaming: the text sent to the browser is decoded from all generated ids,
    holding back an incomplete multi-byte character until its last byte arrives.
  * Endpoints: /api/info, /api/tokenize, /api/generate (streamed), /api/score, /api/training.
"""
import argparse
import json
import math
import os
import queue
import sys
import threading
import time

import torch
import torch.nn.functional as F

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
if BASE_DIR not in sys.path:
    sys.path.append(BASE_DIR)

from slm_scripts.benchmark_throughput import DecoderTransformer, apply_rotary_emb  # noqa: E402
from tokenizers import Tokenizer  # noqa: E402

from fastapi import FastAPI, Request  # noqa: E402
from fastapi.responses import FileResponse, JSONResponse, StreamingResponse  # noqa: E402
from fastapi.staticfiles import StaticFiles  # noqa: E402
from starlette.concurrency import run_in_threadpool  # noqa: E402
from pydantic import BaseModel, Field  # noqa: E402

# Same table as scripts/train_pilot.py, app.py and scripts/generate.py
SIZE_CONFIGS = {
    'test': dict(d_model=64, n_layers=1, n_heads=4, d_ff=256),
    '10M': dict(d_model=256, n_layers=4, n_heads=4, d_ff=680),
    '100M': dict(d_model=768, n_layers=11, n_heads=12, d_ff=2048),
    '200M': dict(d_model=1024, n_layers=14, n_heads=16, d_ff=2752),
}
MAX_CTX = 512          # RoPE tables in CausalSelfAttention are built for 512 positions
SHIFT_KEEP = 256       # tokens kept when the window is full during generation
WEB_DIR = os.path.join(BASE_DIR, 'slm_web')


# ----------------------------------------------------------------------------------------
# Byte-level display helper: shows partial UTF-8 tokens as hex bytes instead of U+FFFD
# ----------------------------------------------------------------------------------------
def _bytes_to_unicode():
    bs = list(range(ord('!'), ord('~') + 1)) + list(range(ord('¡'), ord('¬') + 1)) + list(range(ord('®'), ord('ÿ') + 1))
    cs = bs[:]
    n = 0
    for b in range(256):
        if b not in bs:
            bs.append(b)
            cs.append(256 + n)
            n += 1
    return {chr(c): b for b, c in zip(bs, cs)}


BYTE_DECODER = _bytes_to_unicode()


class Engine:
    def __init__(self, checkpoint_path, model_size=None, device=None, use_kv_cache=True):
        self.device = torch.device(device or ('cuda' if torch.cuda.is_available() else 'cpu'))
        t0 = time.time()
        ckpt = torch.load(checkpoint_path, map_location='cpu', weights_only=False)
        state = ckpt['model_state_dict'] if 'model_state_dict' in ckpt else ckpt
        ck_args = ckpt.get('args') if isinstance(ckpt, dict) else None

        size = model_size or getattr(ck_args, 'model_size', None)
        if size is None:
            name = os.path.basename(checkpoint_path)
            size = next((s for s in ['200M', '100M', '10M', 'test'] if s in name), None)
        if size not in SIZE_CONFIGS:
            raise SystemExit(f'Could not tell the model size of {checkpoint_path}. Pass --model_size (one of {list(SIZE_CONFIGS)}).')
        cfg = dict(SIZE_CONFIGS[size])

        # Cross-check the size table against the tensors actually stored in the checkpoint.
        emb = state['embed_tokens.weight']
        n_layers_ckpt = len({k.split('.')[1] for k in state if k.startswith('layers.')})
        found = dict(d_model=emb.shape[1], n_layers=n_layers_ckpt, d_ff=state['layers.0.mlp.w1.weight'].shape[0])
        for k, v in found.items():
            if cfg[k] != v:
                raise SystemExit(f'Checkpoint does not match size "{size}": {k} is {v} in the file, {cfg[k]} in the table.')
        vocab_size = emb.shape[0]

        self.model = DecoderTransformer(vocab_size=vocab_size, max_seq_len=MAX_CTX, **cfg)
        self.model.load_state_dict(state)
        self.model.to(self.device).eval()
        self.load_seconds = time.time() - t0

        self.tokenizer = Tokenizer.from_file(os.path.join(BASE_DIR, 'slm_tokenizer', 'slm_v2_tokenizer.json'))
        self.eos_id = self.tokenizer.token_to_id('<|eos|>')
        self.size, self.cfg, self.vocab_size = size, cfg, vocab_size
        self.checkpoint_file = os.path.basename(checkpoint_path)
        self.ckpt_step = ckpt.get('step') if isinstance(ckpt, dict) else None
        self.ckpt_loss = ckpt.get('loss') if isinstance(ckpt, dict) else None
        self.ckpt_args = vars(ck_args) if ck_args is not None else None
        self.lock = threading.Lock()
        self.cancel_event = threading.Event()

        self.kv_cache = False
        self.kv_check = None
        if use_kv_cache:
            self.kv_check = self._verify_kv_cache()
            self.kv_cache = self.kv_check['passed']
        self.position_check = self._position_check()

    # ---------------------------------------------------------------- model forward passes
    @torch.inference_mode()
    def forward_full(self, ids):
        """Plain forward of the unmodified model. ids: (1, S). Returns logits of the last position."""
        return self.model(ids)[:, -1, :].float()

    @torch.inference_mode()
    def forward_cached(self, ids, cache, start_pos):
        """Same computation as DecoderTransformer.forward, but keeps each layer's K and V
        so later steps only process the new token. Uses the model's own modules and weights."""
        m = self.model
        x = m.embed_tokens(ids)
        B, S, D = x.shape
        new_cache = []
        for i, layer in enumerate(m.layers):
            attn = layer.attn
            h = layer.norm1(x)
            q, k, v = attn.qkv_proj(h).chunk(3, dim=-1)
            q = q.view(B, S, attn.n_heads, attn.head_dim)
            k = k.view(B, S, attn.n_heads, attn.head_dim)
            v = v.view(B, S, attn.n_heads, attn.head_dim).transpose(1, 2)
            q, k = apply_rotary_emb(q, k, attn.freqs_cis[start_pos:start_pos + S].to(x.device))
            q, k = q.transpose(1, 2), k.transpose(1, 2)
            if cache is not None:
                k = torch.cat([cache[i][0], k], dim=2)
                v = torch.cat([cache[i][1], v], dim=2)
            new_cache.append((k, v))
            # Prefill (start_pos == 0, several tokens): causal mask. One new token: sees everything before it.
            out = F.scaled_dot_product_attention(q, k, v, is_causal=(cache is None and S > 1))
            out = out.transpose(1, 2).contiguous().view(B, S, D)
            x = x + attn.out_proj(out)
            x = x + layer.mlp(layer.norm2(x))
        x = m.norm_final(x[:, -1:, :])
        return m.lm_head(x)[:, -1, :].float(), new_cache

    def _verify_kv_cache(self):
        g = torch.Generator().manual_seed(0)
        ids = torch.randint(4, min(self.vocab_size, self.tokenizer.get_vocab_size()), (1, 24), generator=g).to(self.device)
        logits, cache = self.forward_cached(ids[:, :16], None, 0)
        worst = (logits - self.forward_full(ids[:, :16])).abs().max().item()
        for t in range(16, 24):
            logits, cache = self.forward_cached(ids[:, t:t + 1], cache, t)
            worst = max(worst, (logits - self.forward_full(ids[:, :t + 1])).abs().max().item())
        tol = 1e-3 if self.device.type == 'cpu' else 5e-2
        return {'max_abs_diff': worst, 'tolerance': tol, 'passed': worst <= tol}

    @torch.inference_mode()
    def _position_check(self):
        """Same idea as scripts/test_rope.py, on the loaded weights: same last token, context order swapped."""
        enc = self.tokenizer.encode(' cat dog sat')
        a, b, c = (enc.ids + [5, 6, 7])[:3]
        l1 = self.model(torch.tensor([[a, b, c]], device=self.device))[0, -1].float()
        l2 = self.model(torch.tensor([[b, a, c]], device=self.device))[0, -1].float()
        return {'max_abs_diff': (l1 - l2).abs().max().item()}

    # ---------------------------------------------------------------- tokenizer helpers
    def piece(self, token_id):
        """Readable text of one token. Tokens holding part of a multi-byte character are shown as hex bytes."""
        s = self.tokenizer.decode([token_id], skip_special_tokens=False)
        if '�' in s or s == '':
            raw = self.tokenizer.id_to_token(token_id)
            if raw is None:
                return f'<id {token_id}>'
            if raw.startswith('<|') and raw.endswith('|>'):
                return raw
            try:
                bs = bytes(BYTE_DECODER[ch] for ch in raw)
                txt = bs.decode('utf-8')
                return txt
            except (KeyError, UnicodeDecodeError):
                try:
                    bs = bytes(BYTE_DECODER[ch] for ch in raw)
                    return ''.join(f'<{b:02X}>' for b in bs)
                except KeyError:
                    return raw
        return s

    def tokenize(self, text):
        enc = self.tokenizer.encode(text)
        out = []
        for tid, (s, e) in zip(enc.ids, enc.offsets):
            out.append({'id': tid, 'start': s, 'end': e, 'piece': self.piece(tid)})
        return out

    # ---------------------------------------------------------------- sampling
    @staticmethod
    def process_logits(logits, history, temperature, top_k, top_p, rep_penalty):
        """Same steps and order as stream_generate() in app.py: temperature, repetition penalty, top-k, top-p."""
        l = logits / max(temperature, 1e-5)
        if rep_penalty != 1.0 and history:
            idx = torch.tensor(sorted(set(history)), device=l.device)
            vals = l[idx]
            l[idx] = torch.where(vals > 0, vals / rep_penalty, vals * rep_penalty)
        if top_k > 0:
            v, _ = torch.topk(l, min(top_k, l.size(-1)))
            l[l < v[-1]] = -float('inf')
        if top_p < 1.0:
            sorted_logits, sorted_idx = torch.sort(l, descending=True)
            cum = torch.cumsum(F.softmax(sorted_logits, dim=-1), dim=-1)
            remove = cum > top_p
            remove[1:] = remove[:-1].clone()
            remove[0] = False
            l[sorted_idx[remove]] = -float('inf')
        return l

    def generate_events(self, p, out_q):
        """Runs in a worker thread. Puts event dicts on out_q; stops early if cancel_event is set."""
        cancel = self.cancel_event
        try:
            prompt_ids = self.tokenizer.encode(p.prompt).ids
            if not prompt_ids:
                out_q.put({'type': 'error', 'message': 'Type a prompt first.'})
                return
            truncated = 0
            if len(prompt_ids) > MAX_CTX - 1:
                truncated = len(prompt_ids) - (MAX_CTX - 1)
                prompt_ids = prompt_ids[-(MAX_CTX - 1):]
            out_q.put({'type': 'start', 'prompt_tokens': len(prompt_ids), 'prompt_truncated': truncated,
                       'kv_cache': self.kv_cache})

            gen = torch.Generator(device='cpu')
            gen.manual_seed(int(p.seed) if p.seed is not None else int(time.time() * 1000) % (2 ** 31))
            all_ids = list(prompt_ids)
            new_ids, emitted = [], ''
            t_start = time.time()
            cache, pos = None, 0

            def prefill(ids):
                x = torch.tensor([ids], dtype=torch.long, device=self.device)
                if self.kv_cache:
                    return self.forward_cached(x, None, 0)
                return self.forward_full(x), None

            logits, cache = prefill(all_ids)
            pos = len(all_ids)
            first_token_s = None

            for i in range(p.max_new_tokens):
                if cancel.is_set():
                    out_q.put({'type': 'stopped'})
                    break
                raw = logits[0]
                probs = F.softmax(raw, dim=-1)
                top_p_vals, top_ids = torch.topk(probs, 8)
                if p.greedy:
                    proc = self.process_logits(raw.clone(), all_ids, 1.0, 0, 1.0, p.rep_penalty)
                    nxt = int(torch.argmax(proc))
                else:
                    proc = self.process_logits(raw.clone(), all_ids, p.temperature, p.top_k, p.top_p, p.rep_penalty)
                    sp = F.softmax(proc, dim=-1)
                    nxt = int(torch.multinomial(sp.cpu(), 1, generator=gen))
                kept = int(torch.isfinite(proc).sum())
                all_ids.append(nxt)
                new_ids.append(nxt)

                full = self.tokenizer.decode(new_ids)
                stable = full.rstrip('�')
                delta = ''
                if stable.startswith(emitted):      # normal case; otherwise the 'done' event carries the full text
                    delta = stable[len(emitted):]
                    emitted = stable
                if first_token_s is None:
                    first_token_s = time.time() - t_start
                out_q.put({
                    'type': 'token', 'index': i, 'id': nxt, 'piece': self.piece(nxt), 'text': delta,
                    'prob': float(probs[nxt]), 'candidates': kept,
                    'alts': [{'id': int(t), 'piece': self.piece(int(t)), 'prob': float(v)} for v, t in zip(top_p_vals, top_ids)],
                })
                if p.stop_at_eos and nxt == self.eos_id:
                    break
                if i == p.max_new_tokens - 1:
                    break
                # next step
                if pos >= MAX_CTX:
                    all_ids_window = all_ids[-SHIFT_KEEP:]
                    out_q.put({'type': 'context_shift', 'kept': len(all_ids_window)})
                    logits, cache = prefill(all_ids_window)
                    pos = len(all_ids_window)
                elif self.kv_cache:
                    logits, cache = self.forward_cached(torch.tensor([[nxt]], device=self.device), cache, pos)
                    pos += 1
                else:
                    window = all_ids[-MAX_CTX:]
                    logits = self.forward_full(torch.tensor([window], device=self.device))
                    pos = len(window)

            full = self.tokenizer.decode(new_ids)
            if len(full) > len(emitted) and full.startswith(emitted):
                out_q.put({'type': 'flush', 'text': full[len(emitted):]})
            elapsed = time.time() - t_start
            out_q.put({'type': 'done', 'tokens': len(new_ids), 'seconds': elapsed,
                       'tokens_per_second': len(new_ids) / max(elapsed, 1e-6),
                       'first_token_seconds': first_token_s, 'text': full})
        except Exception as e:  # surface errors to the page instead of hanging it
            out_q.put({'type': 'error', 'message': f'{type(e).__name__}: {e}'})
        finally:
            out_q.put(None)

    @torch.inference_mode()
    def score(self, text):
        """Probability the model gave to each actual token of `text`. Input starts with <|eos|>,
        which is what the model saw before every new document during training."""
        enc = self.tokenizer.encode(text)
        ids, offs = enc.ids, enc.offsets
        cut = 0
        if len(ids) > MAX_CTX - 1:
            cut = len(ids) - (MAX_CTX - 1)
            ids, offs = ids[:MAX_CTX - 1], offs[:MAX_CTX - 1]
        if not ids:
            return {'tokens': [], 'mean_loss': None}
        x = torch.tensor([[self.eos_id] + ids], device=self.device)
        logits = self.model(x)[0, :-1].float()            # prediction for each real token
        logp = F.log_softmax(logits, dim=-1)
        target = torch.tensor(ids, device=self.device)
        tok_logp = logp.gather(1, target[:, None])[:, 0]
        ranks = (logits > logits.gather(1, target[:, None])).sum(dim=1) + 1
        top3_v, top3_i = torch.topk(logp.exp(), 3, dim=-1)
        toks = []
        for j, tid in enumerate(ids):
            toks.append({'id': tid, 'start': offs[j][0], 'end': offs[j][1], 'piece': self.piece(tid),
                         'prob': float(tok_logp[j].exp()), 'rank': int(ranks[j]),
                         'top': [{'piece': self.piece(int(t)), 'prob': float(v)} for v, t in zip(top3_v[j], top3_i[j])]})
        mean_loss = float(-tok_logp.mean())
        return {'tokens': toks, 'mean_loss': mean_loss, 'perplexity': math.exp(mean_loss),
                'uniform_loss': math.log(self.vocab_size), 'truncated': cut}

    def info(self):
        m = self.model
        groups = {'embedding': 0, 'attention': 0, 'mlp': 0, 'norm': 0}
        for name, prm in m.named_parameters():   # tied weight is listed once (as embed_tokens)
            if name.startswith('embed_tokens'):
                groups['embedding'] += prm.numel()
            elif '.attn.' in name:
                groups['attention'] += prm.numel()
            elif '.mlp.' in name:
                groups['mlp'] += prm.numel()
            else:
                groups['norm'] += prm.numel()
        L = self.cfg['n_layers']
        tok_vocab = self.tokenizer.get_vocab_size()
        return {
            'model': {**self.cfg, 'size': self.size, 'vocab_size': self.vocab_size, 'head_dim': self.cfg['d_model'] // self.cfg['n_heads'],
                      'max_seq_len': MAX_CTX, 'rope_theta': 10000.0,
                      'tied_embeddings': m.lm_head.weight is m.embed_tokens.weight,
                      'total_params': sum(p.numel() for p in m.parameters()), 'params': groups,
                      'per_layer': {'attention': groups['attention'] // L, 'mlp': groups['mlp'] // L,
                                    'norm': (groups['norm'] - self.cfg['d_model']) // L}},
            'tokenizer': {'vocab_size': tok_vocab, 'unused_model_rows': self.vocab_size - tok_vocab,
                          'special_tokens': {t: self.tokenizer.token_to_id(t) for t in ['<|pad|>', '<|bos|>', '<|eos|>', '<|unk|>']}},
            'checkpoint': {'file': self.checkpoint_file, 'step_index': self.ckpt_step,
                           'steps_completed': (self.ckpt_step + 1) if isinstance(self.ckpt_step, int) else None,
                           'last_batch_loss': self.ckpt_loss, 'args': self.ckpt_args},
            'runtime': {'device': str(self.device), 'torch': torch.__version__, 'threads': torch.get_num_threads(),
                        'kv_cache': self.kv_cache, 'kv_cache_check': self.kv_check,
                        'position_check': self.position_check, 'load_seconds': self.load_seconds},
        }


# ----------------------------------------------------------------------------------------
# HTTP layer
# ----------------------------------------------------------------------------------------
class GenerateRequest(BaseModel):
    prompt: str
    max_new_tokens: int = Field(80, ge=1, le=1024)
    temperature: float = Field(0.75, ge=0.05, le=2.0)
    top_k: int = Field(40, ge=0, le=1000)
    top_p: float = Field(0.9, gt=0.0, le=1.0)
    rep_penalty: float = Field(1.15, ge=1.0, le=2.0)
    greedy: bool = False
    seed: int | None = None
    stop_at_eos: bool = True


class TextRequest(BaseModel):
    text: str = Field(..., max_length=20000)


def create_app(engine: Engine) -> FastAPI:
    app = FastAPI(title='NanoLlama')

    @app.get('/api/info')
    def api_info():
        return engine.info()

    @app.post('/api/tokenize')
    def api_tokenize(req: TextRequest):
        toks = engine.tokenize(req.text)
        return {'tokens': toks, 'characters': len(req.text), 'count': len(toks)}

    @app.post('/api/score')
    def api_score(req: TextRequest):
        with engine.lock:
            return engine.score(req.text)

    @app.get('/api/training')
    def api_training():
        path = os.path.join(WEB_DIR, 'training_history.json')
        if not os.path.exists(path):
            return JSONResponse({'error': 'slm_web/training_history.json not found'}, status_code=404)
        return FileResponse(path, media_type='application/json')

    @app.post('/api/generate')
    async def api_generate(req: GenerateRequest, request: Request):
        # One generation at a time: a new request stops the previous one.
        engine.cancel_event.set()
        acquired = await run_in_threadpool(engine.lock.acquire, True, 30)
        if not acquired:
            return JSONResponse({'error': 'The model is busy. Try again in a moment.'}, status_code=503)
        engine.cancel_event = threading.Event()
        cancel = engine.cancel_event
        q: queue.Queue = queue.Queue()

        def worker():
            try:
                engine.generate_events(req, q)
            finally:
                engine.lock.release()

        threading.Thread(target=worker, daemon=True).start()

        async def stream():
            try:
                while True:
                    try:
                        item = await run_in_threadpool(q.get, True, 0.25)
                    except queue.Empty:
                        if await request.is_disconnected():
                            break
                        continue
                    if item is None:
                        break
                    yield 'data: ' + json.dumps(item) + '\n\n'
            finally:
                cancel.set()

        return StreamingResponse(stream(), media_type='text/event-stream',
                                 headers={'Cache-Control': 'no-cache', 'X-Accel-Buffering': 'no'})

    @app.post('/api/stop')
    def api_stop():
        engine.cancel_event.set()
        return {'stopped': True}

    @app.get('/')
    def index():
        return FileResponse(os.path.join(WEB_DIR, 'index.html'))

    app.mount('/web', StaticFiles(directory=WEB_DIR), name='web')
    return app


def main():
    ap = argparse.ArgumentParser(description='NanoLlama web demo')
    ap.add_argument('--checkpoint', default='slm_checkpoints/pilot_200M_step61035.pt')
    ap.add_argument('--model_size', default=None, choices=list(SIZE_CONFIGS), help='Normally read from the checkpoint')
    ap.add_argument('--device', default=None, help='cpu or cuda (default: cuda if available)')
    ap.add_argument('--host', default='127.0.0.1')
    ap.add_argument('--port', type=int, default=8000)
    ap.add_argument('--no_kv_cache', action='store_true', help='Use the plain uncached forward for every token')
    ap.add_argument('--open', action='store_true', help='Open the page in the default browser')
    args = ap.parse_args()

    path = args.checkpoint if os.path.exists(args.checkpoint) else os.path.join(BASE_DIR, args.checkpoint)
    if not os.path.exists(path):
        raise SystemExit(f'Checkpoint not found: {args.checkpoint}')
    print(f'[NanoLlama] Loading {path} ...', flush=True)
    engine = Engine(path, args.model_size, args.device, use_kv_cache=not args.no_kv_cache)
    info = engine.info()
    print(f"[NanoLlama] {info['model']['size']} model, {info['model']['total_params'] / 1e6:.2f}M parameters, "
          f"device {engine.device}, loaded in {engine.load_seconds:.1f}s", flush=True)
    kc = engine.kv_check
    if kc:
        print(f"[NanoLlama] KV cache check: max difference {kc['max_abs_diff']:.2e} "
              f"(limit {kc['tolerance']:.0e}) -> {'ON' if kc['passed'] else 'OFF, using plain forward'}", flush=True)
    url = f'http://{args.host}:{args.port}'
    print(f'[NanoLlama] Open {url}', flush=True)
    if args.open:
        import webbrowser
        threading.Timer(1.5, lambda: webbrowser.open(url)).start()
    import uvicorn
    uvicorn.run(create_app(engine), host=args.host, port=args.port, log_level='warning')


if __name__ == '__main__':
    main()
