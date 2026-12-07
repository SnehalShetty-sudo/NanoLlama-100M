# NanoLlama (`slm-v2` / `NanoLlama-100M`)

A decoder-only **Small Language Model (SLM)** built from scratch in PyTorch using modern Llama-style components (**RoPE**, **RMSNorm**, **SwiGLU**, **tied embeddings**, and **Flash/SDPA causal attention**), trained on a streamed multi-domain web/educational/encyclopedic corpus and served with an offline **KV-cached FastAPI web interface**.

---

## Quick Start for Teammates (Run on Your Device)

### 1. Clone the Repository

```bash
git clone https://github.com/SnehalShetty-sudo/NanoLlama-100M.git
cd NanoLlama-100M
```

### 2. Create & Activate a Python 3.10 Virtual Environment

**Windows (PowerShell):**
```powershell
py -3.10 -m venv .venv
.venv\Scripts\Activate.ps1
```

**Windows (Command Prompt):**
```bat
py -3.10 -m venv .venv
.venv\Scripts\activate.bat
```

**macOS / Linux:**
```bash
python3.10 -m venv .venv
source .venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install --upgrade pip
pip install -r requirements.txt
pip install fastapi uvicorn streamlit tqdm
```

> **Note:** `requirements.txt` currently lists core ML packages (`torch`, `transformers`, `tokenizers`, `datasets`, `wandb`, `gradio`, `pytest`). `fastapi`, `uvicorn`, `streamlit`, and `tqdm` are required by `server.py`, `app.py`, and `scripts/train_pilot.py` (`gradio` is unused). On a machine with an NVIDIA CUDA GPU, install the CUDA-enabled PyTorch wheel from [pytorch.org](https://pytorch.org/get-started/locally/) before/instead of CPU `torch`.

### 4. Add the Trained 200M Checkpoint (Required for Inference / Web UI)

The `checkpoints/` directory is excluded from GitHub by `.gitignore` because the trained checkpoint is **~2.35 GB** (`2,518,640,253` bytes). To run inference with the trained `200M` model:

1. Obtain `pilot_200M_step61035.pt` directly from Snehal (or the Kaggle `200-param-first-training` output).
2. Create a `checkpoints/` folder inside the repo root and place the file at:
   ```text
   checkpoints/pilot_200M_step61035.pt
   ```

*(You can still run all unit tests, inspect the tokenizer, and launch training/benchmarking without this checkpoint.)*

### 5. Run the NanoLlama Web Application (Recommended)

```bash
python server.py --open
```

- Opens automatically at **`http://127.0.0.1:8000`**.
- Runs cleanly offline (Sora and JetBrains Mono fonts are bundled in `web/fonts/`).
- Startup verifies `DecoderTransformer` (`209.88M` parameters) and compares KV-cached generation against full forward passes before enabling the cache (`~11–13 tok/s` on laptop CPU).

**Optional server flags:**
```bash
python server.py --checkpoint checkpoints/pilot_200M_step61035.pt --port 8000 --device cpu --open
python server.py --device cuda --open        # if CUDA PyTorch + >=8 GB VRAM GPU is available
python server.py --no_kv_cache --open       # disable KV cache for parity testing
```

### 6. Alternative Interfaces (CLI & Streamlit Fallback)

**Interactive CLI (`scripts/generate.py`):**
```bash
python scripts/generate.py --checkpoint checkpoints/pilot_200M_step61035.pt --model_size 200M --prompt "In machine learning, neural networks" --max_tokens 40
```

**Streamlit Fallback UI (`app.py`):**
```bash
streamlit run app.py
```

### 7. Verify Installation (Safe Tests)

```bash
pytest -v
python scripts/test_rope.py
python tokenizer/test_tokenizer.py
```

> **CRITICAL WARNING:** **Do NOT run `scripts/test_checkpoint.py` inside a directory containing `checkpoints/pilot_200M_step61035.pt`!** That script deletes the entire `checkpoints/` directory (`shutil.rmtree('checkpoints')`) on startup to simulate a clean crash-and-resume test.

### 8. Run Training or Throughput Benchmarking (Kaggle / CUDA Recommended)

Training the `200M` model on `250M` tokens requires a `16 GB` GPU (e.g., Kaggle Tesla T4, ~8.5 hours). Disable W&B if running non-interactively without an API key:

```bash
# Windows PowerShell
$env:WANDB_MODE="disabled"
python scripts/train_pilot.py --model_size 200M --batch_size 8 --seq_len 512 --total_tokens 250000000 --checkpoint_every 1000

# Resume from latest rotating checkpoint
python scripts/train_pilot.py --model_size 200M --resume checkpoints/pilot_200M_latest.pt
```

---

## Project Overview: Purpose, Architecture, and Code Guide

### Why This Project Exists
NanoLlama (`slm-v2`) was built for **Minor Project 1 (`22UCSL505`, Dept. of CSE, SDMCET Dharwad)** to answer an engineering question: *how well does a small, modern decoder-only transformer built 100% from scratch in PyTorch perform when trained purely on free-tier compute (Kaggle T4) and open multi-domain text, rather than wrapping external APIs or fine-tuning pretrained HuggingFace weights?*

**Why the repo is named `NanoLlama-100M` while the trained checkpoint is `200M`:**  
The repository was initially scaffolded for a `102.45M`-parameter (`100M`) architecture. After Day-1 Kaggle T4 throughput tests showed high speed (`17.6k–21.2k tok/s` for `100M`), the team added a `209.88M` (`200M`) configuration for a scaling pilot and completed the `250M`-token real-data run (`61,035` steps, `8h 28m`, final batch loss `2.6084`) on the `200M` model.

---

### Repository Map & How Every File Works

```text
slm-v2/
├── server.py                      # Offline FastAPI inference server with verified KV cache & SSE streaming
├── web/                           # Single-page dark-theme frontend + offline fonts + 200M training telemetry JSON
├── tools/build_training_history.py# Parses raw Kaggle training logs into web/training_history.json
├── app.py                         # Legacy Streamlit chat UI fallback (uncached)
├── scripts/
│   ├── benchmark_throughput.py    # Core DecoderTransformer architecture definition + T4 speed benchmark
│   ├── train_pilot.py             # Mixed-precision training loop, cosine LR schedule, rotating checkpoints
│   ├── generate.py                # Standalone CLI interactive/single-prompt text generator
│   ├── test_rope.py               # Verifies RoPE breaks bag-of-words position symmetry
│   └── test_checkpoint.py         # Crash/resume subprocess test (DESTRUCTIVE to checkpoints/ folder)
├── data/
│   └── dataset.py                 # RealMixedDataset: 70/20/10 HuggingFace streaming + 512-token packing
├── tokenizer/
│   ├── train_tokenizer.py         # Trains 32K Byte-Level BPE tokenizer (tiny.txt local fallback or --stream)
│   ├── test_tokenizer.py          # Encode/decode round-trip sanity check
│   ├── slm_v2_tokenizer.json      # Saved Byte-Level BPE tokenizer (21,531 active tokens)
│   └── tiny.txt                   # 40,000-line TinyShakespeare fallback corpus used for local bootstrapping
├── tests/
│   ├── test_model.py              # Parameter-count assertions (10M/100M/200M) + RoPE symmetry test
│   ├── test_tokenizer.py          # Tokenizer encode/decode round-trip test
│   └── test_{configs,data,eval,training}.py  # Empty assert True placeholders for future modules
├── docs/PROJECT_HISTORY.md        # Complete source-tagged technical record & experiment history
├── FRONTEND_INTEGRATION.md        # Integration notes & verification checklist for server.py / web/
├── ANTIGRAVITY_RULES.md           # Engineering discipline rules created after early pipeline bugs
├── configs/, model/, eval/, training/        # Empty package scaffolds (architecture lives in benchmark_throughput.py)
├── requirements.txt               # Base dependencies (install fastapi uvicorn streamlit tqdm separately)
└── .gitignore                     # Excludes checkpoints/, .venv/, wandb/, caches, and raw data shards
```

---

### Detailed Explanation of Core Modules

#### 1. Model Architecture — `scripts/benchmark_throughput.py`
All runtime model classes live in `scripts/benchmark_throughput.py` (`configs/` and `model/` are only empty package placeholders):
- **`RMSNorm`**: Scales activations by root-mean-square without subtracting the mean (`x * rsqrt(mean(x^2) + eps) * weight`), reducing compute compared to `LayerNorm`.
- **`precompute_freqs_cis` & `apply_rotary_emb` (RoPE, $\theta = 10000$)**: Rotates Query and Key vectors in complex space up to `max_seq_len = 512` so attention scores depend on relative token distances rather than acting as a position-blind bag of words.
- **`CausalSelfAttention`**: Multi-head self-attention (`qkv_proj` -> Q/K/V, bias-free) using `torch.nn.functional.scaled_dot_product_attention(..., is_causal=True)` so PyTorch automatically uses FlashAttention / memory-efficient kernels on CUDA GPUs.
- **`SwiGLU`**: Three bias-free linear projections (`w2(silu(w1(x)) * w3(x))`) with `d_ff` tuned near `8/3 * d_model`.
- **`DecoderTransformer`**: Pre-norm residual blocks, `Normal(0, 0.02)` weight initialization applied **before** weight tying (`lm_head.weight = embed_tokens.weight`), and cross-entropy loss calculation.

**Supported Model Configurations:**

| Config Flag | `d_model` | `n_layers` | `n_heads` | `d_ff` | Exact Parameters | Role |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `test` | `64` | `1` | `4` | `256` | `2,113,728` (`2.11M`) | Sub-second CPU checkpoint & integration tests |
| `10M` | `256` | `4` | `4` | `680` | `11,331,840` (`11.33M`) | 66-second Kaggle T4 end-to-end verification |
| `100M` | `768` | `11` | `12` | `2048` | `102,450,432` (`102.45M`) | Original Day-1 benchmark target (`17.6k–21.2k tok/s` on T4) |
| `200M` | `1024` | `14` | `16` | `2752` | `209,875,968` (`209.88M`) | **Trained pilot model** (`pilot_200M_step61035.pt`) |

#### 2. Custom Tokenizer — `tokenizer/`
- Uses HuggingFace `tokenizers` **Byte-Level BPE** (`ByteLevel(add_prefix_space=False)` pre-tokenizer and `ByteLevelDecoder`) with special tokens `<|pad|>: 0`, `<|bos|>: 1`, `<|eos|>: 2`, `<|unk|>: 3`.
- Built to replace `huggyllama/llama-7b` + `% 32000` modulo clamping (which would corrupt token IDs).
- **Important nuance:** Because HF streaming timed out on Windows during local setup, `tokenizer/slm_v2_tokenizer.json` was trained on `tokenizer/tiny.txt` (1.15 MB TinyShakespeare). It cleanly round-trips arbitrary Unicode via byte fallback, but contains **`21,531` tokens** rather than `32,000`—leaving `10,469` unused rows in the `32,000`-row model embedding matrix.

#### 3. Streaming Data Pipeline — `data/dataset.py`
- **`RealMixedDataset`** (`IterableDataset`) streams three HuggingFace datasets on the fly without downloading terabytes to disk:
  - **70%** `HuggingFaceFW/fineweb-edu` (`sample-10BT`) — filtered educational web prose
  - **20%** `HuggingFaceTB/smollm-corpus` (`cosmopedia-v2`) — synthetic textbooks/articles *(note: code comments say `"StarCoder-Python + Cosmopedia"`, but only `cosmopedia-v2` is loaded because `starcoderdata` is gated and `python-edu` lacks raw text)*
  - **10%** `wikimedia/wikipedia` (`20231101.en`) — encyclopedic knowledge
- Appends `<|eos|>` (`id = 2`) after each document, packs tokens into `512`-token sequences (`inputs = chunk[:-1]`, `targets = chunk[1:]` with a 1-token overlap `token_buffer[seq_len:]`), and automatically reconnects streams on transient network drops.

#### 4. Training & Checkpointing — `scripts/train_pilot.py`
- Trains with `AdamW` (`weight_decay = 0.1`), linear warmup (`10%` of steps) + cosine decay (`max_lr = 6e-4 -> min_lr = 6e-5`), and `torch.amp` FP16 mixed precision + `GradScaler`.
- **Disk-safe rotating checkpoints:** Because full `200M` checkpoints (weights + FP32 optimizer moments) are `~2.35 GB` each and Kaggle limits `/kaggle/working` to `19.5 GiB`, `train_pilot.py` saves atomically via `tmp.pt -> prev.pt -> latest.pt` (`<5 GB` total disk usage).
- Resumes cleanly via `--resume`, restoring model, optimizer, scaler, step counter, and advancing the dataset RNG seed (`1337 + start_step`).
- **Known limitation:** `clip_grad_norm_` is not yet added inside `train_pilot.py`, and there is no held-out validation split (loss logs are single-batch training losses).

#### 5. Offline Web App & KV-Cached Inference — `server.py`, `web/`, `tools/`
- **`server.py`**: Loads `pilot_200M_step61035.pt` using `DecoderTransformer`, checks RoPE position sensitivity and tied embeddings at startup, and implements `Engine.forward_cached` (per-layer Key/Value caching for `O(1)` incremental token cost, verified within `1.34e-05 <= 1e-3` of full forward pass).
- **Fixes over `app.py`**:
  1. **Context-window guard:** Truncates prompts >511 tokens and slides generation context back to the last 256 tokens upon reaching position 512 (preventing RoPE index crashes).
  2. **Cumulative UTF-8 streaming decode:** Holds incomplete multi-byte sequences until complete, preventing `` glitches on smart quotes/Unicode.
  3. **`<|eos|>` stopping, greedy determinism, seeded sampling, and raw softmax candidate inspection.**
- **Endpoints & Pages (`web/index.html`):** Playground (live SSE token probabilities), Tokenizer inspector, Predictability (`/api/score` perplexity checker), Training telemetry (`/api/training` powered by `web/training_history.json` from `tools/build_training_history.py`), and Architecture diagnostics (`/api/info`).

#### 6. Project Record & Engineering Rules — `docs/PROJECT_HISTORY.md` & `ANTIGRAVITY_RULES.md`
- **`docs/PROJECT_HISTORY.md`**: Exhaustive, source-tagged record of every version, design choice, Kaggle run (`10M`, `200M`, failed drafts/commits), bug fix, qualitative output, test log, and raw appendix.
- **`ANTIGRAVITY_RULES.md`**: Mandatory verification and two-document reporting rules written after early silent-substitution and missing-RoPE incidents.
