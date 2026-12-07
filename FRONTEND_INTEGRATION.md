# New web front end: integration and verification guide (for Antigravity)

Written by Claude (Opus 5.5). Follow `ANTIGRAVITY_RULES.md` while doing this. If any step
below cannot be done exactly as written, stop and tell the user before changing anything.

## 1. What is being added

New files only. **No existing file is edited, moved or deleted.** `app.py` stays as a fallback.

| File | Purpose |
|---|---|
| `server.py` | FastAPI server. Loads the checkpoint with `DecoderTransformer` from `scripts/benchmark_throughput.py` and serves the page and a JSON API. |
| `web/index.html` | The whole front end (dark theme): HTML, CSS and JavaScript in one file. No CDN, no internet needed at demo time. |
| `web/fonts/` | Sora and JetBrains Mono font files (SIL Open Font License, licence files included), bundled so the page looks the same offline. |
| `web/training_history.json` | Loss and learning-rate history extracted from the Kaggle log of the 200M run (version "version main"). |
| `tools/build_training_history.py` | Script that produced the JSON above from the raw Kaggle log. |
| `FRONTEND_INTEGRATION.md` | This file. |

Do **not** copy any `tokenizer/` or `checkpoints/` file from Claude's test environment. Claude tested
with its own small tokenizer and a 2M-parameter test checkpoint; those were not included in the zip
and must never replace `tokenizer/slm_v2_tokenizer.json` or the real checkpoint.

## 2. Install

From the `slm-v2` folder, in the same Python 3.10 environment that runs `app.py`:

```
pip install fastapi uvicorn
```

Ask the user before editing `requirements.txt`. The suggested change is to add `fastapi`, `uvicorn`,
`streamlit` and `tqdm`; `gradio` is not used by anything.

## 3. Run

```
cd slm-v2
python server.py --open
```

Expected console output (numbers for the 200M checkpoint):

```
[NanoLlama] Loading checkpoints/pilot_200M_step61035.pt ...
[NanoLlama] 200M model, 209.88M parameters, device cpu, loaded in ...s
[NanoLlama] KV cache check: max difference ...e-0x (limit 1e-03) -> ON
[NanoLlama] Open http://127.0.0.1:8000
```

Options: `--checkpoint <path>`, `--port 8000`, `--device cpu|cuda`, `--no_kv_cache`, `--open`.
The model size is read from `args.model_size` saved inside the checkpoint and cross-checked against
the tensor shapes; a mismatch stops the server with a message.

## 4. What changed compared with app.py (behaviour, not just looks)

1. **KV cache.** `Engine.forward_cached` in `server.py` re-implements `DecoderTransformer.forward`
   using the model's own submodules (`qkv_proj`, `apply_rotary_emb`, `freqs_cis`, `out_proj`, `mlp`,
   norms) but keeps K and V per layer, so each new token costs one position instead of the whole
   sequence. At startup it is compared against the plain `model(ids)` on 24 random tokens. If the
   largest logit difference exceeds 1e-3 (CPU) the server turns the cache off and uses the plain
   forward. The result is shown in the console and on the Architecture page.
2. **512-token window.** Prompts longer than 511 tokens keep their last 511 tokens. When generation
   fills 512 positions, the context is re-encoded from the last 256 tokens (RoPE tables end at 512).
   The page tells the user when either happens. `app.py` would crash in both cases.
3. **UTF-8 streaming fix.** Text sent to the page is decoded from all generated ids; a trailing
   incomplete multi-byte character is held back until complete. Fixes the `�` in `they’re`.
4. **Sampling** keeps app.py's order and maths: temperature, repetition penalty (over prompt +
   generated ids), top-k, top-p, multinomial. Added: greedy mode, optional fixed seed, stop at
   `<|eos|>` (on by default; app.py never stopped).
5. **Probabilities shown in the UI** are the model's raw softmax (temperature 1, before penalties).
6. **/api/score** (Predictability page) prepends `<|eos|>` (id 2) so the first token is also
   scored, because `data/dataset.py` put `<|eos|>` before every new document during training.

## 5. Verification checklist (run every item, report each result to the user)

Claude ran all of these against a 2.1M test model and its own test tokenizer. None has been run
against the real 200M checkpoint or the real tokenizer yet. That is what this checklist is for.

1. Console shows `209.88M parameters` and `KV cache check ... -> ON`. Report the max difference.
   If it says OFF, report it; the page still works, just slower.
2. Architecture page: "Checks run on the loaded weights" shows three green ticks; the vocabulary
   line says tokenizer 21,531 and 10,469 unused rows. Parameter total reads 209,875,968.
3. Playground, greedy mode on, prompt `In machine learning, neural networks`, length 24.
   Run it twice: output must be identical both times. Then run the same with
   `python server.py --no_kv_cache` and confirm the greedy output is identical to the cached run.
   This is the end-to-end proof that the KV cache matches the original model.
4. Playground, normal sampling: note tokens/second for 80 tokens on the laptop, compare with
   `scripts/generate.py` (4.8 tok/s measured before). Report both numbers.
5. Prompt `They’re sure it’ll work` (curly apostrophes): the continuation shows no `�`.
6. Paste a prompt of about 600 words: the note about dropped tokens appears and generation works.
   Set length 400 on a ~300-token prompt: the "Reached the 512-token window" note appears, no crash.
7. Click a generated word: the side panel lists 8 tokens with probabilities, chosen one highlighted.
8. Press Stop mid-generation, then Generate again immediately: the new run starts within a second.
9. Tokenizer page: `Kannada` and `Emoji` examples show some blocks with a dotted left edge
   (partial-byte tokens); IDs are all below 21,531.
10. Predictability page: "Science fact" gives a much lower perplexity than "Random letters";
    "Shuffle the words" shows the before/after boxes with a higher shuffled value.
11. Training page: six numbers at the top (250M tokens, 61,035 steps, 8h 28m, 8.2k tokens/s,
    7.3 GB, 10.6 → 2.61); loss chart with a gap from about step 7,000 to 54,000 in the blue dots
    (explained under the chart); learning-rate chart; data mixture; two end-of-training samples.
12. Browser console (F12) shows no errors on any of the five pages.

## 6. Known limitations (state these, do not hide them)

- One generation at a time; a new request stops the previous one. Fine for a single-user demo.
- Training loss on the chart is single-batch loss, not validation loss. The project has no
  held-out validation set yet.
- The 2nd and 3rd Kaggle versions' logs were not used; all history comes from "version main".
- `forward_cached` duplicates the attention maths of `CausalSelfAttention.forward`. If the model
  code changes later (for example GQA or a different RoPE), `forward_cached` must be updated too.
  The startup check will catch a mismatch and switch the cache off.
- Fonts are bundled in `web/fonts/`; if that folder is missing the page falls back to Segoe UI.

## 7. Reporting

Produce Document A (technical) and Document B (plain language) as required by
`ANTIGRAVITY_RULES.md` section 6, including the actual numbers from section 5 above.
