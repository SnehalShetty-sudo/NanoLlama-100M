"""Usage: python tools/build_training_history.py <kaggle_log_file> web/training_history.json

Builds training_history.json from the Kaggle log of the 200M run.
Sources inside the log:
 - '[Checkpoint] Saved step N cleanly (Loss: X)' lines: 4-decimal loss every 1000 steps.
 - tqdm progress bar 'N/61035 [...] Loss=X': loss refreshed every 10 steps, but Kaggle cut each
   line at a fixed width, so the number of decimals kept depends on how long the time fields were.
   Only values with at least one decimal are kept; integer-only values (steps ~10k-51k) are dropped.
"""
import re, json, math, sys
log = open(sys.argv[1], encoding='utf-8', errors='replace').read()

ckpt = [(int(s), float(l)) for s, l in re.findall(r'\[Checkpoint\] Saved step (\d+) cleanly \(Loss: ([\d.]+)\)', log)]

pat = re.compile(r'(\d+)/61035 \[([\d:]+)<[^,]*,\s*([\d.]+)it/s, Loss=([\d.]+)')
groups, rates = {}, {}
for m in pat.finditer(log):
    step, loss, rate = int(m.group(1)), m.group(4), float(m.group(3))
    g = step // 10
    if g not in groups or len(loss) > len(groups[g]): groups[g] = loss
    rates.setdefault(step // 500, []).append(rate)
dense = []
for g in sorted(groups):
    s = groups[g]
    if '.' in s and len(s.split('.')[1]) >= 1:
        dense.append([g * 10, float(s), len(s.split('.')[1])])

# LR schedule exactly as in scripts/train_pilot.py
max_steps, warm, max_lr, min_lr = 61035, int(61035 * 0.1), 6e-4, 6e-5
def lr(step):
    if step < warm: return max_lr * (step + 1) / warm
    r = (step - warm) / (max_steps - warm)
    return min_lr + 0.5 * (1 + math.cos(math.pi * r)) * (max_lr - min_lr)
lrs = [[s, lr(s)] for s in range(0, max_steps, 250)] + [[max_steps - 1, lr(max_steps - 1)]]
thr = [[k * 500, round(sum(v) / len(v), 3)] for k, v in sorted(rates.items())]

m = re.search(r'Training completed in ([\d.]+) seconds', log)
v = re.search(r'FINAL PEAK VRAM: ([\d.]+) MB', log)
def grab(name):
    mm = re.search(r'\[' + re.escape(name) + r'\]\n.*?PROMPT: (.*?)\n.*?GENERATED: (.*?)(?=\n[\d.]+s \d+ \n[\d.]+s \d+ \n|\Z)', log, re.S)
    return mm
# simpler: slice eval section and strip the "time lineno " prefixes
sec = log[log.index('--- REAL EVALUATION PROMPT SUITE ---'):]
clean = '\n'.join(re.sub(r'^[\d.]+s \d+ ?', '', ln) for ln in sec.splitlines())
samples = []
for name in ['Narrative Continuation', 'Factual Continuation', 'Python Code Completion']:
    blk = clean.split('[' + name + ']')[1]
    nxt = re.split(r'\n\[[A-Z][^\]]+\]\n', blk)[0]
    p = nxt.split('PROMPT: ', 1)[1].split('\nGENERATED: ', 1)
    samples.append({'name': name, 'prompt': p[0].rstrip(), 'generated': p[1].strip()})

samples = [x for x in samples if x['name'] != 'Python Code Completion']   # the Kaggle log stripped its indentation
mixture = [
    {'name': 'FineWeb-Edu', 'detail': 'HuggingFaceFW/fineweb-edu, sample-10BT: educational web pages', 'share': 0.70},
    {'name': 'Cosmopedia v2', 'detail': 'HuggingFaceTB/smollm-corpus, cosmopedia-v2: synthetic textbooks and stories', 'share': 0.20},
    {'name': 'Wikipedia', 'detail': 'wikimedia/wikipedia, 20231101.en', 'share': 0.10},
]  # as loaded in data/dataset.py

out = {
  'run': {'model': '200M', 'steps': max_steps, 'tokens': max_steps * 8 * 512, 'batch_size': 8, 'seq_len': 512,
          'hardware': 'Kaggle, NVIDIA Tesla T4 (FP16 mixed precision)',
          'train_seconds': float(m.group(1)), 'peak_vram_mb': float(v.group(1)),
          'max_lr': max_lr, 'min_lr': min_lr, 'warmup_steps': warm, 'final_loss': 2.6084,
          'initial_loss': dense[0][1], 'random_baseline': math.log(32000)},
  'checkpoint_loss': ckpt, 'dense_loss': dense, 'lr': lrs, 'throughput_it_s': thr, 'samples': samples, 'data_mixture': mixture,
  'notes': 'Loss values are single-batch training losses (8 x 512 tokens), not validation loss. Dense values '
           'come from the progress bar; steps where the Kaggle log kept no decimals are omitted.'
}
json.dump(out, open(sys.argv[2], 'w'), indent=None)
print(len(ckpt), len(dense), out['run'])
for s in samples: print(repr(s['generated'][:120]))
