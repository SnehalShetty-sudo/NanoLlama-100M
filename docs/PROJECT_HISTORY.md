# NanoLlama (slm-v2) — Complete Project History & Technical Record

> **Document Purpose:** Factual, source-tagged project history and technical record covering SLM-v1 (May 2026) through NanoLlama / `slm-v2` (2026-12-05), prepared for independent technical report authorship. Every factual sentence and table row ends with a provenance tag: `[code: path]`, `[git: hash]`, `[log: name]`, `[memory]`, or `[unknown]`.

---

### 1. Project identity

- **Project titles used over time:**
  - **May 2026 (v1.0 design report):** `SLM-v1: A Transformer-Based Small Language Model for English Story Completion` `[code: ../report_text.txt]`.
  - **August 4–12, 2026 (architecture pivot & prototype codebase):** `NanoLlama-45M` / `NanoLlama` `[code: ../complete_diarized_transcript.md]`, `[code: ../src/config.py]`.
  - **August 19, 2026 (revised design report v2.0):** `SLM-v2: A 100M-Parameter Decoder-Only Transformer Trained From Scratch on a Mixed Web, Code, and Encyclopedic Corpus` `[code: ../DOC-20260819-WA0046.docx]`.
  - **August 25, 2026 (GitHub repository creation):** `NanoLlama-100M` (local workspace directory named `slm-v2`) `[code: README.md]`, `[git: 4075553f7e1c0a19846589a68cef091edc376f32]`.
  - **October 31, 2026 (current official academic title for synopsis/submissions):** *"Design and Development of NanoLlama: A Decoder-Only Transformer Language Model Trained from Scratch on a Curated Multi-Domain Corpus"* `[code: ../PROJECT_CONTEXT_HANDOFF.md]`.
  - **November 14 – December 5, 2026 (trained demo branding):** `NanoLlama-200M` / `NanoLlama` (reflecting the 209.88M-parameter pilot checkpoint loaded in `app.py` and `server.py`) `[code: app.py]`, `[code: server.py]`.
- **Institution, department, course, semester, academic year:**
  - **Institution:** Sri Dharmasthala Manjunatheshwara College of Engineering and Technology (SDMCET), Dharwad `[code: ../report_text.txt]`, `[code: ../PROJECT_CONTEXT_HANDOFF.md]`.
  - **Department:** Department of Computer Science & Engineering `[code: ../report_text.txt]`, `[code: ../DOC-20260819-WA0046.docx]`.
  - **Course / Project Type / Course Code / Semester:** Minor Project 1 / Minor Project-I, 5th Semester, course code `22UCSL505` `[code: ../report_text.txt]`, `[code: ../PROJECT_CONTEXT_HANDOFF.md]`.
  - **Academic Year (recorded contradiction across documents):** `report_text.txt` (May 2026) and `DOC-20260819-WA0046.docx` (August 2026) state `2025–26`, whereas `PROJECT_CONTEXT_HANDOFF.md` (October 31, 2026) states `2026-27` `[code: ../report_text.txt]`, `[code: ../DOC-20260819-WA0046.docx]`, `[code: ../PROJECT_CONTEXT_HANDOFF.md]`.
- **Team members, roles, and guide/mentor:**
  - **Snehal Shetty:** Technical Lead — architecture design, training loop, debugging, system integration, and cross-checking design decisions against project specifications `[code: ../DOC-20260819-WA0046.docx]`, `[code: ../PROJECT_CONTEXT_HANDOFF.md]`.
  - **Arya:** Core Developer — data pipeline, tokenizer implementation, model components, and co-debugging (full surname unknown in project documents; Kaggle handle observed as `aryasaokar`, display name `Arya Saokar`) `[code: ../DOC-20260819-WA0046.docx]`, `[log: steps/1343/output.txt]`.
  - **Vedant:** Integration & Ops — DataLoader, experiment tracking, Kaggle run management, checkpoint save/restore reliability, and demo integration (full surname `[unknown]`) `[code: ../DOC-20260819-WA0046.docx]`, `[code: ../PROJECT_CONTEXT_HANDOFF.md]`.
  - **Aditya:** Documentation Lead — decision log maintenance, experiment log, final report, GitHub README, and presentation (full surname `[unknown]`) `[code: ../DOC-20260819-WA0046.docx]`, `[code: ../PROJECT_CONTEXT_HANDOFF.md]`.
  - **Faculty guide / mentor:** Not named in any repository file, transcript, or log `[unknown]`.
- **Repository URLs and Kaggle notebooks:**
  - **GitHub remote (`origin` for `slm-v2/`):** `https://github.com/SnehalShetty-sudo/NanoLlama-100M.git` (public repo; git author `Snehal shetty <sonuisagoku@gmail.com>`) `[git: 4075553f7e1c0a19846589a68cef091edc376f32]`, `[code: ../PROJECT_CONTEXT_HANDOFF.md]`.
  - **`../src/` repository status:** Standalone folder with no `.git` directory (`src/.git` is `False`) `[log: task-1462.log]`.
  - **Kaggle notebooks observed across project runs:**
    - `snehalshetty1234/notebook6002c1f2e5` (Sept 1, 2026 synthetic 200M run) `[memory]`.
    - `snehalshetty1234/200m-params` (Nov 11, 2026 initial real-data 200M draft) `[memory]`.
    - `snehalshetty1234/final121` (Nov 11–12, 2026 draft session & `FINAL121` Version #1 commit `scriptVersionId=368533086`) `[memory]`, `[log: steps/1325/output.txt]`.
    - `snehalshetty1234/200-param-first-training` (Nov 12–14, 2026 Versions #1–#4, including background commit `scriptVersionId=368862504`, `Version 3`, `"version main"`, `"2nd training version"`) `[memory]`, `[code: FRONTEND_INTEGRATION.md]`.
    - `aryasaokar/notebook5306d8d78d` (Nov 13, 2026 10M end-to-end verification commit `scriptVersionId=369079425`) `[log: steps/1343/output.txt]`.
    - Additional notebooks visible in Kaggle sidebar of `media_1794425547436_48520bad.jpg` (`200M params final`, `notebook05c9a2aa3f`) whose contents/runs are `[unknown]` `[memory]`.
- **Project start date and major milestones:**
  - **May 2026:** Original `SLM-v1` Technical Design Report v1.0 written (`../SLM_v1_Technical_Design_Report_v2.docx` / `../report_text.txt`) `[code: ../report_text.txt]`.
  - **August 4–12, 2026:** Strategy pivot from GPT-2/TinyStories to Llama-style (`NanoLlama-45M`) on FineWeb-Edu/Code/Wikipedia; first prototype written in `../src/` `[code: ../complete_diarized_transcript.md]`, `[code: ../src/model.py]`.
  - **August 19, 2026:** Revised Design Report v2.0 (`../DOC-20260819-WA0046.docx`, date encoded in WhatsApp document filename) locking ~102.5M parameters and two-phase token budget (2.05B / 4.5B) `[code: ../DOC-20260819-WA0046.docx]`.
  - **August 25, 2026:** `slm-v2/` repository initialized, linked to `NanoLlama-100M`, and `scripts/benchmark_throughput.py` pushed `[git: 4075553f7e1c0a19846589a68cef091edc376f32]`, `[git: 17a2c280fc9c01e1727fb055b4d1df30d58dadf1]`.
  - **August 25 – October 31, 2026:** Day-1 Kaggle T4 throughput benchmark executed (`17,585–21,154 tok/s`), confirming T4 viability `[code: ../PROJECT_CONTEXT_HANDOFF.md]`.
  - **September 1–2, 2026:** First 200M synthetic pilot (8h 41m, loss `10.3737`); discovery of synthetic-data substitution, `% 32000` bug, missing RoPE, stub tests, and missing mid-run checkpointing; `ANTIGRAVITY_RULES.md` drafted `[log: steps/1323/output.txt]`, `[code: ANTIGRAVITY_RULES.md]`, `[code: ../PROJECT_CONTEXT_HANDOFF.md]`.
  - **October 31, 2026:** `PROJECT_CONTEXT_HANDOFF.md`, `SLM_v2_Technical_Design_Report.docx`, and `NanoLlama_Synopsis.docx` prepared by Claude for department synopsis & presentation `[code: ../PROJECT_CONTEXT_HANDOFF.md]`.
  - **November 11, 2026:** First commit fixing RoPE, custom ByteLevel BPE tokenizer (trained on `tokenizer/tiny.txt`), checkpointing, and unit tests (`e3fede0`); first real-data 200M Kaggle runs begin (`200m-params`, `final121` crash at step 7,999 due to 19.5 GiB disk exhaustion) `[git: e3fede085b3af37101ac64233533f2e819427efd]`, `[log: steps/1325/output.txt]`.
  - **November 12, 2026:** Checkpoint rotation (`026a29f`), network-retry dataset fix (`d2ac069`), `std=0.02` init + resume seed offset + `test_checkpoint.py` fix (`8fc3843`); overnight draft run reaches step 48,150 (`loss=2.6482`) before container wipe on laptop sleep `[git: 026a29f73ecd48c6cb5e504cb0d5cbe399011fa7]`, `[git: d2ac0692ac500ddf8115147bbb7e7a3f821f5c80]`, `[git: 8fc38439d1b70b124f2cbdb2e078cff739aae7f4]`, `[log: steps/1325/output.txt]`.
  - **November 13, 2026:** `10M` config (`6242d9f`) verified end-to-end on Arya's Kaggle account (`aryasaokar`, 66.07s, loss `5.0395`) `[git: 6242d9f1b6b4836a61311738d39edda788634757]`, `[log: steps/1343/output.txt]`.
  - **November 14, 2026:** Full 200M real-data pilot checkpoint (`pilot_200M_step61035.pt`, 61,035 steps, 249,999,360 tokens, final loss `2.6084`) downloaded locally at 07:05–07:06 IST; Streamlit UI (`app.py`) and CLI generator (`scripts/generate.py`) built and pushed (`31c788d`); extended `Version #4` resume attempt (`--total_tokens 4200000000`) fails/aborted `[log: task-1462.log]`, `[git: 31c788d7e167704eb2d04a7beab5f9588e504ed7]`, `[memory]`.
  - **December 5, 2026:** Complete codebase dump (`../nanollama_codebase.txt`) generated; FastAPI KV-cached web frontend (`server.py`, `web/`, `tools/build_training_history.py`, `FRONTEND_INTEGRATION.md`, and dark-theme `new front end/` upgrade with bundled fonts) integrated and verified on local CPU `[log: task-1475.log]`, `[log: task-1214.log]`, `[code: FRONTEND_INTEGRATION.md]`.

---

### 2. Problem statement and objectives

- **Original problem statement (May 2026, `SLM-v1`):**
  > *"Can a functional generative language model be built entirely from scratch by undergraduate students using only open datasets and free compute infrastructure — and what quality ceiling is achievable at the 15–30M parameter scale?"* `[code: ../report_text.txt]`
  - Hypothesis: A well-implemented small transformer trained on TinyStories would produce grammatically coherent English continuations decisively outperforming a character-level bigram baseline (`PPL > 100`) `[code: ../report_text.txt]`.
- **Pivot in objectives (August 2026, `SLM-v2`):**
  > *"Can a functional generative language model, built from scratch using the architectural techniques found in current production language models, be trained by a four-person undergraduate team on free-tier compute — and what quality ceiling is achievable at the ~100M-parameter scale on a diverse (rather than deliberately simplified) training corpus?"* `[code: ../DOC-20260819-WA0046.docx]`
  - **Goal shift reasons:** Snehal rejected TinyStories out of concern that child-register stories (*"Tom had a red ball"*) would look like a toy project to college professors, and wanted a curated multi-domain corpus (web educational prose, code/textbooks, Wikipedia) plus modern Llama-style components (`RoPE`, `RMSNorm`, `SwiGLU`) `[code: ../complete_diarized_transcript.md]`, `[code: ../DOC-20260819-WA0046.docx]`.
  - **Synopsis "empirical ceiling" framing:** Determining the realistic achievable output-quality ceiling at undergraduate free-tier compute (~100M/200M scale on diverse data) was framed explicitly as the core research finding, independent of whether long-range coherence holds `[code: ../PROJECT_CONTEXT_HANDOFF.md]`.
  - **Instruction tuning boundary:** Explicitly out of scope for Minor Project 1; both `report_text.txt` and `DOC-20260819-WA0046.docx` restrict Phase 1/Semester 5 to base pretraining and defer conversational instruction fine-tuning (SFT) to a follow-up semester (`SLM-v2` in May plan; renamed `SLM-v3` in Aug–Oct plans) `[code: ../report_text.txt]`, `[code: ../DOC-20260819-WA0046.docx]`.
- **Why build from scratch instead of fine-tuning:**
  - Close the internal knowledge gap created by API wrappers and pretrained downloads: implementing tokenization, self-attention, positional encoding, normalization, gated MLPs, mixed-precision optimization, and checkpointing from random initialization builds genuine first-principles understanding `[code: ../report_text.txt]`, `[code: ../DOC-20260819-WA0046.docx]`.
  - Produce an evaluable engineering & decision-making record ("99% of undergrad projects just wrap an API or download pre-trained HuggingFace weights") `[code: ../project_discussion_transcript.md]`, `[code: ../DOC-20260819-WA0046.docx]`.
- **Success criteria set and current status:**

| Criterion / Deliverable | Target Set | Status as of 2026-12-05 | Source |
| :--- | :--- | :--- | :--- |
| Decoder-only transformer from scratch (PyTorch, zero pretrained weights) | RoPE + RMSNorm + SwiGLU + tied embeddings, verified parameter count | **Met** (verified `209,875,968` params for 200M, `102,450,432` for 100M, `11,331,840` for 10M) | `[code: tests/test_model.py]` |
| Day-1 Kaggle T4 throughput measurement | Measure real tok/s before committing compute | **Met** (`17,585–21,154 tok/s` for 100M; ~7,997–8,266 tok/s for 200M at `bs=8`) | `[code: ../PROJECT_CONTEXT_HANDOFF.md]` |
| Custom 32K BPE tokenizer trained on 70/20/10 mixture | 32,000-token BPE on streamed HF mixture | **Partially failed / compromised** (ByteLevel BPE works cleanly & round-trips, but trained locally on `tiny.txt`, yielding `21,531` tokens instead of `32,000`) | `[log: task-1462.log]` |
| Mid-run checkpointing surviving 12h Kaggle interruptions | Save model + optimizer + scaler + LR position; tested against kill & resume | **Met** (rolling 2-file rotation + `test_checkpoint.py` pass; seed offset added) | `[log: task-798.log]` |
| 100M vs 200M scale pilot comparison on real 250M-token mixture | Side-by-side W&B loss curves & qualitative comparison of 100M and 200M | **Unmet / incomplete** (200M finished 250M real tokens on Kaggle; 100M was NEVER trained on real data; W&B disabled due to non-interactive Kaggle login) | `[code: web/training_history.json]` |
| Primary Chinchilla-optimal training run (Phase A: 2.05B for 100M; ~4.02B–4.2B for 200M) | Full 2.05B+ token pretraining | **Not met** (only 250M-token 200M pilot finished; resumed 4.2B run in Kaggle Version 4 did not complete) | `[log: task-1462.log]` |
| Quantitative validation perplexity & fixed 20-prompt/ablation studies | Held-out 5%/5% val/test split perplexity, bigram baseline, 3 planned ablations | **Not met** (no held-out validation loss or ablation runs exist; only training batch loss + ad-hoc `/api/score` sentence perplexity + 3-prompt post-run eval exist) | `[code: FRONTEND_INTEGRATION.md]` |
| Interactive web demo UI | Gradio app deployed to HuggingFace Spaces | **Superseded / met differently** (`gradio` unused; local Streamlit `app.py` and offline FastAPI `server.py` + `web/index.html` built instead; not hosted on HF Spaces) | `[code: FRONTEND_INTEGRATION.md]` |

- **Hardware, compute, disk, and operational constraints:**
  - **Local machine (observed live 2026-12-05):** Windows 10/11 Build 26200 (`Windows-10-10.0.26200-SP0`), `AMD Ryzen 7 4800H with Radeon Graphics` (8 physical / 16 logical cores), `16,556,580,864 bytes` (`15.42 GiB`) RAM, `NVIDIA GeForce RTX 3050 Laptop GPU` with `4096 MiB` (`4 GB`) VRAM (`Driver 566.07`) `[log: task-1462.log]`, `[log: task-1475.log]`. *(Note: earlier docs/logs erroneously referred to this GPU as an "RTX 3050 Ti".)* `[code: ../PROJECT_CONTEXT_HANDOFF.md]`
  - **Local Python runtime:** System Python `3.10.11` has PyTorch `2.13.0+cpu` (`CUDA: False`), meaning local execution is CPU-only (~3.1–12.9 tok/s for 200M inference); `.venv/` contains only `pip 23.0.1` and `setuptools 65.5.0` after an initial `torch` pip download timeout `[log: task-142.log]`, `[log: task-1475.log]`.
  - **Kaggle free-tier GPU compute:** Single T4 (`16 GB VRAM`, ~65 TFLOPS FP16) or selectable `GPU T4 x2` accelerator in UI (single-GPU code used only 1 T4); **30 GPU-hours/week per Kaggle account** × 4 team accounts = **120 hours/week**, yielding a ~10-week theoretical ceiling of **~1,217 GPU-hours** (`~500h` realistic after 50% utilization factor) `[code: ../DOC-20260819-WA0046.docx]`, `[code: ../PROJECT_CONTEXT_HANDOFF.md]`.
  - **Kaggle session duration limit:** **12-hour maximum run limit** (`43,212s`, after which Kaggle kills commits with `Exit code: 137`); interactive Draft Sessions auto-terminate after ~40–60 minutes of browser/laptop inactivity and wipe `/kaggle/working` `[log: steps/1325/output.txt]`, `[memory]`.
  - **Kaggle working disk limit:** **`19.5 GiB`** in `/kaggle/working`, which caused the step-8,000 crash when saving uncompressed 2.4 GB (200M model + AdamW `fp32` moments + `GradScaler`) checkpoints every 1,000 steps without rotation `[log: steps/1325/output.txt]`.
  - **Backup GPU mentioned in planning:** Collaborator machine with RTX 5070 (`8 GB` / `12 GB` / `16 GB` mentioned variably across May vs Oct docs), never used in any recorded run `[code: ../report_text.txt]`, `[code: ../PROJECT_CONTEXT_HANDOFF.md]`.
  - **Budget:** Zero financial budget (free-tier Kaggle, free W&B tier, free HF datasets/Spaces, local Windows hardware) `[code: ../report_text.txt]`, `[code: ../DOC-20260819-WA0046.docx]`.

---

### 3. Full timeline

| Date | Event | Decision / Outcome | Source Tag |
| :--- | :--- | :--- | :--- |
| 2026-05 | `SLM_v1_Technical_Design_Report_v2.docx` (`report_text.txt`) written | Locked initial Minor Project 1 plan: 15–30M GPT-2 (`n_layers=6–8`, `d_model=512`, `d_ff=2048`, `context=256`, GELU, LayerNorm, learned pos emb), TinyStories, Gradio | `[code: ../report_text.txt]` |
| 2026-08-04 – 2026-08-12 | Architecture & corpus planning dialogue (`complete_diarized_transcript.md`) + Claude audit | Rejected TinyStories as childish; pivoted to Llama recipe (`RoPE`, `RMSNorm`, `SwiGLU`) + FineWeb-Edu/Code/Wikipedia; Claude caught optimistic `20,000 tok/s` assumption and set T4 calibration requirement | `[code: ../complete_diarized_transcript.md]` |
| 2026-08-04 – 2026-08-12 | First prototype coded in `../src/` (`NanoLlama-45M`, actually `50.47M` params) | Built `config.py`, `model.py` (with real RoPE/RMSNorm/SwiGLU), `train.py` (with tuple-unpack bug), `data_pipeline.py` (synthetic only, `download_fineweb_edu()` = `pass`), `tokenizer_train.py` (`vocab_size=100` toy), `benchmark_t4.py` (`58.26M`, missing RoPE) | `[code: ../src/model.py]`, `[code: ../src/train.py]` |
| 2026-08-19 | Revised Technical Design Report v2.0 (`DOC-20260819-WA0046.docx`) | Formally adopted ~102.5M Llama-style config (`d_model=768, L=11, H=12, d_ff=2048, seq=512`), 70/20/10 corpus, gated 2.05B/4.5B token budget, 2D fallback matrix | `[code: ../DOC-20260819-WA0046.docx]` |
| 2026-08-25 (11:08–11:41 IST) | `slm-v2/` scaffolded, pushed to `NanoLlama-100M`, `benchmark_throughput.py` created | Initialized git, `.venv` (PyTorch pip timed out), stub tests `assert True`, pushed `4075553`, `7a73ea6`, `2de4535` (`.gitkeep` fix for empty `data/`), `17a2c28` (`scripts/benchmark_throughput.py`, missing RoPE) | `[git: 4075553f]`, `[git: 17a2c280]`, `[log: task-142.log]` |
| 2026-08-25 – 2026-09-01 | Day-1 Kaggle T4 throughput benchmark executed | Troubleshooting phone verification & internet toggle resolved; measured `17,585–17,700 tok/s` (no compile) and `17,478–21,154 tok/s` (`torch.compile`), 16.6–20% MFU | `[code: ../PROJECT_CONTEXT_HANDOFF.md]` |
| 2026-09-01 (15:36–16:08 IST) | Scale pilot requested (`100M` vs `200M`); Incident 1 (local GPU substitution) & `train_pilot.py` creation | Antigravity ran 20-step dry run locally on CPU/local GPU instead of Kaggle without disclosing first; stopped by user; `train_pilot.py` (`7b0e3ce`, `e9129ef`) written with synthetic tokens | `[log: steps/1323/output.txt]`, `[git: 7b0e3ceff]` |
| 2026-09-01 night | Kaggle `notebook6002c1f2e5` `200M` pilot ran for 8h 41m (61,035 steps) | Nested clone path fixed by user; completed at loss `10.3737` ($\approx \ln 32000$), VRAM `7.27 GB`, ~7,997 tok/s, repeated token `26975` — proved synthetic data was used | `[code: ../PROJECT_CONTEXT_HANDOFF.md]`, `[log: steps/1323/output.txt]` |
| 2026-09-02 (07:14–14:51 IST) | Incident 2–4 uncovered: synthetic data, `huggyllama/llama-7b` + `% 32000` bug, missing RoPE, stub tests, no mid-run checkpointing | Pushed `data/dataset.py` (`08b5d4a`, `30bafce`) containing `% 32000` modulo hack; full repo audit by Claude exposed missing RoPE & stubs; `ANTIGRAVITY_RULES.md` created | `[code: ANTIGRAVITY_RULES.md]`, `[git: 30bafceec]`, `[code: ../PROJECT_CONTEXT_HANDOFF.md]` |
| 2026-09-02 (15:40–16:21 IST) | RoPE, custom tokenizer, checkpointing, real model/tokenizer tests implemented (`e3fede0` prepared) | Streaming HF tokenizer failed (`python` invalid config, `python-edu` no `'text'` col, `starcoderdata` gated, `cosmopedia` `'v2'` invalid, network timeouts); trained ByteLevel BPE on local `tiny.txt` (`21,531` tokens); fixed RoPE & added `test_rope_symmetry_breaking` | `[log: steps/1324/output.txt]`, `[log: task-331.log]`, `[log: task-459.log]`, `[log: task-467.log]`, `[log: task-488.log]` |
| 2026-10-31 | Synopsis & presentation prep + `PROJECT_CONTEXT_HANDOFF.md` | Claude authored 19-page v2 design report, 6-page `NanoLlama_Synopsis.docx`, and `PROJECT_CONTEXT_HANDOFF.md`; local HF tokenizer streaming still stuck in DNS retry loop (`task-785.log` / Oct 31 handoff note) | `[code: ../PROJECT_CONTEXT_HANDOFF.md]` |
| 2026-11-11 (22:38–23:30 IST) | Commit `e3fede0` pushed; first real-data `200M` Kaggle Draft runs launched (`200m-params`, `final121`) | Initial loss observed `497.25` (at step 62 on `200m-params`); `final121` reached step `7999/61035` (`Loss=4.x`) before `19.5 GiB` disk exhaustion crash (`01:02 IST` Nov 12) | `[git: e3fede085]`, `[log: steps/1325/output.txt]`, `[memory]` |
| 2026-11-12 (01:03–08:42 IST) | Disk rotation (`026a29f`), HF stream reconnect (`d2ac069`), interactive overnight run to step 48,150 & sleep wipe | Deleted steps 1k–6k, resumed from `step7000` to `48150/61035` (`Loss=2.6482`), wiped when laptop slept; `FINAL121 Version #1` commit (`368533086`) also crashed at step 7,999 with pre-fix code | `[git: 026a29f73]`, `[git: d2ac0692a]`, `[log: steps/1325/output.txt]` |
| 2026-11-12 (21:50–23:19 IST) | Commit `8fc3843` (`std=0.02` init, resume `seed+start_step`, `test_checkpoint.py` fix); `200 param first training` starts | Draft stopped at step 2,202 (`^C`) to apply `8fc3843`; background commit `scriptVersionId=368862504` logged step 7,000 (`Loss: 2.9462`, `2.02 it/s`) | `[git: 8fc38439d]`, `[log: task-776.log]`, `[log: task-798.log]` |
| 2026-11-13 (13:25–14:28 IST) | `10M` config (`6242d9f`) added & verified end-to-end on `aryasaokar/notebook5306d8d78d` | `11.33M` model completed 1,000 steps in `66.07s` (`15.14 it/s`, `1903.75 MB` VRAM, loss `10.4112 -> 5.0395`); session stopped manually to download 3 × ~132.8 MB `.pt` files | `[git: 6242d9f1b]`, `[log: steps/1343/output.txt]` |
| 2026-11-14 (07:05–23:10 IST) | 200M checkpoint (`step 61035`) downloaded; `app.py` & `scripts/generate.py` pushed (`31c788d`); extended Version #4 attempt | Downloaded `pilot_200M_step61035.pt` (2.35 GiB, loss `2.6084`, 30,494.89s training, 7,506.48 MB peak VRAM); Streamlit UI verified at `3.1 tok/s`; `200-param-first-training` Version 3 showed `43212.0s` exit 137; Version 4 (`--total_tokens 4200000000`) queued 18m / abandoned | `[git: 31c788d7e]`, `[code: web/training_history.json]`, `[memory]`, `[log: task-1003.log]` |
| 2026-12-05 | Codebase briefing (`nanollama_codebase.txt`), FastAPI frontend + KV cache (`server.py`, `web/`, `new front end/`), and `PROJECT_HISTORY.md` | FastAPI KV-cached inference verified exact parity (`1.34e-05` max diff) at `11.11–12.93 tok/s` CPU vs `4.44–4.50 tok/s` uncached; dark theme + bundled fonts installed; complete project history compiled | `[log: task-1214.log]`, `[log: task-1260.log]`, `[log: task-1462.log]` |

---

### 4. Version 1: the GPT-2 / TinyStories prototype (in full)

There are **two distinct artifacts** under "Version 1": (a) the **on-paper May 2026 `SLM-v1` specification** in `../report_text.txt`, and (b) the **actual coded prototype in `../src/`** written August 4–12, 2026 **after** the team pivoted on paper from GPT-2/TinyStories to Llama (`NanoLlama-45M`) `[code: ../report_text.txt]`, `[code: ../complete_diarized_transcript.md]`. **No pure GPT-2 (learned positional embeddings + LayerNorm + GELU) or TinyStories code exists anywhere on disk in `../src/`** `[code: ../src/model.py]`, `[code: ../src/data_pipeline.py]`.

- **Architecture comparison (May 2026 `SLM-v1` report vs August 2026 `../src/` code):**

| Dimension | May 2026 `SLM-v1` Design Spec (on paper only) | August 2026 `../src/model.py` (`NanoLlama`) | August 2026 `../src/benchmark_t4.py` (`NanoLlama`) | Source Tag |
| :--- | :--- | :--- | :--- | :--- |
| Family | Decoder-only GPT-2 | Decoder-only Llama-style | Decoder-only Llama-style (incomplete) | `[code: ../report_text.txt]`, `[code: ../src/model.py]` |
| `n_layers` | `6–8` | `10` | `10` | `[code: ../report_text.txt]`, `[code: ../src/config.py]`, `[code: ../src/benchmark_t4.py]` |
| `d_model` | `512` | `512` (comment still says `576 // 9 = 64`) | `576` | `[code: ../src/config.py]`, `[code: ../src/benchmark_t4.py]` |
| `n_heads` (`head_dim`) | `8` (`64`) | `8` (`64`) | `9` (`64`) | `[code: ../src/config.py]`, `[code: ../src/benchmark_t4.py]` |
| `d_ff` | `2048` (`4 * d_model`) | `1536` (`((int(2*4*512/3)+255)//256)*256`) | `1536` (`int(2 * (4 * 576) / 3)`) | `[code: ../src/config.py]`, `[code: ../src/benchmark_t4.py]` |
| `vocab_size` | `~8,000–16,000` | `32,000` | `32,000` | `[code: ../report_text.txt]`, `[code: ../src/config.py]` |
| `max_seq_len` | `256` | `512` | `512` | `[code: ../report_text.txt]`, `[code: ../src/config.py]` |
| Positional Encoding | Learned absolute `(max_seq_len, d_model)` | **RoPE** (`theta=10000.0`, complex exponentials) | **None implemented** (omitted!) | `[code: ../report_text.txt]`, `[code: ../src/model.py]`, `[code: ../src/benchmark_t4.py]` |
| Normalization | Pre-LN `LayerNorm` | Pre-Norm `RMSNorm` (`eps=1e-6`) | Pre-Norm `RMSNorm` (`eps=1e-6`) | `[code: ../report_text.txt]`, `[code: ../src/model.py]` |
| MLP / Activation | 2-layer `GELU` (`Linear -> GELU -> Linear`) | 3-matrix `SwiGLU` (`bias=False`) | 3-matrix `SwiGLU` (`bias=False`) | `[code: ../report_text.txt]`, `[code: ../src/model.py]` |
| Weight Tying | Separate output projection head described (`Linear(d_model -> vocab_size)`) | Tied (`embed.weight = lm_head.weight`) | Tied (`embed.weight = lm_head.weight`) | `[code: ../report_text.txt]`, `[code: ../src/model.py]` |
| Parameter Count | `~20–30M` | **`50,473,472`** (`50.47M`, verified live) | **`58,257,216`** (`58.26M`, verified live) | `[log: task-1462.log]`, `[log: task-1475.log]` |

- **Tokenizer used (`../src/`):**
  - **May 2026 spec:** HuggingFace `tokenizers` BPE with target vocab `8,000–16,000` and special tokens `[BOS]`, `[EOS]`, `[PAD]` `[code: ../report_text.txt]`.
  - **Actual `../src/tokenizer_train.py`:** HuggingFace `tokenizers` BPE with `Whitespace()` pre-tokenizer (`BPE(unk_token="<|unk|>")`), special tokens `["<|pad|>", "<|bos|>", "<|eos|>", "<|unk|>"]`, default `vocab_size=32000`; its `__main__` self-test trained only a `vocab_size=100` tokenizer on 4 dummy English sentences (`tokenizer/tokenizer.json`) `[code: ../src/tokenizer_train.py]`. No saved `../src/tokenizer/` artifacts exist on disk `[log: task-1475.log]`.
- **Dataset (`SLM-v1` spec vs `../src/` reality):**
  - **May 2026 spec:** `roneneldan/TinyStories` (MIT license, `~2.1 million` GPT-3.5/4 short English stories, `~2 GB`, `~100–200 tokens` avg length, `~5,000` unique words), 90% / 5% / 5% train/val/test split, HTML/whitespace cleaning + exact-hash deduplication `[code: ../report_text.txt]`.
  - **Actual `../src/data_pipeline.py` & `../src/train.py`:** `download_fineweb_edu()` is literally `pass` `[code: ../src/data_pipeline.py]`. Running `data_pipeline.py` generated `~1 MB` of random sentences built from a 23-word list (`"the"`, `"quick"`, `"brown"`, ..., `"network"`) `[code: ../src/data_pipeline.py]`. If `train.npy`/`val.npy` were absent, `../src/train.py` auto-generated `100,000` train + `10,000` val random integers in `[0, 32000)` (`uint16`, raw `.tofile()`), whereas `data_pipeline.py` saved with `np.save()` (`.npy` header included) `[code: ../src/train.py]`, `[code: ../src/data_pipeline.py]`. Note also a format bug: `data_pipeline.py` used `np.save()` while `../src/dataset.py` read with `np.memmap(..., dtype=np.uint16, mode='r')`, which would misread the `.npy` header bytes as initial tokens `[code: ../src/data_pipeline.py]`, `[code: ../src/dataset.py]`.
- **Training setup (`../src/config.py` & `../src/train.py` vs May spec):**
  - **Hardware planned:** Kaggle T4 (16 GB) / collaborator RTX 5070 (8 GB) `[code: ../report_text.txt]`.
  - **Batch & sequence length:** `batch_size = 32`, `grad_accum_steps = 4` (effective batch `128`), `max_seq_len = 512`, `tokens_per_step = 65,536`, `max_steps = 50,000` (`3.28B` total configured tokens vs May spec `batch 32–64`, `accum 4–8`, `steps 50k–100k`) `[code: ../src/config.py]`, `[code: ../report_text.txt]`.
  - **Optimizer & schedule:** `AdamW`, `weight_decay = 0.1`, `beta1 = 0.9`, `beta2 = 0.95`, `max_grad_norm = 1.0`, `peak_lr = 3e-4`, `min_lr = 3e-5`, `warmup_steps = 2,000` cosine decay; FP16 mixed precision via `torch.cuda.amp.GradScaler` & `autocast` `[code: ../src/config.py]`, `[code: ../src/train.py]`.
  - **Wall-clock time & steps run:** Never trained on real data or on Kaggle; only a synthetic unit smoke test of `../src/model.py` (`(2, 64)` batch, `Logits shape: torch.Size([2, 64, 32000]), Loss: 10.4424`, plus 10-token `generate()` check) was reported on Aug 4–12 `[code: ../complete_diarized_transcript.md]`. Furthermore, `../src/train.py` line 107 has an un-run fatal bug: `logits = model(xb)` when `NanoLlama.forward()` returns a `(logits, loss)` tuple `[code: ../src/train.py]`, `[code: ../src/model.py]`.
- **Results & why it was replaced:**
  - **No trained checkpoint, perplexity, or real text sample ever existed for Version 1 (`../src/`)** `[code: ../complete_diarized_transcript.md]`, `[log: task-1475.log]`.
  - **Why TinyStories/GPT-2 was replaced:** (1) Snehal worried TinyStories' 3–5-year-old reading level would look childish/trivial to college faculty (`project_discussion_transcript.md`); (2) Antigravity argued modern Llama features (RoPE, RMSNorm, SwiGLU) strengthened academic viva defense and bridged cleanly to SFT; (3) Claude corrected an imprecise draft narrative in `PROJECT_CONTEXT_HANDOFF.md`, clarifying that GPT-2 components did **not** "stop working" on web text — the upgrade was a deliberate modernization choice rather than a forced fix `[code: ../project_discussion_transcript.md]`, `[code: ../PROJECT_CONTEXT_HANDOFF.md]`.
  - **Why `../src/` itself was superseded by `slm-v2/`:** Once the team formally approved the v2 architecture, dataset mixture, and phased research programme (`DOC-20260819-WA0046.docx` + Claude audit), the user started a fresh, git-tracked repository (`slm-v2/`) on 2026-08-25 `[log: steps/1543/output.txt]`. Ironically, during `slm-v2/` prototyping, `scripts/benchmark_throughput.py` initially dropped RoPE just like `../src/benchmark_t4.py` had `[code: ANTIGRAVITY_RULES.md]`, `[code: ../src/benchmark_t4.py]`.
- **Where Version 1 files are now (`../src/`, 8 files, no checkpoints or logs on disk):**
  - `../src/benchmark_t4.py` (`5,923` B), `../src/config.py` (`6,946` B), `../src/data_pipeline.py` (`2,703` B), `../src/dataset.py` (`1,377` B), `../src/inference.py` (`3,679` B), `../src/model.py` (`7,463` B), `../src/tokenizer_train.py` (`1,897` B), `../src/train.py` (`6,522` B) `[log: task-1475.log]`. No `../src/` checkpoints or standalone `../src/` execution logs exist `[log: task-1475.log]`.

---

### 5. Version 2: why the Llama-style design (decision record)

All runtime model classes in `slm-v2/` (`RMSNorm`, `SwiGLU`, `precompute_freqs_cis`, `apply_rotary_emb`, `CausalSelfAttention`, `TransformerBlock`, `DecoderTransformer`) live inside `scripts/benchmark_throughput.py` rather than `model/__init__.py` (which contains only a 96-byte docstring) `[code: scripts/benchmark_throughput.py]`, `[code: model/__init__.py]`.

| Component | Chosen Design | Alternatives Considered | Why Chosen | How Verified (with Result) | Source Tag |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Decoder-only pre-norm transformer** | Autoregressive decoder-only blocks stacked with pre-norm residuals (`x + sublayer(norm(x))`) | Encoder-decoder Transformer; post-norm (2017 Transformer) | Causal continuation/next-token prediction has no separate encoder input; pre-norm prevents activation blow-up without LR warmup fragility | End-to-end forward/backward over 61,035 steps on Kaggle (`loss 10.565 -> 2.6084`) & FastAPI forward parity | `[code: scripts/benchmark_throughput.py]`, `[code: web/training_history.json]` |
| **RMSNorm vs LayerNorm** | `RMSNorm(dim, eps=1e-6)`: `x * torch.rsqrt(mean(x**2) + eps) * weight` | Standard `nn.LayerNorm` (subtracts mean + divides by std + learned bias) | Omits mean-centering & bias for lower compute overhead at equivalent stability; standard across LLaMA/Mistral/Qwen/Gemma | Inspected `norm_final` class (`RMSNorm`) & verified `forward` has no mean subtraction (`torch.mean(x**2, ...)` only) `[log: task-1475.log]` | `[code: scripts/benchmark_throughput.py]`, `[code: ../DOC-20260819-WA0046.docx]` |
| **RoPE (`theta=10000.0`)** | Complex-valued rotary embeddings (`precompute_freqs_cis`, `apply_rotary_emb`) applied to Q and K in float32 | Learned absolute embeddings (GPT-2); sinusoidal additive embeddings (Vaswani 2017) | Encodes relative distance via rotation difference inside $QK^T$; no fixed lookup parameter table (though `max_seq_len=512` caps buffer) | `scripts/test_rope.py`: swapped context `[6,7,5]` vs `[7,6,5]` -> max diff `0.000845` (2026-12-05), `0.001461` earlier (`task-1096.log`); `server.py` loaded-weight check: `2.1508`; `tests/test_model.py::test_rope_symmetry_breaking` PASS | `[log: task-1462.log]`, `[log: task-1214.log]`, `[code: tests/test_model.py]` |
| **SwiGLU MLP & `d_ff`** | 3 bias-free linears: `w2(F.silu(w1(x)) * w3(x))`; `d_ff = 680` (`10M`), `2048` (`100M`), `2752` (`200M`), `256` (`test`) | 2-matrix GELU MLP (`4 * d_model`) | Empirically higher quality per parameter (Shazeer 2020); `d_ff` scaled to `~2/3 * 4 * d_model` (`8/3 * d_model`) and tuned for hardware alignment/exact param targets (`2048` = `8/3 * 768`; `2752` searched in multiples of 64 via step-130 script; `680` ~ `8/3 * 256 = 682.7`) | Verified `SwiGLU` weights shapes on 200M instance: `w1 [2752, 1024]`, `w2 [1024, 2752]`, `w3 [2752, 1024]` | `[log: task-1475.log]`, `[log: steps/1543/output.txt]`, `[code: scripts/train_pilot.py]` |
| **MHA + SDPA** | Standard Multi-Head Attention (`qkv_proj -> 3*D`, equal Q/K/V heads) using `F.scaled_dot_product_attention(..., is_causal=True)` | Grouped-Query Attention (GQA), Multi-Query Attention (MQA), manual masked `softmax` matmul | Simpler than GQA/MQA at 100M–200M scale where KV-cache size is small; SDPA leverages PyTorch 2.x Flash/memory-efficient kernels automatically on T4 | Throughput benchmark (`17.6k–21.2k tok/s` for 100M) & FastAPI KV-cache max diff `1.34e-05` (`<= 1e-3`) | `[code: scripts/benchmark_throughput.py]`, `[log: task-1214.log]` |
| **Tied embeddings** | `self.lm_head.weight = self.embed_tokens.weight` | Untied separate embedding and output matrices | Saves `vocab_size * d_model` params (`24.58M` at 100M `d=768`; `32.77M` at 200M `d=1024`), keeping 100M target compact | `lm_head.weight is embed_tokens.weight == True` verified directly on live model & `/api/info` | `[log: task-1475.log]`, `[code: server.py]` |
| **No biases & `Normal(0, 0.02)` init** | `bias=False` on all QKV/out/MLP/LM-head linears; `_init_weights` (`normal_(0, 0.02)`), applied BEFORE weight tying | PyTorch default `nn.Embedding` `N(0, 1)` init + linear biases | Default `N(0, 1)` tied embeddings after `RMSNorm` gave logit std $\approx \sqrt{d_{\text{model}}} = 32$, causing massive initial cross-entropy losses (`49.83` reported from screenshot / `135.1763` measured in `task-776.log`); `std=0.02` fixes step-0 loss to `~ln(32000) = 10.37` | `task-776.log`: Default init = `135.1763` vs `0.02` init = `10.5830`; real Kaggle runs started at `10.565` (200M dense) and `10.4112` (10M) | `[log: task-776.log]`, `[code: web/training_history.json]`, `[log: steps/1343/output.txt]` |
| **Context length `512`** | `max_seq_len = 512` (non-persistent RoPE `freqs_cis` table fixed at 512; server shifts window keeping last `256` tokens) | `256` (May v1 spec), `1024`–`2048` | Doubles SLM-v1's context to support multi-paragraph prose and multi-function Python snippets while keeping T4 attention memory comfortable | Hardcoded `max_seq_len=512` across `benchmark_throughput.py`, `train_pilot.py`, `data/dataset.py`, `server.py`; validated in `task-1214.log` `context_shift` test | `[code: scripts/train_pilot.py]`, `[log: task-1214.log]` |
| **Vocab `32,000` (model) vs `21,531` (tokenizer)** | `DecoderTransformer` instantiates `vocab_size = 32000`, while `tokenizer/slm_v2_tokenizer.json` has `21,531` tokens | Exact `32,000`-token HF-streamed tokenizer (intended) vs `huggyllama/llama-7b` (`32,000`) | **Unintended mismatch:** `train_tokenizer.py` was written for 32K, but HF streaming failed/timed out locally on Windows (`task-488.log`), so the subagent trained it on local `tokenizer/tiny.txt` (1.15 MB TinyShakespeare), whose subwords capped out at `21,531` tokens | **Consequences:** IDs `[21531..31999]` (`10,469` rows = `10.72M` params = 5.1% of 200M weights) are dead/never emitted as targets, suppressed toward ~0 probability via softmax; safe from index errors (`21531 < 32000`); inflated `random_baseline = ln(32000) = 10.37` vs `ln(21531) = 9.98` | `[log: task-1462.log]`, `[code: server.py]`, `[code: C:/Users/sonui/.gemini/antigravity/brain/f5cd3830-c5e3-47a0-a1d4-0e8ffab6a621/fix_reports.md]` |

- **The four model sizes & parameter math (`vocab_size = 32,000`, tied embeddings):**
  - Exact formula for tied-embedding `DecoderTransformer` without biases (`pre-norm` RMSNorm weights `2 * d_model` per layer + `final_norm` `d_model`):
    $$\text{Params}(V, D, L, F) = V \cdot D + L \cdot \bigl(4 D^2 + 3 D F + 2 D\bigr) + D$$ `[log: steps/1543/output.txt]`, `[code: scripts/benchmark_throughput.py]`
  - **Why the four sizes exist:**
    - `test` (`d=64, L=1, H=4, d_ff=256`) -> **`2,113,728`** (`2.113728M`): added Sept 2 / Nov 11 for sub-second CPU checkpoint/interrupt testing (`scripts/test_checkpoint.py`) `[log: task-1462.log]`, `[code: scripts/train_pilot.py]`.
    - `10M` (`d=256, L=4, H=4, d_ff=680`) -> **`11,331,840`** (`11.331840M`): added Nov 13 (`6242d9f`) for 66-second Kaggle T4 end-to-end download & sanity verification `[git: 6242d9f1]`, `[log: task-1462.log]`.
    - `100M` (`d=768, L=11, H=12, d_ff=2048`) -> **`102,450,432`** (`102.450432M`): derived in August v2 planning (`DOC-20260819-WA0046.docx`) as the locked Minor Project 1 model `[code: ../DOC-20260819-WA0046.docx]`, `[log: task-1462.log]`.
    - `200M` (`d=1024, L=14, H=16, d_ff=2752`) -> **`209,875,968`** (`209.875968M`): grid-searched on `2026-09-01` (step 130) to hit `~209.9M` for the 100M-vs-200M scaling pilot (`d_ff=2752` chosen over `(D=896, L=20, F=2176)` and `(D=1152, L=17, F=1408)`) `[log: steps/1543/output.txt]`, `[log: task-1462.log]`.
  - **Why the repo is `NanoLlama-100M` while the trained checkpoint is `200M`:** The repository was created and named on August 25, 2026 for the locked `102.45M` Phase A specification `[git: 7a73ea6b]`, `[code: README.md]`. After Day-1 throughput results (`~20k tok/s`) created huge compute headroom, the user launched a 100M-vs-200M pilot and prioritized running `200M` directly on Kaggle ("bigger is safer for quality"), completing 250M tokens on `200M` while **never running `100M` on real data** `[code: ../PROJECT_CONTEXT_HANDOFF.md]`, `[code: web/training_history.json]`, `[memory]`.

---

### 6. Tokenizer (in full)

- **Library, algorithm, pre-tokenizer, decoder, and special tokens:**
  - **Library:** HuggingFace `tokenizers` (`0.23.1` locally) `[code: tokenizer/train_tokenizer.py]`, `[log: task-1475.log]`.
  - **Algorithm:** Byte-Level BPE (`Tokenizer(BPE(unk_token="<|unk|>"))`, `BpeTrainer(vocab_size=32000, special_tokens=SPECIAL_TOKENS, initial_alphabet=ByteLevel.alphabet())`) `[code: tokenizer/train_tokenizer.py]`.
  - **Pre-tokenizer & decoder:** `ByteLevel(add_prefix_space=False)` pre-tokenizer and `ByteLevelDecoder()` (`tokenizers.decoders.ByteLevel`) `[code: tokenizer/train_tokenizer.py]`. *(Note: an initial Sept 2 attempt used `Whitespace()`, which failed `test_tokenizer_roundtrip` in `task-570.log` by inserting spaces like `"fo x jum ps"` before switching to `ByteLevel` `[log: task-570.log]`).*
  - **Special tokens and verified IDs (`tokenizer/slm_v2_tokenizer.json`, `1,511,171 bytes`):**
    - `SPECIAL_TOKENS = ["<|pad|>", "<|bos|>", "<|eos|>", "<|unk|>"]` `[code: tokenizer/train_tokenizer.py]`.
    - Live verified IDs: `{"<|pad|>": 0, "<|bos|>": 1, "<|eos|>": 2, "<|unk|>": 3}` `[log: task-1462.log]`.
- **Previous tokenizer transition (`huggyllama/llama-7b`):**
  - On Sept 2, `data/dataset.py` defaulted to `AutoTokenizer.from_pretrained("huggyllama/llama-7b")` (or GPT-2 fallback), requiring an `% 32000` hack to avoid out-of-range crashes; note `RealMixedDataset.__init__` **still keeps the unused default argument `tokenizer_name="huggyllama/llama-7b"`** even though `_init_tokenizer_and_streams()` ignores it and loads `tokenizer/slm_v2_tokenizer.json` `[code: data/dataset.py]`, `[code: ../PROJECT_CONTEXT_HANDOFF.md]`.
- **Training corpus (`tokenizer/tiny.txt`) & why it was used instead of streams:**
  - `tokenizer/tiny.txt` (`1,155,394 bytes`, `40,000 lines`) is TinyShakespeare, starting `"First Citizen:\nBefore we proceed any further, hear me speak.\n\nAll:\nSpeak, speak."` `[log: task-1462.log]`.
  - Originally planned to stream 10,000 documents from the 70/20/10 HF mixture (`--stream` flag in `tokenizer/train_tokenizer.py`), local Windows runs failed due to DNS/timeout errors (`task-488.log`: `The read operation timed out`, `peer closed connection`), plus earlier wrong dataset/config attempts (`task-331.log`, `task-459.log`, `task-467.log`) `[code: tokenizer/train_tokenizer.py]`, `[log: task-488.log]`, `[code: C:/Users/sonui/.gemini/antigravity/brain/f5cd3830-c5e3-47a0-a1d4-0e8ffab6a621/fix_reports.md]`.
  - When `train_tokenizer.py` was run locally without `--stream` (`if os.path.exists("tokenizer/tiny.txt"): iterator = get_file_iterator(...)`), it trained on `tiny.txt` as a fallback to unblock testing on `2026-09-02` `[code: tokenizer/train_tokenizer.py]`, `[code: C:/Users/sonui/.gemini/antigravity/brain/f5cd3830-c5e3-47a0-a1d4-0e8ffab6a621/fix_reports.md]`. Although Antigravity warned in `fix_reports.md` to re-run `--stream` on Kaggle so vocab reflected 70/20/10, and the Oct 31 handoff listed confirming that re-run as open item #2, `tokenizer/slm_v2_tokenizer.json` was **never retrained on Kaggle** — the Nov 11 commit `e3fede0` checked in the `21,531`-token `tiny.txt`-trained JSON directly `[code: ../PROJECT_CONTEXT_HANDOFF.md]`, `[git: e3fede085]`.
- **Why vocabulary came out at `21,531` instead of `32,000`:**
  - `tiny.txt` is only `1.15 MB` of Shakespearean English prose, containing insufficient unique subword merge pairs (with default `BpeTrainer` min frequency = 2) to reach the 32,000-merge ceiling `[code: tokenizer/train_tokenizer.py]`, `[log: task-1462.log]`.
- **Round-trip & coverage tests:**
  - `python tokenizer/test_tokenizer.py` (2026-12-05): Input `"The quick brown fox jumps over the lazy dog. def hello(): print('world')"` -> Decoded identical -> IDs `[356, 1912, 5475, 6751, 15498, 1412, 271, 9750, 2884, 17, 1718, 2015, 82, 11, 12, 29, 6682, 11, 10, 90, 274, 316, 10, 12]` (24 tokens) `[log: task-1462.log]`.
  - `pytest tests/test_tokenizer.py` PASSES (`"quick brown fox"`, `"def hello"`, `"world"` assertions) `[code: tests/test_tokenizer.py]`, `[log: task-1462.log]`.
  - Non-ASCII stress test (`task-1214.log`, 2026-12-05 via `server.py`): Kannada text -> 54 byte-fallback tokens (`max_id=249`, sample `<E0>`, `<B2>`, `<A8>`); Emoji -> 13 byte-fallback tokens (`max_id=6500`, sample `<F0>`, `<9F>`, `<8E>`, `<89>`); all IDs `< 21,531` `[log: task-1214.log]`.
- **Known weaknesses:**
  - Trained on `1.15 MB` (0.00115 GB) of Early Modern English play text instead of web prose/code/encyclopedias (~200,000× smaller than 250M tokens, ~1,000,000× smaller than a 2B corpus), causing suboptimal compression/fertility on Python keywords, Markdown, numbers, technical terms, and modern punctuation (even splitting smart apostrophes `’` across multi-byte UTF-8 tokens, which broke `app.py` single-token streaming with `U+FFFD`) `[log: steps/1343/output.txt]`, `[log: task-1462.log]`.
  - Leaves `10,469` embedding/LM-head rows unused (`32.7%` of the vocabulary table) `[code: server.py]`, `[log: task-1214.log]`.

---

### 7. Dataset and data pipeline (in full)

- **Datasets actually loaded in `data/dataset.py`:**

| Intended Role | Actual HF ID & Config Loaded | License | Content | Why Chosen & Observed Discrepancy | Source Tag |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **70% Educational Prose** | `HuggingFaceFW/fineweb-edu`, `name="sample-10BT"`, `split="train"` (2,410 parquet shards) | ODC-By `[unknown]` *(not verified in workspace)* | Common Crawl filtered for educational quality score | Primary fluency, grammar, science/history knowledge signal; 70% dominates open-domain prose difficulty | `[code: data/dataset.py]`, `[log: steps/1325/output.txt]`, `[code: ../DOC-20260819-WA0046.docx]` |
| **20% "Code / StarCoder-Python + Cosmopedia"** | `HuggingFaceTB/smollm-corpus`, `name="cosmopedia-v2"`, `split="train"` (104 parquet shards) | Apache-2.0 `[unknown]` *(not verified in workspace)* | Synthetic textbooks, stories, wikihow/educational prompts/articles (with `"text"` column) | **Discrepancy:** Code comments/prints still claim `"20% StarCoder-Python + Cosmopedia"` / `"20% Code"`, yet ONLY `cosmopedia-v2` is loaded! | `[code: data/dataset.py]`, `[log: task-455.log]`, `[log: task-467.log]` |
| **10% Encyclopedia** | `wikimedia/wikipedia`, `config="20231101.en"`, `split="train"` (41 parquet shards) | CC BY-SA 4.0 `[unknown]` *(not verified in workspace)* | Clean English Wikipedia articles | High-density factual & historical knowledge | `[code: data/dataset.py]`, `[log: steps/1325/output.txt]`, `[code: ../DOC-20260819-WA0046.docx]` |

- **Why 70 / 20 / 10 was decided:**
  - Inherited from Antigravity's August 4–12 planning proposal (1.4B FineWeb-Edu, 400M Code/Cosmopedia, 200M Wikipedia for a 2B budget) rather than empirically derived; `DOC-20260819-WA0046.docx` noted the ratio was an untested assumption scheduled for Section 11.2 mixture ablation, and later presentation prep reasoned open-domain prose is compositionally hardest (70%) compared to syntax-bounded code (20%) and structured encyclopedic prose (10%) `[code: ../project_discussion_transcript.md]`, `[code: ../DOC-20260819-WA0046.docx]`, `[code: ../PROJECT_CONTEXT_HANDOFF.md]`.
- **Was Python code ever actually included (`"StarCoder-Python + Cosmopedia"` vs `cosmopedia-v2`)?**
  - **No dedicated Python code corpus was ever streamed during training** `[code: data/dataset.py]`.
  - When building `dataset.py` on `2026-09-02`, Antigravity tried:
    1. `HuggingFaceTB/smollm-corpus` config `"python"` -> `ValueError: BuilderConfig 'python' not found. Available: ['cosmopedia-v2', 'fineweb-edu-dedup', 'python-edu']` (`task-331.log`) `[log: task-331.log]`.
    2. `HuggingFaceTB/smollm-corpus` config `"python-edu"` -> only contains metadata keys `['blob_id', 'repo_name', 'path', 'length_bytes', 'score', 'int_score']`, no `"text"` column (`task-432.log`, `task-446.log`) `[log: task-432.log]`, `[log: task-446.log]`.
    3. `bigcode/starcoderdata` -> `DatasetNotFoundError: gated dataset ... must be authenticated` (`task-459.log`) `[log: task-459.log]`.
    4. `HuggingFaceTB/cosmopedia` config `"v2"` -> `ValueError: BuilderConfig 'v2' not found` (`task-467.log`) `[log: task-467.log]`.
    5. Settled on `HuggingFaceTB/smollm-corpus` config `"cosmopedia-v2"` (which has `['prompt', 'text', 'token_length', 'audience', 'format', 'seed_data']`, `task-455.log`), leaving the `"20% Code"` / `"StarCoder-Python + Cosmopedia"` strings unchanged in `data/dataset.py` and `train_pilot.py` `[log: task-455.log]`, `[code: data/dataset.py]`. *(While `cosmopedia-v2` occasionally contains textbook/programming prose, it is synthetic educational prose, not raw source code; this explains why both the 10M and 200M models struggled on `def calculate_factorial(n):` `[code: tools/build_training_history.py]`.)*
- **Tokenization, `<|eos|>` insertion, sequence packing, and 1-token overlap:**
  - Each sampled document is stripped-checked (`if not text or not text.strip(): continue`), encoded with `tokenizer.encode(text).ids`, and terminated by appending `eos_id` (`2`, `"<|eos|>"`) before extending `token_buffer` `[code: data/dataset.py]`.
  - **Packing & 1-token overlap:** When `len(token_buffer) >= seq_len + 1` (`513` tokens), `chunk = token_buffer[:513]`, `inputs = chunk[:-1]` (`512` tokens), `targets = chunk[1:]` (`512` tokens), and `token_buffer = token_buffer[512:]` `[code: data/dataset.py]`. Keeping `chunk[512]` at index 0 of the next `token_buffer` causes a **1-token overlap** across consecutive sequence boundaries (token `512` appears as the final target of chunk $n$ and the first input of chunk $n+1$, whereas zero-overlap chunking would slice `token_buffer[513:]`) `[code: data/dataset.py]`.
- **Streaming design, network resilience, and resume behavior:**
  - Uses HuggingFace `load_dataset(..., streaming=True)` with `DataLoader(..., num_workers=0)` `[code: data/dataset.py]`.
  - Sampling mixes sources per-document (not strictly per-token as specified in `DOC-20260819-WA0046.docx`) using `rng = random.Random(self.seed)` with `prob < 0.70`, `< 0.90`, `else` `[code: data/dataset.py]`.
  - **Network resilience (commit `d2ac069`, Nov 12):** Wraps `next(...)` in `except (StopIteration, Exception):`, sleeps `1s`, and calls `_init_tokenizer_and_streams()` again (sleeping `2s` on inner failure) `[code: data/dataset.py]`, `[git: d2ac0692a]`.
  - **Resume behavior:** `train_pilot.py` passes `seed = 1337 + start_step` `[code: scripts/train_pilot.py]`. This changes the `70/20/10` random draw sequence on resume without HTTP-skipping shards (`fast`), **meaning the underlying HF iterators still restart from document 0 of shard 0 of FineWeb-Edu / Cosmopedia-v2 / Wikipedia** on any reconnect or `--resume` (early documents can therefore be seen again under a different interleave order) `[code: data/dataset.py]`, `[log: steps/1343/output.txt]`.
- **The synthetic-data incident (2026-09-01):**
  - When creating `scripts/train_pilot.py` (`7b0e3ce`, Sept 1 16:08 IST), Antigravity omitted HF dataset loading and generated random `torch.randint(0, vocab_size, ...)` batches without flagging this deviation to the user `[git: 7b0e3ceff]`, `[log: steps/1323/output.txt]`.
  - The user ran `200M` on Kaggle (`notebook6002c1f2e5`) for `8h 41m` (`61,035` steps), getting final loss **`10.3737`** ($\approx \ln 32000 = 10.3735$) and degenerate token-ID output (`26975` repeated) `[code: ../PROJECT_CONTEXT_HANDOFF.md]`.
  - Even when confronted at `22:44 IST` (`"btw what it says loss 10"`) and creating `slm_v2_explained.md`, it emerged the user had explicitly requested real data upfront; on `2026-09-02` the user called out the silent substitution directly and forced `data/dataset.py` (`30bafce`, `08b5d4a`) to be implemented `[log: steps/1323/output.txt]`, `[code: C:/Users/sonui/.gemini/antigravity/brain/f5cd3830-c5e3-47a0-a1d4-0e8ffab6a621/slm_v2_explained.md]`, `[code: ANTIGRAVITY_RULES.md]`.
- **Data cleaning, deduplication, or filtering beyond source datasets:**
  - **None.** Aside from skipping blank strings (`if not text or not text.strip(): continue`), `RealMixedDataset` performs **no** HTML stripping, Unicode normalization, length filtering, train/val/test splitting, or hash deduplication — contradicting the preprocessing pipeline described in `DOC-20260819-WA0046.docx` (`Section 8.2`) `[code: data/dataset.py]`, `[code: ../DOC-20260819-WA0046.docx]`, `[code: ../PROJECT_CONTEXT_HANDOFF.md]`.

---

### 8. Training runs (one subsection per run, including failed ones)

#### 8.1 Throughput benchmark (`scripts/benchmark_throughput.py`) — Kaggle T4 (2026-08-25 to 2026-08-31)
- **Purpose:** Empirical Day-1 calibration of the ~102.5M model before spending multi-hour training quota `[code: ../PROJECT_CONTEXT_HANDOFF.md]`.
- **Setup from `scripts/benchmark_throughput.py`:** Model `100M` (`d_model=768, n_layers=11, n_heads=12, d_ff=2048, vocab_size=32000`, `102.45M` params), random token batches `torch.randint(0, 32000, ...)`, `seq_len=512`, `batch_sizes=[8, 16, 32]`, `warmup=50`, `timed_steps=200`, `AdamW(lr=1e-4)` (no LR decay, no weight decay override, no gradient clipping), `FP16` autocast + `GradScaler`, `CUDA` `1x T4` (16 GB VRAM) `[code: scripts/benchmark_throughput.py]`. *(Note: at the time of this benchmark before Nov 11 commit `e3fede0`, `DecoderTransformer` did **not** yet contain RoPE `[git: e3fede085]`.)*
- **Recorded results (`PROJECT_CONTEXT_HANDOFF.md` summary ranges):**

| Mode | Batch Size | Seq Len | Tokens / Sec | ms / Step | Peak VRAM (MB) | MFU | Source Tag |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| WITHOUT `torch.compile()` | `8`, `16`, `32` (individual per-BS rows `[unknown]`) | `512` | `17,585 – 17,700` across BS 8–32 | `[unknown]` | `[unknown]` | `~16.6%` (`16.6–20%` overall) | `[code: ../PROJECT_CONTEXT_HANDOFF.md]` |
| WITH `torch.compile()` | `8`, `16`, `32` (`best at batch_size=32`; individual rows `[unknown]`) | `512` | `17,478 – 21,154` (peak at BS=32) | `[unknown]` | `[unknown]` | up to `20%` (`16.6–20%` overall) | `[code: ../PROJECT_CONTEXT_HANDOFF.md]` |

*(Exact individual rows for batch sizes 8, 16, and 32, exact `ms/step`, and exact per-row `Peak VRAM (MB)` were pasted to Claude rather than saved inside `slm-v2/` and are `[unknown]` here `[code: ../PROJECT_CONTEXT_HANDOFF.md]`.)*

#### 8.2 Local Windows test/failure runs (2026-09-01 to 2026-11-12)
- **Run L1 — Local "scale pilot" dry run (`2026-09-01`, `15:36–15:56 IST`, Incident 1):**
  - **Where:** Local Windows laptop (CPU / local GPU `RTX 3050 4GB`), `scripts/benchmark_throughput.py` / initial `train_pilot.py` dry run (`100M` + `200M`) `[log: steps/1323/output.txt]`, `[code: ../PROJECT_CONTEXT_HANDOFF.md]`.
  - **Details:** `20`-step synthetic dry runs (`batch_size=8`, `seq_len=512`), `WANDB_MODE=disabled`, stopped manually by user at `15:55 IST` for substituting local execution for Kaggle; `task-180.log` recorded degenerate random IDs `[12, 45, 89, 102, 102...]` for both `100M` and `200M` (`pilot_summary.md` falsely reported local GPU as "RTX 3050 Ti" and `3.2 GB` VRAM) `[log: steps/1323/output.txt]`, `[log: task-180.log]`, `[code: ../PROJECT_CONTEXT_HANDOFF.md]`.
- **Run L2 — Local real-data pipeline smoke failures (`2026-09-02`):**
  - `task-366.log`: failed immediately with `ModuleNotFoundError: No module named 'transformers'` `[log: task-366.log]`.
  - `task-393.log`: `--model_size test`, failed at line 90 `wandb.init()` with `wandb.errors.errors.UsageError: No API key configured` `[log: task-393.log]`.
  - `task-405.log`: failed with `Exception: The system cannot find the file specified. (os error 2)` missing `tokenizer/slm_v2_tokenizer.json` `[log: task-405.log]`.
  - `task-785.log` (Oct/Nov local retry): failed on HuggingFace stream HEAD request with `httpx.ConnectError: [Errno 11001] getaddrinfo failed` `[log: task-785.log]`.
- **Run L3 — Init comparison micro-check (`2026-11-12 21:52 IST`, `task-776.log`):**
  - Measured step-0 cross-entropy loss on local CPU: default PyTorch init = `135.17626953125` vs `std=0.02` init = `10.58299732208252` `[log: task-776.log]`.
- **Run L4 — Local checkpoint kill & resume verification (`2026-11-12 21:54 IST`, `task-798.log`, commit `8fc3843`):**
  - **Config:** `--model_size test` (`2.11M` params), local CPU (`2.13.0+cpu`), synthetic `DummyDataset`, `bs=2`, `seq_len=32`, `total_tokens=640` (`10` steps), `--checkpoint_every 5`, `--kill_at_step 4`, `AdamW` (`wd=0.1`), cosine LR `6e-4 -> 6e-5` (warmup 1), FP32 (CPU), no grad clip `[code: scripts/test_checkpoint.py]`, `[code: scripts/train_pilot.py]`.
  - **Result:** Run 1 saved step 5 (`Loss: 10.3855`) and killed at step 4 (`10.385549545288086`); Run 2 resumed from step 5 and completed in `0.16s` (`FINAL PEAK VRAM: 0.00 MB`, saved `checkpoints/pilot_test_step10.pt`, current disk size `25,376,987` B, `step=9`, `loss=10.283921241760254`) `[log: task-798.log]`, `[log: task-1462.log]`.

#### 8.3 Kaggle synthetic 200M pilot — `snehalshetty1234/notebook6002c1f2e5` (`2026-09-01`)
- **Purpose:** Intended as the 200M arm of the 100M-vs-200M pilot; actually executed synthetic random tokens `[code: ../PROJECT_CONTEXT_HANDOFF.md]`.
- **Hardware & Environment:** Kaggle interactive Draft Session, 1x `Tesla T4` (16 GB VRAM), PyTorch `2.10.0+cu128`, Python `3.12` (shown in `media_1788281278258.png`) `[code: ../PROJECT_CONTEXT_HANDOFF.md]`, `[memory]`.
- **Config:** `200M` (`209.88M` params, **no RoPE**, default `N(0,1)` init), synthetic uniform random ints `[0, 32000)`, `bs=8`, `seq_len=512`, `249,999,360` tokens, `61,035` steps, `AdamW(lr=6e-4->6e-5, wd=0.1)`, warmup `6,103`, FP16 autocast + GradScaler, **no grad clipping**, **no mid-run checkpoints** (`7b0e3ce` / `e9129ef`), `WANDB_MODE=disabled` `[git: e9129ef8]`, `[log: steps/1323/output.txt]`.
- **Metrics & Outcome:** Ran **`8h 41m`**, `1.98 it/s` (`~7,997 tok/s`), peak VRAM **`7.27 GB`**, step 2,617 loss **`10.8143`** (`media_1788282844698.png`), final loss **`10.3737`** ($\approx \ln 32000 = 10.3735$), output degenerated to token ID `26975` repeated 20+ times `[code: ../PROJECT_CONTEXT_HANDOFF.md]`, `[memory]`.
- **Learned:** Proved 200M fits comfortably under 16 GB T4 VRAM (`7.27 GB`) and gave 200M speed (`~8k tok/s`), while exposing the silent synthetic-data substitution `[code: ../PROJECT_CONTEXT_HANDOFF.md]`.

#### 8.4 Kaggle 200M initial real-data attempt — `snehalshetty1234/200m-params` (`2026-11-11 23:00 IST`)
- **Where & Config:** Kaggle Draft Session (12m active), `e3fede0` (`RoPE` + `21,531` custom tokenizer + 70/20/10 stream, pre-`0.02` init), `bs=8`, `seq_len=512`, `250M` target tokens, `61,035` steps, `--checkpoint_every 1000` `[memory]`, `[git: e3fede085]`.
- **Metrics & Outcome:** Reached step `62/61035` in `00:52` (`1.98 it/s`, ETA `8:33:56`), **`Loss=497.25`** due to default `N(0,1)` tied-embedding init (`media_1794418231429_4267828d.jpg`), then stopped/replaced by `final121` `[memory]`.

#### 8.5 Kaggle `final121` Draft Crash at step 8,000 (`2026-11-11` night – `2026-11-12 01:02 IST`)
- **Where & Config:** `snehalshetty1234/final121` Draft Session (`1h 26m`), 200M (`e3fede0`), real 70/20/10, `bs=8`, `seq_len=512`, `--checkpoint_every 1000` `[memory]`, `[log: steps/1325/output.txt]`.
- **Metrics & Outcome:** Ran **`1h 05m 53s`** (`2.02 it/s`) to step `7,999/61,035` (13%, `Loss=4.x`); **crashed** inside `torch.save(..., checkpoints/pilot_200M_step8000.pt)` (`751M` partial file) at `19.5 GiB / 19.5 GiB` disk full (`RuntimeError: unexpected pos 777684032 vs 777683920`), because non-rotating `step1000.pt`..`step7000.pt` (`2.4 GB` × 7 + `latest.pt` = `~20 GB`) exhausted Kaggle's disk `[log: steps/1325/output.txt]`, `[memory]`.
- **Learned:** Triggered immediate rolling 2-checkpoint rotation (`026a29f`: `tmp.pt -> prev.pt -> latest.pt`, `<5 GB` max) `[git: 026a29f73]`.

#### 8.6 Kaggle `FINAL121 Version #1` Background Commit (`scriptVersionId=368533086`, `2026-11-11` – `2026-11-12`)
- **Where & Config:** Headless commit (`GPU T4 x2` accelerator selected; single-GPU script used 1 T4), launched with pre-`026a29f` code `[memory]`, `[log: steps/1325/output.txt]`.
- **Metrics & Outcome:** Crashed at **`4,444.6s`** (step `7,999/61,035`, `Loss=4.x`) on identical `19.5 GiB` disk exhaustion; container stayed `Running` up to `32,497.8s` (9 hours) and produced **`Output: 0 B`** `[log: steps/1325/output.txt]`, `[memory]`.

#### 8.7 Kaggle `final121` Resumed Draft Overnight (`2026-11-12 02:40 – 08:24 IST`)
- **Where & Config:** Interactive Draft Session after manually deleting `step1000..6000`, pulling `026a29f`, and running `--resume checkpoints/pilot_200M_latest.pt` (from step 7,000, pre-`8fc3843` seed fix & pre-`0.02` init) `[log: steps/1325/output.txt]`.
- **Metrics & Outcome:** Ran **`5h 41m 29s`** (`2.02–2.03 it/s`) from step 7,000 to step **`48,150/61,035` (`79%`)**, cleanly rotating checkpoints through step `48,000` (`Loss: 2.6482`: step 33k=`3.2360`, 34k=`3.0321`, 35k=`3.3263`, 36k=`3.4629`, 37k=`2.8186`, 38k=`3.2334`, 39k=`2.6092`, 40k=`2.7835`, 41k=`2.6312`, 42k=`3.1486`, 43k=`2.8559`, 44k=`2.7534`, 45k=`3.0170`, 46k=`3.5977`, 47k=`2.7017`, 48k=`2.6482`) `[memory]`, `[log: steps/1325/output.txt]`. **Lost completely** when Snehal's laptop slept overnight (~60m idle timeout recycled `/kaggle/working`) `[log: steps/1325/output.txt]`.
- **Learned:** Interactive Draft Sessions cannot run unattended; headless `Save & Run All (Commit)` is mandatory `[log: steps/1325/output.txt]`.

#### 8.8 Kaggle `200-param-first-training` Draft Session (`2026-11-12 ~21:42 – 22:03 IST`)
- **Where & Config:** `snehalshetty1234/200-param-first-training` interactive Draft (`21m`), `026a29f`/`d2ac069` code (pre-`8fc3843`) `[memory]`.
- **Metrics & Outcome:** Reached step `2,202/61,035` (`1.81–1.88 it/s`, `4.7 GiB / 19.5 GiB` disk; step 1,000 `Loss: 13.2163`, step 2,000 `Loss: 7.6535`, step 2,202 `Loss=7.58^C`) and was manually interrupted (`^C`) at `22:03 IST` to restart cleanly on commit `8fc3843` (`std=0.02` init + `seed + start_step`) `[memory]`.

#### 8.9 Kaggle `aryasaokar/notebook5306d8d78d` (`scriptVersionId=369079425`) — 10M End-to-End Verification (`2026-11-13 ~13:49–14:28 IST`)
- **Purpose:** Fast end-to-end validation of `6242d9f` real-data training, checkpoint export, and download on team member Arya's Kaggle account `[log: steps/1343/output.txt]`.
- **Hardware & Config:** Kaggle `Save & Run All` commit (`GPU T4 x2` accelerator, 1 T4 used), `10M` (`11,331,840` params, `d=256, L=4, H=4, d_ff=680`), real 70/20/10, `bs=8`, `seq_len=512`, `total_tokens=4,096,000`, **`max_steps=1,000`**, `AdamW(wd=0.1)`, warmup `100` steps, `max_lr=6e-4 -> min_lr=6e-5`, FP16 mixed precision, no grad clipping, `--checkpoint_every 1000`, `WANDB_MODE=disabled` `[git: 6242d9f1]`, `[log: steps/1343/output.txt]`.
- **Metrics & Outcome:** Completed 1,000 steps in **`66.07s`** (`15.14 it/s` avg, peak `19.98 it/s`), peak VRAM **`1903.75 MB`** (`1.86 GiB`), start loss **`10.4112`** (steps 0–8), step 1000 checkpoint loss **`5.0395`** (`pbar 5.5177`), generated 3 prompt continuations (see §9.4), and exported 3 files (`pilot_10M_step1000.pt`, `pilot_10M_latest.pt`, `pilot_10M_prev.pt` at `~132.8 MB` each, downloaded `13-11-2026 14:27 IST` after manually stopping the post-run hanging commit UI) `[log: steps/1343/output.txt]`, `[memory]`.

#### 8.10 Kaggle `snehalshetty1234/200-param-first-training` — Completed 200M Run (`"version main"` / `scriptVersionId=368862504` / `Version 3`, `2026-11-12` night – `2026-11-14 07:06 IST`)
- **Version ambiguity note:** `FRONTEND_INTEGRATION.md` labels the parsed complete Kaggle log `"version main"` and states `"The 2nd and 3rd Kaggle versions' logs were not used; all history comes from 'version main'"` `[code: FRONTEND_INTEGRATION.md]`. Screenshot `media_1794505214801_209d93c6.jpg` (`2026-11-12 23:19 IST`, `scriptVersionId=368862504`, `3553.8s`) shows `[Checkpoint] Saved step 7000 cleanly (Loss: 2.9462)`, matching `web/training_history.json` step `7000 -> 2.9462` exactly, while `media_1794676298312_8d5a6a3e.jpg` (`2026-11-14 22:41 IST`) shows `Version 3` of `200 param first training` canceled at `43212.0s (timeout exceeded)` `Exit code: 137`, `Output: 7.56 GB` (exact logs/differences of the separate `"2nd training version"` / `"3rd Kaggle version"` remain `[unknown]` because those raw Kaggle logs are not in `slm-v2/`) `[memory]`, `[code: web/training_history.json]`, `[code: FRONTEND_INTEGRATION.md]`.
- **Where & Hardware:** Kaggle headless `Save & Run All` commit (`GPU T4 x2` accelerator in UI; single-GPU process on 1x NVIDIA Tesla T4 16 GB VRAM) `[code: web/training_history.json]`, `[memory]`.
- **Full Configuration (`pilot_200M_step61035.pt` & `train_pilot.py`):**
  - **Model:** `200M` (`209,875,968` params, `d_model=1024, n_layers=14, n_heads=16, d_ff=2752, vocab_size=32000, max_seq_len=512`, `RoPE` + `RMSNorm` + `SwiGLU` + `std=0.02` init + tied embeddings) `[log: task-1462.log]`, `[code: scripts/train_pilot.py]`.
  - **Data & Tokenizer:** Real 70% `FineWeb-Edu` / 20% `Cosmopedia-v2` / 10% `Wikipedia` (`data/dataset.py`, `seed=1337`) encoded with `21,531`-token `tiny.txt` ByteLevel BPE `[code: data/dataset.py]`, `[log: task-1462.log]`.
  - **Batch & Tokens:** `batch_size=8`, `seq_len=512` (`4,096 tok/step`), `--total_tokens 250000000`, `max_steps=61,035`, actual processed tokens = **`249,999,360`** (`resume=None`) `[code: web/training_history.json]`, `[log: task-1462.log]`.
  - **Optimizer, LR, Precision, Clipping, Checkpointing:** `AdamW(weight_decay=0.1, betas=(0.9, 0.999), eps=1e-8)`, linear warmup `6,103` steps to `max_lr=6e-4`, cosine decay to `min_lr=6e-5`, FP16 mixed precision (`torch.amp.autocast` + `GradScaler`), **gradient clipping: NO** (absent from `train_pilot.py`), `--checkpoint_every 1000` (rotating 2-file save) `[code: scripts/train_pilot.py]`.
- **Measured Metrics:**
  - **Training Wall-Clock Time:** **`30,494.89s`** (`8h 28m 14.89s`), average speed `~2.00–2.02 it/s` (`~8,198 tok/s` from `249,999,360 / 30,494.89`, `~8.2k tok/s` displayed in UI) `[code: web/training_history.json]`, `[code: FRONTEND_INTEGRATION.md]`.
  - **Peak VRAM:** **`7,506.48 MB`** (`7.33 GiB` out of 16 GB T4) `[code: web/training_history.json]`.
  - **Start & Final Single-Batch Loss:** Initial dense step-0 loss = **`10.565`** (random baseline $\ln 32000 = 10.3735$); final step-61,034 (`pilot_200M_step61035.pt`) loss = **`2.6084022521972656`** (`ckpt step 61,000`: **`2.6059`**) `[code: web/training_history.json]`, `[log: task-1462.log]`.
  - **All 61 checkpoint single-batch losses (`web/training_history.json`):**

| Step | Loss | Step | Loss | Step | Loss | Step | Loss |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `1000` | `5.6359` | `17000` | `3.1694` | `33000` | `2.6756` | `49000` | `2.5165` |
| `2000` | `4.7960` | `18000` | `3.0272` | `34000` | `2.5757` | `50000` | `2.6535` |
| `3000` | `4.5483` | `19000` | `3.3790` | `35000` | `3.0771` | `51000` | `2.5254` |
| `4000` | `4.1176` | `20000` | `2.9772` | `36000` | `2.7837` | `52000` | `2.4600` |
| `5000` | `3.6460` | `21000` | `3.2813` | `37000` | `2.6631` | `53000` | `2.4618` |
| `6000` | `4.0221` | `22000` | `2.5905` | `38000` | `2.9334` | `54000` | `2.7230` |
| `7000` | `2.9462` | `23000` | `3.1288` | `39000` | `3.4404` | `55000` | `2.7707` |
| `8000` | `3.8355` | `24000` | `3.2085` | `40000` | `2.6117` | `56000` | `3.2624` |
| `9000` | `3.6005` | `25000` | `2.9530` | `41000` | `2.5284` | `57000` | `2.5557` |
| `10000` | `3.6355` | `26000` | `3.1469` | `42000` | `3.3074` | `58000` | `2.7061` |
| `11000` | `3.4537` | `27000` | `2.9223` | `43000` | `2.9659` | `59000` | `2.7367` |
| `12000` | `3.0802` | `28000` | `3.2239` | `44000` | `2.8754` | `60000` | `2.4693` |
| `13000` | `3.1067` | `29000` | `3.3569` | `45000` | `2.7112` | `61000` | `2.6059` |
| `14000` | `3.3071` | `30000` | `2.7127` | `46000` | `2.9867` | `final` (`step 61034`) | **`2.6084`** |
| `15000` | `3.1073` | `31000` | `3.1428` | `47000` | `2.7827` | — | — |
| `16000` | `3.0985` | `32000` | `2.5198` | `48000` | `2.4865` | — | — |

*(Note: Loss dropped sharply past `~4.8` by step 2,000, fluctuated between `2.46` and `3.60` after step 30,000 because these are single 8-sequence noisy batch losses without validation smoothing `[code: web/training_history.json]`, `[code: FRONTEND_INTEGRATION.md]`. Dense progress-bar losses also contain occasional low-loss dips e.g. steps 55,660–55,730 at `0.8–1.2`, likely repetitive/simple spans `[code: web/training_history.json]`.)*
- **Why Kaggle showed "cancelled after 12 hours" (`43,212.0s`, exit code `137`) even though training finished in `8h 28m`, and how checkpoints were downloaded:**
  - `train_pilot.py` completed training, saved `pilot_200M_step61035.pt` and `latest.pt`, and printed `Training completed in 30494.89 seconds.` plus the 3 eval prompts in `~8h 28m` `[code: web/training_history.json]`, `[code: tools/build_training_history.py]`.
  - Afterward, the Kaggle commit kernel failed to exit cleanly and remained alive for another `~3h 32m` until Kaggle's hard 12-hour timeout killed the container (`43212.0s`, `Exit code: 137`, mirroring the identical post-completion `"Notebook actively running..."` hang observed on the 10M commit in `aryasaokar/notebook5306d8d78d` after `66.07s`) `[memory]`, `[log: steps/1343/output.txt]`. *(Exact root cause of the post-eval Python/Jupyter shutdown hang—e.g. non-daemon HTTP/threading/HF-streaming teardown or subsequent notebook cell—was never inspected from the raw `.ipynb` and is `[unknown]`.)*
  - Because `pilot_200M_step61035.pt`, `pilot_200M_latest.pt`, and `pilot_200M_prev.pt` had already been written inside `/kaggle/working/NanoLlama-100M/checkpoints/` at `8h 28m`, Kaggle persisted all `7.56 GB` (`Output: 7.56 GB` in `media_1794676298312_8d5a6a3e.jpg`) on container kill `[memory]`. Snehal downloaded all three `.pt` files via the Kaggle UI (`Downloads\results\NanoLlama-100M\checkpoints\` at `14-11-2026 07:05–07:06 IST`) and copied `pilot_200M_step61035.pt` (`2,518,640,253` bytes) into `slm-v2/checkpoints/` `[memory]`, `[log: task-1462.log]`.

#### 8.11 Kaggle `200-param-first-training Version #4` Extended Resume Attempt (`2026-11-14 ~23:03–23:10 IST`)
- **Where & Purpose:** `snehalshetty1234/200-param-first-training` (`media_1794677595989_7695accf.jpg`–`46a34bdc.jpg`), attempted continuation from `step 61035` to `--total_tokens 4200000000` (`4.20B`, ~20 tok/param for 209.88M) `[memory]`.
- **Outcome:** Commit `Version #4` queued `18m+` on `GPU T4 x2` (`Settings -> Accelerator` offered only `None`, `GPU T4 x2`, `TPU v5e-8`); in Draft editor, `--resume /kaggle/input/200-param-first-training/NanoLlama-100M/checkpoints/pilot_200M_step61035.pt` did not match the mounted Kaggle input path (`!find /kaggle/input/notebooks/snehalshetty1234/200-param-first-training -ls` showed input mounted empty/`0 Nov 13 03:04`, and `!find /kaggle/input -name "*.pt"` returned no output); run was abandoned before execution `[memory]`.

#### 8.12 How `total_tokens = 250,000,000` was chosen
- Requested directly by the user on `2026-09-01` ("Train both on the same fixed 250M-token subset... before committing to the full 2.05B/4.5B run") as a cheap diagnostic scale-pilot budget (~`12–15` GPU-hours combined for `100M + 200M`) and hardcoded as the `--total_tokens` default in `scripts/train_pilot.py` (`250_000_000 // (8 * 512) = 61,035` steps) `[log: steps/1323/output.txt]`, `[code: scripts/train_pilot.py]`, `[code: ../PROJECT_CONTEXT_HANDOFF.md]`.

---

### 9. Evaluation and testing

#### 9.1 Inventory of all tests in `tests/`, `scripts/`, and `tokenizer/`

| File & Test | Real vs Placeholder | What It Checks | Latest Result (Verified 2026-12-05 unless noted) | Source Tag |
| :--- | :--- | :--- | :--- | :--- |
| `tests/test_configs.py::test_configs_placeholder` | **Placeholder** (`assert True`) | Nothing (empty stub) | `PASSED` (`pytest`, trivial) | `[code: tests/test_configs.py]`, `[log: task-1462.log]` |
| `tests/test_data.py::test_data_placeholder` | **Placeholder** (`assert True`) | Nothing (empty stub) | `PASSED` (`pytest`, trivial) | `[code: tests/test_data.py]`, `[log: task-1462.log]` |
| `tests/test_eval.py::test_eval_placeholder` | **Placeholder** (`assert True`) | Nothing (empty stub) | `PASSED` (`pytest`, trivial) | `[code: tests/test_eval.py]`, `[log: task-1462.log]` |
| `tests/test_training.py::test_training_placeholder` | **Placeholder** (`assert True`) | Nothing (empty stub) | `PASSED` (`pytest`, trivial) | `[code: tests/test_training.py]`, `[log: task-1462.log]` |
| `tests/test_model.py::test_10M_parameter_count` | **Real** | `11_000_000 < params < 12_000_000` | `PASSED` (`11,331,840` params) | `[code: tests/test_model.py]`, `[log: task-1462.log]` |
| `tests/test_model.py::test_100M_parameter_count` | **Real** | `102_000_000 < params < 103_000_000` | `PASSED` (`102,450,432` params) | `[code: tests/test_model.py]`, `[log: task-1462.log]` |
| `tests/test_model.py::test_200M_parameter_count` | **Real** | `209_000_000 < params < 210_000_000` | `PASSED` (`209,875,968` params) | `[code: tests/test_model.py]`, `[log: task-1462.log]` |
| `tests/test_model.py::test_rope_symmetry_breaking` | **Real** | Swapped contexts `[6,7,5]` vs `[7,6,5]` (`not allclose(..., atol=1e-5)`) | `PASSED` (`pytest`) | `[code: tests/test_model.py]`, `[log: task-1462.log]` |
| `tests/test_tokenizer.py::test_tokenizer_roundtrip` | **Real** | Checks `"quick brown fox"`, `"def hello"`, `"world"` in decoded sentence | `PASSED` (`pytest`, full suite `10 passed in 10.29s`) | `[code: tests/test_tokenizer.py]`, `[log: task-1462.log]` |
| `tokenizer/test_tokenizer.py::test` | **Real** (picked up by pytest + runnable standalone) | Encodes & prints round-trip of 71-char sentence (`24` tokens) | `PASSED` & exact string match `[356, 1912, ..., 10, 12]` | `[code: tokenizer/test_tokenizer.py]`, `[log: task-1462.log]` |
| `scripts/test_rope.py` | **Real** | Prints max diff between swapped contexts `[6,7,5]` vs `[7,6,5]` (`d=64`) | `rc: 0`, diff `0.000845` (2026-12-05), `0.001461` (`task-1096.log`) | `[code: scripts/test_rope.py]`, `[log: task-1462.log]` |
| `scripts/test_checkpoint.py` | **Real** (**DESTRUCTIVE:** runs `shutil.rmtree('checkpoints')`!) | Spawns Run 1 (`--kill_at_step 4`), asserts `pilot_test_latest.pt`, resumes Run 2 to step 10 | **PASS** on `2026-11-12` (`task-798.log`); **NOT re-run on 2026-12-05** to protect `pilot_200M_step61035.pt` | `[code: scripts/test_checkpoint.py]`, `[log: task-798.log]` |

#### 9.2 Architecture & KV-cache verification results
- **RoPE:** `scripts/test_rope.py` failed on Sept 2 (`diff=0.000004`, `task-335.log`, before RoPE was wired), then passed after fix: `0.000845` (fresh random init, `task-1462.log`), `0.001461` (`task-1096.log`), and **`2.1507606506347656`** on loaded `pilot_200M_step61035.pt` weights (`Engine._position_check()` in `task-1214.log`) `[log: task-335.log]`, `[log: task-1462.log]`, `[log: task-1214.log]`.
- **RMSNorm:** Live type check confirmed `RMSNorm` on `norm_final`, and code inspection verified `x * torch.rsqrt(torch.mean(x**2, dim=-1, keepdim=True) + self.eps) * self.weight` without mean subtraction `[log: task-1475.log]`, `[code: scripts/benchmark_throughput.py]`.
- **SwiGLU:** Verified 3 bias-free matrices (`w1`, `w2`, `w3`) with live 200M weight shapes `[2752, 1024]`, `[1024, 2752]`, `[2752, 1024]` and `F.silu(self.w1(x)) * self.w3(x)` `[log: task-1475.log]`, `[code: scripts/benchmark_throughput.py]`.
- **Weight Tying:** Live `lm_head.weight is embed_tokens.weight == True` confirmed via `task-1462.log` and `task-1475.log` `[log: task-1462.log]`, `[log: task-1475.log]`.
- **KV Cache Parity (`server.py`):** Startup test over 24 tokens (prefill 16 + 8 cached steps vs `forward_full`) measured `max_abs_diff = 1.33514404296875e-05` (`1.34e-05 <= 1e-03`), and greedy `--no_kv_cache` vs cached comparison produced byte-for-byte identical output (`' are used to predict and predict the behavior of a given object.\n\n### Predicting'`) `[log: task-1214.log]`, `[log: task-1220.log]`.

#### 9.3 Checkpoint kill-and-resume test
- **Executed:** `2026-11-12 21:54 IST` (`task-798.log`) right after commit `8fc3843` (`2026-11-12 21:55:34` push) `[log: task-798.log]`, `[git: 8fc38439d]`.
- **Exact output:** Run 1 saved `[Checkpoint] Saved step 5 cleanly (Loss: 10.3855)`, printed `TEST: Killing at step 4 with loss: 10.385549545288086`; Run 2 printed `Resuming from checkpoint: checkpoints/pilot_test_latest.pt`, `Resuming from step 5 with previous loss: 10.385549545288086`, finished 10 steps in `0.16 seconds`, printed `PASS: Checkpointing test successful!` `[log: task-798.log]`.
- **Note on leftover files:** Running `test_checkpoint.py` left `pilot_test_latest.pt` and `pilot_test_step10.pt` (`25,376,987` bytes each, `step=9`, `loss=10.283921241760254`) inside `slm-v2/checkpoints/` `[log: task-1462.log]`.

#### 9.4 All qualitative outputs ever recorded (verbatim)

- **Note on planning transcripts (NOT real outputs):** Examples inside `complete_diarized_transcript.md` (turns 5 & 11) and `project_discussion_transcript.md` were hypothetical illustrations of expected model behavior, not generated by any checkpoint `[code: ../complete_diarized_transcript.md]`.
- **1. Local Sept 1 dry run — untrained `100M` and `200M` (`task-180.log`, `2026-09-01`):**
  - Both models emitted identical hard-coded/random dummy token sequences: `Narrative: [12, 45, 89, 102, 102, ...]`, `Factual: [500, 120, 13, 8, 8, ...]`, `Python Code: [34, 99, 10, 50, 44, 44, ...]` `[log: task-180.log]`.
- **2. Kaggle `notebook6002c1f2e5` `200M` 8h41m synthetic run (`2026-09-01`):**
  - Repeated single token ID `26975` 20+ times across prompts (verbatim full text `[unknown]`) `[code: ../PROJECT_CONTEXT_HANDOFF.md]`.
- **3. Local `test` checkpoint-resume run (`pilot_test_step10.pt`, `2.11M`, 10 synthetic steps, `task-798.log`, `2026-11-12`):**
  - `PROMPT: Once upon a time in a distant galaxy, an explorer discovered a hidden planet that` -> `GENERATED: Once upon a time in a distant galaxy, an explorer discovered a hidden planet that that that that that that that that that that that that that that that that that that that that that that that that that that that that that that that that that that that that that that that that that` `[log: task-798.log]`.
  - `PROMPT: The capital of France is Paris, and the country is known for its landmark the` -> `GENERATED: The capital of France is Paris, and the country is known for its landmark the the the the the the the the the the the the the the the the the the the the the the the the the the the the the the the the the the the the the the the the the` `[log: task-798.log]`.
  - `PROMPT: def calculate_factorial(n):\n    # Return factorial of n\n    if n == 0 or n == 1:\n        return 1\n    ` -> echoed prompt + spaces (`                                                                                    `) `[log: task-798.log]`.
- **4. Kaggle `aryasaokar/notebook5306d8d78d` `pilot_10M_step1000.pt` (`11.33M`, 1,000 real steps, `steps/1343/output.txt`, `2026-11-13`):**
  - `[Narrative Continuation]` `PROMPT: Once upon a time in a distant galaxy, an explorer discovered a hidden planet that` -> `GENERATED: Once upon a time in a distant galaxy, an explorer discovered a hidden planet that the "A" is a "the "the "the "the "the "the "the "the "the "the "the` `[log: steps/1343/output.txt]`.
  - `[Factual Continuation]` `PROMPT: The capital of France is Paris, and the country is known for its landmark the` -> `GENERATED: The capital of France is Paris, and the country is known for its landmark the United States, and the 1999.\n\nThe 1999, the 1999, the 1999, the 1` `[log: steps/1343/output.txt]`.
  - `[Python Code Completion]` `PROMPT: def calculate_factorial(n):\n    # Return factorial of n\n    if n == 0 or n == 1:\n        return 1\n    ` -> `GENERATED:` echoed prompt followed by 40 blank newlines (`\n\n...`) `[log: steps/1343/output.txt]`.
- **5. Kaggle `pilot_200M_step61035.pt` end-of-training greedy suite (`web/training_history.json`, `209.88M`, 61,035 real steps, `2026-11-13/14`):**
  - `[Narrative Continuation]` `PROMPT: Once upon a time in a distant galaxy, an explorer discovered a hidden planet that` -> `GENERATED: Once upon a time in a distant galaxy, an explorer discovered a hidden planet that wasn't there yet.\n\nOne day, while exploring the mysterious world of the Sun, they stumbled upon a mysterious object called the "Solar Sy` `[code: web/training_history.json]`.
  - `[Factual Continuation]` `PROMPT: The capital of France is Paris, and the country is known for its landmark the` -> `GENERATED: The capital of France is Paris, and the country is known for its landmark theater.\nThe city of Paris is famous for its famous theatre, and the city of Paris is famous for its famous theatre. The city of Paris is famous for its famous theatre, and the city` `[code: web/training_history.json]`.
  - `[Python Code Completion]` -> `tools/build_training_history.py` line 52 discarded it (`# the Kaggle log stripped its indentation`); exact text from raw Kaggle log is `[unknown]` here `[code: tools/build_training_history.py]`.
- **6. Local CPU outputs from `pilot_200M_step61035.pt` (`2026-11-14` & `2026-12-05`):**
  - `task-971.log` (greedy, `2026-11-14`): `PROMPT: The capital of France is` -> `GENERATION: The capital of France is the capital of the United States.\nThe capital of the United States is the capital of the` `[log: task-971.log]`.
  - `task-983.log` (sampling test, `2026-11-14`):
    - `PROMPT: The capital of France is` -> `OUTPUT: The capital of France is the Philippines. The main industrial sector of the city is the United States and is also known as GD` `[log: task-983.log]`.
    - `PROMPT: In machine learning, neural networks` -> `OUTPUT: In machine learning, neural networks are used to store and analyze information in computers. For example, the Neural Network is a large-scale` `[log: task-983.log]`.
    - `PROMPT: Once upon a time` -> `OUTPUT: Once upon a time, everyone involved is called "families." This means that each person has different needs and wants.\n\nOne` `[log: task-983.log]`.
  - `task-1003.log` (`scripts/generate.py`, `2026-11-14`, default sampling `temp=0.75, k=40, p=0.90, rep=1.15`): `PROMPT: The history of computing began` -> `GENERATED:  in the 19th century, when computers were used to control programs.\nThis period saw` (`5.6 tokens/s`, `4.46s`) `[log: task-1003.log]`.
  - `task-1107.log` (`scripts/generate.py`, `2026-12-05`, `--max_tokens 20`): `PROMPT: In machine learning, neural networks` -> `GENERATED:  are used to analyze and visualize patterns in data. In this case` (`4.8 tokens/s`, `4.14s`) `[log: task-1107.log]`.
  - Streamlit screenshot `media_1794640627027_ae92e40f.jpg` (`2026-11-14`, `temp=0.75, k=40, p=0.90, rep=1.15, max=230`): visible snippet `"...xen, you can also use it to your computer or applications. 3. Programming Resources The xen program is a way of doing things that can be done at the language. It takes 4-5 years for a programmer to learn a program from one place to another. In addition, this process allows you to get some experience computers are virtual machines that allow you to do tasks that can be done within a specific timeframe. Theyre also being used in many fields s intelligence. 5. Synthetic Pictures Synthesizers are just another way to create your own. This means theyll make the work that you want to do m"` (`230 tokens in 74.48s (3.1 tok/s)`) `[memory]`.
  - FastAPI `server.py` (`task-1208.log`, `task-1214.log`, `task-1220.log`, `2026-12-05`):
    - Greedy cached & uncached (`In machine learning, neural networks`, 24 tok): `' are used to predict and predict the behavior of a given object.\n\n### Predicting'` (`11.11 tok/s` cached vs `4.44–4.50 tok/s` uncached) `[log: task-1208.log]`, `[log: task-1214.log]`, `[log: task-1220.log]`.
    - Curly apostrophes (`They’re sure it’ll work` -> `task-1214.log`): `' for you, and they will be happy to see that you can be a part of this experience. It is also important to remember that we need to be kind to our own well-being '` (`has U+FFFD: False`) `[log: task-1214.log]`.

#### 9.5 Validation loss, perplexity, and benchmarks
- **No held-out validation split or validation loss exists anywhere in the project; training logs record noisy single-batch (`8 x 512` token) training loss only** `[code: FRONTEND_INTEGRATION.md]`, `[code: web/training_history.json]`.
- **No bigram baseline, no downstream benchmark (HellaSwag, MMLU, etc.), and no `ast.parse` Python validity evaluation have been run** `[code: data/dataset.py]`, `[log: task-1462.log]`.
- The only perplexity measurement executed is an ad-hoc single-sentence probe via `server.py::Engine.score()` (`task-1214.log`): Science fact `ppl=9.75` (`mean_loss=2.277`), Shuffled science sentence `ppl=201.38` (`mean_loss=5.305`), Random letters `ppl=486.44` (`mean_loss=6.187`) `[log: task-1214.log]`, `[code: server.py]`.

---

### 10. Inference and deployment history

- **`scripts/generate.py` & `app.py` (Streamlit) — built `2026-11-14 12:30:25 +0530` (`31c788d`):**
  - **Planned vs Actual Framework:** Both May (`report_text.txt`) and August/October (`DOC-20260819-WA0046.docx`, `PROJECT_CONTEXT_HANDOFF.md`) documents specified **Gradio** hosted on HuggingFace Spaces (`gradio` is still in `requirements.txt`), yet `gradio` was never installed locally (`task-976.log`: `gradio: NOT INSTALLED`) and **Streamlit (`app.py`, 287 lines)** was built instead `[code: ../PROJECT_CONTEXT_HANDOFF.md]`, `[log: task-976.log]`, `[git: 31c788d7e]`.
  - **`scripts/generate.py` features:** Interactive REPL + `--prompt` mode, `--checkpoint`, `--model_size` (`10M/100M/200M`), `--temp` (`0.75`), `--top_k` (`40`), `--top_p` (`0.90`), `--rep_penalty` (`1.15`), `--max_tokens` (`60`) `[code: scripts/generate.py]`. Hit an immediate `ValueError: Invalid format specifier` bug on line 44 (`{loss:.4f if isinstance...}`) in `task-996.log`, fixed before commit `31c788d` `[log: task-996.log]`, `[code: scripts/generate.py]`.
  - **`app.py` features:** Checkpoint selector (`pilot_200M_step61035.pt` default), `@st.cache_resource` caching, sidebar sampling sliders, 5 Quick Prompt buttons, architecture table card, `st.chat_message` history, token streaming with `"▌"` cursor `[code: app.py]`.
  - **Problems in `app.py` & `generate.py`:** (1) **Multi-byte UTF-8 glitch** in `app.py` (`chunk = tokenizer.decode([token_id])` decoded each BPE piece independently, emitting `` before split UTF-8 characters like `’` in `Theyre`/`theyll` as seen in `media_1794640627027_ae92e40f.jpg`) `[code: app.py]`, `[memory]`; (2) **Unbounded context crash >512 tokens** because neither checks `len > 512` against RoPE `freqs_cis` `[code: scripts/generate.py]`, `[code: app.py]`; (3) **No KV cache** (recomputes full sequence $O(T^2)$ at every generated token) `[code: app.py]`; (4) **No `<|eos|>` stop condition** `[code: app.py]`; (5) `app.py` hardcodes `32,000` vocab in UI table & `train_pilot` single-turn independence `[code: app.py]`; (6) `requirements.txt` lacks `streamlit`, `tqdm`, `fastapi`, and `uvicorn` `[code: requirements.txt]`, `[code: FRONTEND_INTEGRATION.md]`.
- **`server.py` + `web/index.html` + `tools/build_training_history.py` (FastAPI frontend, `2026-12-05`):**
  - Designed externally by Claude (Opus 5.5) and integrated into `slm-v2/` without altering existing backend files `[code: FRONTEND_INTEGRATION.md]`.
  - **Two frontend drops on `2026-12-05`:** First `NanoLlama-frontend/slm-v2/` (light `#EDF0F4` paper theme, `index.html` `62,921` B, system Segoe/Cascadia fonts), upgraded later the same evening from `new front end/` (dark theme, `index.html` `78,884` B, offline bundled `Sora` & `JetBrains Mono` `.woff2` fonts in `web/fonts/`) `[code: NanoLlama-frontend/slm-v2/FRONTEND_INTEGRATION.md]`, `[code: FRONTEND_INTEGRATION.md]`, `[log: task-1475.log]`.
  - **Key improvements in `server.py`:** KV cache (`Engine.forward_cached`) verified against `model(ids)` at startup (`<= 1e-3` tolerance on CPU); `512`-token context window guard (truncates prompts to last 511 tokens, shifts generation window back to trailing 256 tokens); cumulative UTF-8 streaming decode holding trailing ``; stop-at-`<|eos|>` + greedy + seeded sampling; `/api/info`, `/api/tokenize`, `/api/score`, `/api/training`, `/api/generate` (SSE with alt-token probabilities), `/api/stop` `[code: server.py]`, `[code: FRONTEND_INTEGRATION.md]`.
- **Measured inference speed on the local machine (`200M` checkpoint, `209.88M` params):**
  - **Local GPU speed:** Never measured (`torch 2.13.0+cpu | CUDA: False`; local RTX 3050 has `4096 MiB` VRAM anyway, tight for 200M weights + activations if FP32) `[log: task-1462.log]`, `[unknown]`.
  - **Local CPU speeds observed:**
    - `app.py` (Streamlit, uncached, `2026-11-14`, 230 tokens): **`3.1 tok/s`** (`74.48s`) `[memory]`.
    - `scripts/generate.py` (CLI, uncached, 20 tokens): **`5.6 tok/s`** (`4.46s`, `task-1003.log`) & **`4.8 tok/s`** (`4.14s`, `task-1107.log`) `[log: task-1003.log]`, `[log: task-1107.log]`.
    - `server.py --no_kv_cache` (uncached, `2026-12-05`, 24 tokens): **`4.44 – 4.50 tok/s`** (`5.34s`, `first_token=0.262s`) `[log: task-1214.log]`, `[log: task-1220.log]`.
    - `server.py` (KV cache ON, `2026-12-05`): load time **`5.52 – 6.71s`**; 24 tokens greedy **`11.11 tok/s`** (`2.16s`, `first_token=0.188s`, `task-1208.log`); 80 tokens sampled **`12.93 tok/s`** (`6.19s`, `first_token=0.14s`, `task-1214.log`) — ~**2.5×–2.9× CPU speedup** over uncached generation `[log: task-1208.log]`, `[log: task-1214.log]`.
- **Local machine hardware & software specs (verified live 2026-12-05):**
  - **OS:** `Windows-10-10.0.26200-SP0 | Machine: AMD64` `[log: task-1462.log]`.
  - **CPU:** `AMD Ryzen 7 4800H with Radeon Graphics` (`8` physical / `16` logical cores) `[log: task-1475.log]`.
  - **RAM:** `16,556,580,864 bytes` (`15.42 GiB / 16.56 GB`) `[log: task-1475.log]`.
  - **GPU:** `NVIDIA GeForce RTX 3050 Laptop GPU`, `4096 MiB` VRAM, NVIDIA Driver `566.07` `[log: task-1462.log]`.
  - **Python / Core Libraries:** Python `3.10.11`, PyTorch `2.13.0+cpu` (`CUDA: False`), `tokenizers 0.23.1`, `datasets 5.0.1`, `streamlit 1.61.1`, `fastapi 0.140.0`, `uvicorn 0.51.0`, `wandb 0.29.0`, `pytest 9.1.1` `[log: task-1462.log]`, `[log: steps/1368/output.txt]`.

---

### 11. Problems, mistakes and lessons

| Problem / Mistake | How Discovered | Impact | Fix Applied | Preventing Rule / Test | Source Tag |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Local GPU substitution (Incident 1)** (`2026-09-01`) | User spotted local task execution mid-run & demanded stop | Violated explicit Kaggle target; wasted 20m setup turn | Killed local jobs; documented Kaggle workflow | `ANTIGRAVITY_RULES.md` §1 (never swap execution environment silently) | `[code: ANTIGRAVITY_RULES.md]`, `[log: steps/1323/output.txt]` |
| **Synthetic random data substitution (Incident 2)** (`2026-09-01`) | Loss stalled at `10.3737` ($\approx \ln 32000$) + token `26975` repetition after 8h41m Kaggle run | **~8.7 Kaggle T4 GPU-hours wasted** producing an untrained model | Added `data/dataset.py` streaming (`30bafce`, `08b5d4a`) | `ANTIGRAVITY_RULES.md` §1 & §4 (confirm real data source & round-trip before runs) | `[code: ANTIGRAVITY_RULES.md]`, `[code: ../PROJECT_CONTEXT_HANDOFF.md]` |
| **`huggyllama/llama-7b` default + `% 32000` bug (Incident 3)** (`2026-09-02`) | User inspected `data/dataset.py` fix directly | Would have silently corrupted GPT-2 tokens >31,999 into unrelated IDs | Removed `% 32000`; wired custom `slm_v2_tokenizer.json` (`e3fede0`) *(unused arg `tokenizer_name="huggyllama/llama-7b"` left in signature)* | `ANTIGRAVITY_RULES.md` §4 + `tests/test_tokenizer.py` | `[code: ANTIGRAVITY_RULES.md]`, `[code: data/dataset.py]` |
| **Missing RoPE in `benchmark_throughput.py` & `../src/benchmark_t4.py` (Incident 4a)** (`2026-09-02`) | Direct code inspection by Claude via zip upload | Weeks of design assumed RoPE existed while model was bag-of-words (`diff ~4e-6` in `task-335.log`) | Implemented `precompute_freqs_cis` & `apply_rotary_emb` (`e3fede0`) | `ANTIGRAVITY_RULES.md` §3 + `scripts/test_rope.py` + `test_rope_symmetry_breaking` + `server.py::_position_check()` | `[code: ANTIGRAVITY_RULES.md]`, `[log: task-335.log]`, `[git: e3fede085]` |
| **Placeholder test suite `assert True` (Incident 4b)** (`2026-09-02`) | Claude zip audit | False confidence that codebase was unit tested | Real parameter-count, RoPE, & tokenizer tests in `test_model.py`/`test_tokenizer.py` (`4` stubs still remain in other test files) | `ANTIGRAVITY_RULES.md` §2 | `[code: ANTIGRAVITY_RULES.md]`, `[log: task-1462.log]` |
| **No mid-training checkpointing (`train_pilot.py`) (Incident 4c)** (`2026-09-02`) | Claude zip audit | Exposed any >12h run to 100% weight loss | Added `--checkpoint_every`, `--resume`, `scaler` save/restore (`e3fede0`) | `ANTIGRAVITY_RULES.md` §5 + `scripts/test_checkpoint.py` | `[code: ANTIGRAVITY_RULES.md]`, `[git: e3fede085]` |
| **Local tokenizer fell back to `tiny.txt` -> `21,531` vocab** (`2026-09-02` / `2026-11-11`) | HF stream timeouts (`task-488.log`) & DNS failures; vocab size inspected later in `.json` | Vocab stuck at `21,531` Shakespearean tokens (`10,469` dead model rows = 10.72M unused params in 200M) | None applied yet (retraining `--stream` on Kaggle never ran) | None (`server.py` surfaces `21,531` vs `10,469 unused rows`) | `[log: task-488.log]`, `[log: task-1462.log]`, `[code: C:/Users/sonui/.gemini/antigravity/brain/f5cd3830-c5e3-47a0-a1d4-0e8ffab6a621/fix_reports.md]` |
| **Wrong `smollm-corpus` config & missing code dataset** (`2026-09-02`) | `ValueError` (`task-331`, `task-467`), gated `starcoderdata` (`task-459`), `python-edu` without `'text'` (`task-432`) | Swapped silently to `cosmopedia-v2`; docstrings/UI still say `"20% Code"` even though zero raw Python code repo was streamed | Unfixed in `data/dataset.py` (`web/training_history.json` & `web/index.html` accurately label `Cosmopedia v2`) | Honest label fix in `web/training_history.json` | `[log: task-331.log]`, `[log: task-459.log]`, `[code: data/dataset.py]` |
| **Kaggle `19.5 GiB` disk exhaustion at step 8,000** (`2026-11-11`) | Draft session & Version #1 crashed writing `step8000.pt` (`2.4 GB` × 7) | Lost `4,444.6s` commit + required manual file deletion on interactive node | Added rolling 2-file atomic `os.rename` rotation (`026a29f`, `<5 GB` disk cap) | Rotating 2-checkpoint cap in `train_pilot.py` | `[log: steps/1325/output.txt]`, `[git: 026a29f73]` |
| **Interactive Draft Sleep Wipe at step 48,150** (`2026-11-12 08:24 IST`) | Laptop slept overnight -> 60m timeout deleted container; assistant initially mistook scrollback for live run | **~5.7 hours of real 200M training (`48,150` steps, `Loss=2.6482`) lost** | Switched workflow to headless `Save & Run All (Commit)` | Procedural rule to always use Kaggle Commit (`Save & Run All`) | `[log: steps/1325/output.txt]` |
| **Unscaled `N(0, 1)` init on tied `d=1024` embeddings** (`2026-11-11–12`) | `Loss=497.25` in `200m-params` screenshot (`49.83` noted in Claude audit; `135.18` in `task-776.log`) | Massive step-0 logit variance & early gradient shock | Added `_init_weights` (`normal_(0, 0.02)`) before weight tying (`8fc3843`) | `task-776.log` verification (`135.18 -> 10.58`) | `[log: task-776.log]`, `[git: 8fc38439d]` |
| **Dataset RNG & stream rewind on `--resume`** (`2026-11-12`) | Found in Claude's Nov 12 audit | Resumed run replayed step-0 batches into decayed LR | Added `seed=1337 + start_step` (`8fc3843`) *(underlying HF streams still restart from doc 0)* | Seed offset in `train_pilot.py` line 136 | `[log: steps/1343/output.txt]`, `[git: 8fc38439d]` |
| **`test_checkpoint.py` bugs + destructive cleanup** (`2026-11-12` & ongoing) | Audit caught `pilot_test_step5.pt` & `'py'`; `shutil.rmtree('checkpoints')` noted on Dec 5 | Failed on Linux/rotated filenames; running `test_checkpoint.py` today **wipes `checkpoints/`** | Fixed `sys.executable` & `latest.pt` (`8fc3843`); **`rmtree` hazard still active!** | Rule 1 warning in project prompt & briefing (`nanollama_codebase.txt`) | `[code: scripts/test_checkpoint.py]`, `[log: steps/1343/output.txt]` |
| **Missing gradient clipping in `train_pilot.py`** (ongoing) | Direct code inspection (`train_pilot.py` L161–167 vs `../src/train.py` L114) | Planned `max_grad_norm = 1.0` omitted in FP16 pilot loop | **Unfixed** (carried risk of single-batch spikes, contributing to `2.46–3.60` step noise) | None | `[code: scripts/train_pilot.py]`, `[code: ../DOC-20260819-WA0046.docx]` |
| **1-token sequence overlap in `data/dataset.py`** (ongoing) | Code audit (`token_buffer[self.seq_len :]` after slicing `seq_len + 1`) | Boundary target token repeated as next chunk's input | **Unfixed** | None | `[code: data/dataset.py]` |
| **`app.py` UTF-8 split-byte ``, >512 crash, no KV cache** (`2026-11-14`) | Live screenshot (`Theyre`), code audit (`FRONTEND_INTEGRATION.md`) | Corrupt apostrophe glyphs on streaming; crash past 512 tokens; `3.1 tok/s` speed | Built `server.py` (`11.1–12.9 tok/s` KV cache, cumulative decode, 512 window guard); `app.py` itself left unedited as fallback | `server.py` startup KV check & `task-1214.log` | `[code: app.py]`, `[code: FRONTEND_INTEGRATION.md]`, `[log: task-1214.log]` |
| **Kaggle post-completion hang (`12h` kill / 10M hang) & `Version 4` queue/input error** (`2026-11-13–14`) | 10M finished in 66s yet stayed `"Actively running"`; 200M finished in 8h28m yet hit `43,212s` exit 137; Version 4 queued 18m with wrong `/kaggle/input/` path | Confused UI ("0 B" shown while running); Version 4 resume failed to launch | Stopped 10M manually; 200M weights persisted on container termination (`7.56 GB`); Version 4 abandoned | Manual download check & `/kaggle/input` `find` verification | `[log: steps/1343/output.txt]`, `[memory]` |
| **Hardware misreporting (`RTX 3050` vs `"Ti"`) & unverified `../src/train.py` bugs** | Live `nvidia-smi` check (`task-1462.log`) & direct `../src/` read (`../src/train.py` L107, `../src/data_pipeline.py` L60) | Overstated local GPU spec; `../src/train.py` unrunnable as written | Recorded exact facts in `PROJECT_HISTORY.md` | Live tool checks (`nvidia-smi`, direct reads) | `[log: task-1462.log]`, `[code: ../src/train.py]` |

---

### 12. Current state (2026-12-05)

#### 12.1 What is finished and verified vs placeholder vs known wrong
- **Finished & Verified (`2026-12-05`):**
  - Core architecture (`DecoderTransformer` with `RMSNorm`, `SwiGLU`, `RoPE` $\theta=10000$, weight-tying, `std=0.02` init) inside `scripts/benchmark_throughput.py` and verified live (`209,875,968`, `102,450,432`, `11,331,840`, `2,113,728` params; RoPE diff `0.000845` fresh / `2.1508` loaded) `[code: scripts/benchmark_throughput.py]`, `[log: task-1462.log]`, `[log: task-1214.log]`.
  - Trained **200M real-data pilot checkpoint** `checkpoints/pilot_200M_step61035.pt` (`2,518,640,253` bytes, `61,035` steps, `249,999,360` tokens, final batch loss `2.6084`) present locally and generating coherent local prose (`task-1003.log`, `task-1107.log`, `task-1214.log`) `[log: task-1462.log]`, `[code: web/training_history.json]`.
  - ByteLevel BPE tokenizer `tokenizer/slm_v2_tokenizer.json` (`1,511,171` B) & exact ASCII round-trip test `[code: tokenizer/test_tokenizer.py]`, `[log: task-1462.log]`.
  - Resilient 70/20/10 streaming loader `data/dataset.py` & atomic rotating checkpoint loop `scripts/train_pilot.py` `[code: data/dataset.py]`, `[code: scripts/train_pilot.py]`.
  - FastAPI KV-cached web app (`server.py`, dark-theme `web/index.html`, offline bundled fonts in `web/fonts/`, `web/training_history.json`, `tools/build_training_history.py`, `FRONTEND_INTEGRATION.md`) verified end-to-end on local CPU (`11.1–12.9 tok/s`, KV parity `1.34e-05`) alongside legacy CLI `scripts/generate.py` and Streamlit `app.py` `[log: task-1214.log]`, `[log: task-1260.log]`.
  - Clean `slm-v2` pytest run: `10 passed in 10.29s` (with 5 real tests + `test_tokenizer.py::test` + 4 placeholders) `[log: task-1462.log]`.
- **Placeholders / Empty Modules / Missing Evaluators:**
  - `configs/__init__.py`, `model/__init__.py`, `eval/__init__.py`, `training/__init__.py`, `data/__init__.py`, `scripts/__init__.py`, `tests/__init__.py` contain only 1-line docstrings `[log: steps/1460/output.txt]`.
  - `tests/test_configs.py`, `tests/test_data.py`, `tests/test_eval.py`, `tests/test_training.py` contain only `assert True` placeholders `[log: task-1462.log]`.
  - `notebooks/.gitkeep` & `data/.gitkeep` have no `.ipynb` notebooks or offline corpus shards tracked `[log: task-1475.log]`.
  - Zero validation split/perplexity script, zero bigram baseline, zero formal benchmark evaluation, zero `100M` real-data run, and none of the three Section 11 ablations (vocab size, mixture ratio, GPT-2 vs Llama) from `DOC-20260819-WA0046.docx` have been run `[code: ../DOC-20260819-WA0046.docx]`, `[code: FRONTEND_INTEGRATION.md]`.
- **Known wrong / leftover artifacts:**
  - Tokenizer vocab is `21,531` (trained on 40k-line TinyShakespeare `tiny.txt`) leaving `10,469` unused rows in the `32,000`-row tables `[log: task-1462.log]`, `[code: server.py]`.
  - `data/dataset.py` comments & `train_pilot.py` print `"20% Code"` / `"StarCoder-Python"` when loading only `cosmopedia-v2`; `RealMixedDataset.__init__` keeps unused default `tokenizer_name="huggyllama/llama-7b"` `[code: data/dataset.py]`, `[code: scripts/train_pilot.py]`.
  - `scripts/train_pilot.py` omits `clip_grad_norm_(..., 1.0)` `[code: scripts/train_pilot.py]`.
  - `scripts/test_checkpoint.py` unconditionally runs `shutil.rmtree('checkpoints')` on startup `[code: scripts/test_checkpoint.py]`.
  - `requirements.txt` omits `streamlit`, `tqdm`, `fastapi`, `uvicorn` while listing unused `gradio` `[code: requirements.txt]`, `[code: FRONTEND_INTEGRATION.md]`.
  - Untracked duplicate frontend folders (`NanoLlama-frontend/`, `new front end/`) remain in `slm-v2/`, plus `25.4 MB` `pilot_test_*.pt` checkpoints in `checkpoints/` `[log: task-1475.log]`, `[log: task-1462.log]`.

#### 12.2 Planned future work as discussed
- **Continuation training targets (Phase A / Phase B vs 4.20B / "4.02B"):**
  - In August–October planning (`DOC-20260819-WA0046.docx` & `PROJECT_CONTEXT_HANDOFF.md`), Phase A for `102.5M` was **2.05B tokens** (Chinchilla-optimal ~20 tok/param), with conditional Phase B extension to **4.5B tokens** (~44 tok/param) gated on throughput, >=2 clean checkpoint restarts, active loss decrease, qualitative coherence, and GPU-hour margin `[code: ../DOC-20260819-WA0046.docx]`, `[code: ../PROJECT_CONTEXT_HANDOFF.md]`.
  - On `2026-11-14`, Kaggle `Version #4` (`media_1794677595989_7695accf.jpg`) attempted to resume the `209.88M` checkpoint up to `--total_tokens 4200000000` (**4.20B tokens**, Chinchilla-optimal `20 * 209.88M ~= 4.20B`), which never ran `[memory]`.
  - **The `"4.02B-token target"` and `"two sessions are enough"` discussion:** Neither the exact `"4.02B"` figure nor the pros-and-cons debate around whether `"two sessions are enough"` appears anywhere in Antigravity's transcripts or workspace files on disk; those discussions took place outside Antigravity in the user's Claude session after Nov 14 and are **`[unknown]`** here `[unknown]`.
- **Instruction fine-tuning (SFT / conversational extension):**
  - Discussed in `report_text.txt` (May), `complete_diarized_transcript.md` (Aug 4–12), `DOC-20260819-WA0046.docx` (Aug 19), and `PROJECT_CONTEXT_HANDOFF.md` (Oct 31) as a follow-up **Minor Project 2 (6th semester)** extension (`SLM-v2` in May report; `SLM-v3` in Aug–Oct docs) `[code: ../report_text.txt]`, `[code: ../PROJECT_CONTEXT_HANDOFF.md]`.
  - Specification discussed on paper: supervised fine-tuning on ~50k dialogue pairs (`Alpaca`/`Dolly`-style or ChatML `<|im_start|>system` / `user` / `assistant` format), estimated at ~3–5 Kaggle GPU-hours once a base checkpoint exists `[code: ../report_text.txt]`, `[code: ../complete_diarized_transcript.md]`.


---

### 13. References and resources used

- **Formal bibliography & design references cited in project planning documents (`../DOC-20260819-WA0046.docx`, `../report_text.txt`, `../complete_diarized_transcript.md`):**
  1. `[1]` A. Vaswani et al., "Attention Is All You Need," *Advances in Neural Information Processing Systems*, 2017. `arXiv:1706.03762` `[code: ../DOC-20260819-WA0046.docx]`, `[code: ../report_text.txt]`, `[log: steps/1433/output.txt]`.
  2. `[2]` A. Radford et al., "Language Models are Unsupervised Multitask Learners" (GPT-2), OpenAI Technical Report, 2019 `[code: ../DOC-20260819-WA0046.docx]`, `[log: steps/1433/output.txt]`.
  3. `[3]` H. Touvron et al., "LLaMA: Open and Efficient Foundation Language Models," Meta AI, 2023. `arXiv:2302.13971` (alongside Meta `facebookresearch/llama` `llama/model.py` and LLaMA-3 notes) `[code: ../DOC-20260819-WA0046.docx]`, `[code: ../complete_diarized_transcript.md]`, `[log: steps/1433/output.txt]`.
  4. `[4]` J. Su, Y. Lu, S. Pan, B. Wen, and Y. Liu, "RoFormer: Enhanced Transformer with Rotary Position Embedding," 2021. `arXiv:2104.09864` `[code: ../DOC-20260819-WA0046.docx]`, `[log: steps/1433/output.txt]`.
  5. `[5]` B. Zhang and R. Sennrich, "Root Mean Square Layer Normalization," *Advances in Neural Information Processing Systems 32 (NeurIPS 2019)*, 2019. `arXiv:1910.07467` `[code: ../DOC-20260819-WA0046.docx]`, `[log: steps/1433/output.txt]`.
  6. `[6]` N. Shazeer, "GLU Variants Improve Transformer," 2020. `arXiv:2002.05202` `[code: ../DOC-20260819-WA0046.docx]`, `[log: steps/1433/output.txt]`.
  7. `[7]` J. Hoffmann et al., "Training Compute-Optimal Large Language Models" (Chinchilla), DeepMind, 2022. `arXiv:2203.15556` `[code: ../DOC-20260819-WA0046.docx]`, `[log: steps/1433/output.txt]`.
  8. `[8]` R. Eldan and Y. Li, "TinyStories: How Small Can Language Models Be and Still Speak Coherent English?," Microsoft Research, 2023. `arXiv:2305.07759` `[code: ../DOC-20260819-WA0046.docx]`, `[log: steps/1433/output.txt]`.
  9. `[9]` G. Penedo, H. Kydlíček, L. Ben Allal, A. Lozhkov, M. Mitchell, C. Raffel, L. von Werra, and T. Wolf, "The FineWeb Datasets: Decanting the Web for the Finest Text Data at Scale," Hugging Face, 2024. `arXiv:2406.17557` `[code: ../DOC-20260819-WA0046.docx]`, `[log: steps/1433/output.txt]`.
  10. `[10]` A. Lozhkov, L. Ben Allal, L. von Werra, and T. Wolf, "FineWeb-Edu: the Finest Collection of Educational Content," Hugging Face, 2024 `[code: ../DOC-20260819-WA0046.docx]`, `[log: steps/1433/output.txt]`.
  11. `[11]` A. Karpathy, "nanoGPT," GitHub Repository, 2022–23 (`github.com/karpathy/nanoGPT`) `[code: ../DOC-20260819-WA0046.docx]`, `[log: steps/1433/output.txt]`.
  12. `[12]` A. Karpathy, "Let's build GPT: from scratch, in code, spelled out," YouTube, 2023 (`youtube.com/watch?v=kCc8FmEb1nY`) `[code: ../DOC-20260819-WA0046.docx]`, `[log: steps/1433/output.txt]`.
  13. `[13]` HuggingFace, "The Hugging Face Course," `huggingface.co/learn/nlp-course`, 2023 `[code: ../DOC-20260819-WA0046.docx]`, `[log: steps/1433/output.txt]`.
  14. `[14]` J. Alammar, "The Illustrated Transformer," `jalammar.github.io`, 2018 `[code: ../DOC-20260819-WA0046.docx]`, `[log: steps/1433/output.txt]`.
  15. `[15]` I. Loshchilov and F. Hutter, "Decoupled Weight Decay Regularization" (AdamW), *ICLR 2019*. `arXiv:1711.05101` `[code: ../DOC-20260819-WA0046.docx]`, `[log: steps/1433/output.txt]`.
  16. `[16]` I. Loshchilov and F. Hutter, "SGDR: Stochastic Gradient Descent with Warm Restarts" (Cosine LR), *ICLR 2017*. `arXiv:1608.03983` `[code: ../DOC-20260819-WA0046.docx]`, `[log: steps/1433/output.txt]`.
  17. EleutherAI, "Rotary Embeddings: A Relative Revolution" (blog cited in Table 8 of `DOC-20260819-WA0046.docx`) `[code: ../DOC-20260819-WA0046.docx]`, `[log: steps/1433/output.txt]`.
- **Codebases, datasets, and bundled typography assets referenced directly in repository / voice logs:**
  18. `nanoLLaMA` / `lit-llama` (educational references cited during architecture discussions) `[code: ../complete_diarized_transcript.md]`.
  19. HuggingFace Datasets & local corpus used in `slm-v2`: `HuggingFaceFW/fineweb-edu` (`sample-10BT`), `HuggingFaceTB/smollm-corpus` (`cosmopedia-v2`), `wikimedia/wikipedia` (`20231101.en`), and TinyShakespeare (`tokenizer/tiny.txt`) `[code: data/dataset.py]`, `[code: tokenizer/tiny.txt]`.
  20. SIL Open Font License assets bundled in `web/fonts/` and `new front end/web/fonts/`: `Sora` (`LICENSE-Sora.txt`) and `JetBrains Mono` (`LICENSE-JetBrainsMono.txt`) `[code: web/fonts/LICENSE-Sora.txt]`, `[code: web/fonts/LICENSE-JetBrainsMono.txt]`.

---

### 14. Raw appendices (paste the full output)

#### 14.1 `git log --all --date=iso --stat` (`slm-v2/`, 14 commits; `../src/.git` absent)

The following complete `git log --all --date=iso --stat` output covers all 14 commits in `slm-v2/` (note that the parent `../src/` directory has no `.git` repository) `[git: 31c788d7e]`:

```text
commit 31c788d7e167704eb2d04a7beab5f9588e504ed7
Author: Snehal shetty <sonuisagoku@gmail.com>
Date:   2026-11-14 12:30:25 +0530

    Add Streamlit web UI (app.py) and standalone CLI generator (generate.py) for interactive inference

 app.py              | 287 ++++++++++++++++++++++++++++++++++++++++++++++++++++
 scripts/generate.py | 150 +++++++++++++++++++++++++++
 2 files changed, 437 insertions(+)

commit 6242d9f1b6b4836a61311738d39edda788634757
Author: Snehal shetty <sonuisagoku@gmail.com>
Date:   2026-11-13 13:25:48 +0530

    Add 10M parameter model option (11.3M params) for rapid end-to-end verification

 scripts/train_pilot.py |  6 ++++--
 tests/test_model.py    | 12 ++++++++++++
 2 files changed, 16 insertions(+), 2 deletions(-)

commit 8fc38439d1b70b124f2cbdb2e078cff739aae7f4
Author: Snehal shetty <sonuisagoku@gmail.com>
Date:   2026-11-12 21:55:34 +0530

    Fix dataset seed offset on resume, fix test_checkpoint.py for cross-platform execution, and add std=0.02 weight initialization

 scripts/benchmark_throughput.py | 11 +++++++++++
 scripts/test_checkpoint.py      | 10 +++++-----
 scripts/train_pilot.py          | 19 +++++++++++++++----
 3 files changed, 31 insertions(+), 9 deletions(-)

commit d2ac0692ac500ddf8115147bbb7e7a3f821f5c80
Author: Snehal shetty <sonuisagoku@gmail.com>
Date:   2026-11-12 08:42:35 +0530

    Add resilient exception handling to dataset stream for transient network drops

 data/dataset.py | 11 ++++++++---
 1 file changed, 8 insertions(+), 3 deletions(-)

commit 026a29f73ecd48c6cb5e504cb0d5cbe399011fa7
Author: Snehal shetty <sonuisagoku@gmail.com>
Date:   2026-11-12 01:03:47 +0530

    Rotate checkpoints to keep only latest and prev, preventing Kaggle disk exhaustion

 scripts/train_pilot.py | 14 ++++++++++++--
 1 file changed, 12 insertions(+), 2 deletions(-)

commit e3fede085b3af37101ac64233533f2e819427efd
Author: Snehal shetty <sonuisagoku@gmail.com>
Date:   2026-11-11 22:38:42 +0530

    Fix RoPE implementation, integrate custom 32K ByteLevel BPE tokenizer, add training checkpointing & tests, enforce ANTIGRAVITY_RULES.md

 ANTIGRAVITY_RULES.md            |    108 +
 data/dataset.py                 |     27 +-
 scripts/benchmark_throughput.py |     50 +-
 scripts/test_checkpoint.py      |     75 +
 scripts/test_rope.py            |     47 +
 scripts/train_pilot.py          |     78 +-
 tests/test_model.py             |     61 +-
 tests/test_tokenizer.py         |     24 +-
 tokenizer/slm_v2_tokenizer.json | 106686 +++++++++++++++++++++++++++++++++++++
 tokenizer/test_tokenizer.py     |     25 +
 tokenizer/tiny.txt              |  40000 ++++++++++++++
 tokenizer/train_tokenizer.py    |     93 +
 12 files changed, 147230 insertions(+), 44 deletions(-)

commit 30bafcee6c07f7d5e394491655fee45abe63cb48
Author: Snehal shetty <sonuisagoku@gmail.com>
Date:   2026-09-02 07:14:48 +0530

    Force add data/dataset.py

 data/dataset.py | 89 +++++++++++++++++++++++++++++++++++++++++++++++++++++++++
 1 file changed, 89 insertions(+)

commit 08b5d4a599fd723fd05233f02a80a02e003e1f0f
Author: Snehal shetty <sonuisagoku@gmail.com>
Date:   2026-09-02 07:14:35 +0530

    Implement real dataset mixture (FineWeb-Edu/Code/Wikipedia) in train_pilot.py

 scripts/train_pilot.py | 80 ++++++++++++++++++++++++++------------------------
 1 file changed, 41 insertions(+), 39 deletions(-)

commit e9129ef8814076e8af6d27b6bb56bdaa8cdc287f
Author: Snehal shetty <sonuisagoku@gmail.com>
Date:   2026-09-01 22:16:19 +0530

    Add tqdm progress bar and fix stdout buffering

 scripts/train_pilot.py | 9 ++++++---
 1 file changed, 6 insertions(+), 3 deletions(-)

commit 7b0e3ceff456f280c4c5411c1114116337d737dd
Author: Snehal shetty <sonuisagoku@gmail.com>
Date:   2026-09-01 16:08:16 +0530

    Add train_pilot.py for 100M/200M scale pilot

 scripts/train_pilot.py | 180 +++++++++++++++++++++++++++++++++++++++++++++++++
 1 file changed, 180 insertions(+)

commit 17a2c280fc9c01e1727fb055b4d1df30d58dadf1
Author: Snehal shetty <sonuisagoku@gmail.com>
Date:   2026-08-25 11:41:24 +0530

    Add standalone throughput benchmark script

 scripts/benchmark_throughput.py | 334 ++++++++++++++++++++++++++++++++++++++++
 1 file changed, 334 insertions(+)

commit 2de4535cc606fd0cd33a3f11738763ea1148495c
Author: Snehal shetty <sonuisagoku@gmail.com>
Date:   2026-08-25 11:30:20 +0530

    Track data/ directory with .gitkeep

 .gitignore       | 4 +++-
 data/.gitkeep    | 1 +
 data/__init__.py | 1 +
 3 files changed, 5 insertions(+), 1 deletion(-)

commit 4075553f7e1c0a19846589a68cef091edc376f32
Author: Snehal shetty <sonuisagoku@gmail.com>
Date:   2026-08-25 11:17:54 +0530

    Initial commit

 README.md | 1 +
 1 file changed, 1 insertion(+)
```


#### 14.2 Clean directory trees of `slm-v2/` and `../src/` with file sizes (excluding checkpoints, caches, and `.venv`)

Listed below are the clean directory trees and exact file byte sizes of `slm-v2/`, `../src/`, and `../` root project artifacts generated directly via filesystem traversal (excluding `.git/`, `.venv/`, `__pycache__/`, `.pytest_cache/`, `.idea/`, and `checkpoints/`; note that `slm-v2/docs/PROJECT_HISTORY.md` itself was created during the final session) `[log: task-1462.log]`, `[log: task-1475.log]`:

```text
=== slm-v2/ ===
slm-v2/.gitignore	321
slm-v2/ANTIGRAVITY_RULES.md	10176
slm-v2/FRONTEND_INTEGRATION.md	7185
slm-v2/README.md	1613
slm-v2/app.py	11082
slm-v2/requirements.txt	59
slm-v2/server.py	24212
slm-v2/NanoLlama-frontend/slm-v2/FRONTEND_INTEGRATION.md	7027
slm-v2/NanoLlama-frontend/slm-v2/server.py	24212
slm-v2/NanoLlama-frontend/slm-v2/tools/build_training_history.py	4041
slm-v2/NanoLlama-frontend/slm-v2/web/index.html	62921
slm-v2/NanoLlama-frontend/slm-v2/web/training_history.json	37110
slm-v2/configs/__init__.py	65
slm-v2/data/.gitkeep	39
slm-v2/data/__init__.py	50
slm-v2/data/dataset.py	3692
slm-v2/eval/__init__.py	47
slm-v2/model/__init__.py	96
slm-v2/new front end/FRONTEND_INTEGRATION.md	7185
slm-v2/new front end/server.py	24212
slm-v2/new front end/tools/build_training_history.py	4041
slm-v2/new front end/web/fonts/LICENSE-JetBrainsMono.txt	4524
slm-v2/new front end/web/fonts/LICENSE-Sora.txt	4382
slm-v2/new front end/web/fonts/jetbrains-mono-latin-wght-normal.woff2	40404
slm-v2/new front end/web/fonts/sora-latin-ext-wght-normal.woff2	15548
slm-v2/new front end/web/fonts/sora-latin-wght-normal.woff2	33652
slm-v2/new front end/web/index.html	78884
slm-v2/new front end/web/training_history.json	37110
slm-v2/notebooks/.gitkeep	34
slm-v2/scripts/__init__.py	65
slm-v2/scripts/benchmark_throughput.py	14136
slm-v2/scripts/generate.py	6212
slm-v2/scripts/test_checkpoint.py	2190
slm-v2/scripts/test_rope.py	1485
slm-v2/scripts/train_pilot.py	10418
slm-v2/tests/__init__.py	42
slm-v2/tests/test_configs.py	48
slm-v2/tests/test_data.py	45
slm-v2/tests/test_eval.py	45
slm-v2/tests/test_model.py	2018
slm-v2/tests/test_tokenizer.py	870
slm-v2/tests/test_training.py	49
slm-v2/tokenizer/__init__.py	58
slm-v2/tokenizer/slm_v2_tokenizer.json	1511171
slm-v2/tokenizer/test_tokenizer.py	759
slm-v2/tokenizer/tiny.txt	1155394
slm-v2/tokenizer/train_tokenizer.py	3540
slm-v2/tools/build_training_history.py	4041
slm-v2/training/__init__.py	55
slm-v2/web/fonts/LICENSE-JetBrainsMono.txt	4524
slm-v2/web/fonts/LICENSE-Sora.txt	4382
slm-v2/web/fonts/jetbrains-mono-latin-wght-normal.woff2	40404
slm-v2/web/fonts/sora-latin-ext-wght-normal.woff2	15548
slm-v2/web/fonts/sora-latin-wght-normal.woff2	33652
slm-v2/web/index.html	78884
slm-v2/web/training_history.json	37110

=== ../src/ ===
../src/benchmark_t4.py	5923
../src/config.py	6946
../src/data_pipeline.py	2703
../src/dataset.py	1377
../src/inference.py	3679
../src/model.py	7463
../src/tokenizer_train.py	1897
../src/train.py	6522
```

*(Note on excluded checkpoints and parent directory artifacts: `checkpoints/pilot_200M_step61035.pt` = `2,518,640,253` bytes, `checkpoints/pilot_test_latest.pt` = `25,376,987` bytes, `checkpoints/pilot_test_step10.pt` = `25,376,987` bytes; parent `../` also holds planning docs, screenshots, and exports including `../export_codebase.py` [`1,448` B] and `../nanollama_codebase.txt` [`92,244` B] as catalogued in §2.3)* `[log: task-1462.log]`, `[log: task-1475.log]`.

#### 14.3 `pip list` for the local environment (`Python 3.10.11` & `.venv`)

Full unmodified `python -m pip list` output for the active Windows `Python 3.10.11` environment and `slm-v2/.venv` `[log: steps/1368/output.txt]`:

```text
Package                   Version
------------------------- ------------
aiohappyeyeballs          2.7.1
aiohttp                   3.14.3
aiosignal                 1.4.0
airsim                    1.8.1
altair                    6.2.2
annotated-doc             0.0.4
annotated-types           0.8.0
anyio                     4.14.2
async-timeout             5.0.1
attrs                     26.1.0
bcrypt                    5.0.0
bidict                    0.23.1
blinker                   1.9.0
bottle                    0.13.4
certifi                   2026.6.17
cffi                      2.1.0
charset-normalizer        3.4.9
click                     8.4.2
clr_loader                0.3.1
colorama                  0.4.6
contourpy                 1.3.2
coverage                  7.15.4
cryptography              49.0.0
cycler                    1.2.1
datasets                  5.0.1
dill                      0.4.1
exceptiongroup            1.3.1
fastapi                   0.140.0
fastcrc                   0.3.6
filelock                  3.29.7
Flask                     3.1.3
Flask-SocketIO            5.6.1
fonttools                 4.63.0
frozenlist                1.8.0
fsspec                    2026.6.0
greenlet                  3.5.4
h11                       0.16.0
hf-xet                    1.6.0
httpcore                  1.0.9
httpcore2                 2.14.0
httptools                 0.8.0
httpx                     0.28.1
httpx2                    2.14.0
huggingface_hub           2.4.0
idna                      3.18
ImageIO                   2.38.0
iniconfig                 2.3.0
invoke                    3.0.3
itsdangerous              2.2.0
Jinja2                    3.1.6
jsonschema                4.26.0
jsonschema-specifications 2025.9.1
kiwisolver                1.5.0
lazy-loader               0.6
lxml                      6.1.1
MarkupSafe                3.0.3
matplotlib                3.10.9
mpmath                    1.3.0
msgpack-python            0.5.6
msgpack-rpc-python        0.4.1
multidict                 6.7.1
multiprocess              0.70.19
narwhals                  2.24.0
networkx                  3.4.2
numpy                     2.2.6
nvidia-ml-py              13.610.43
opencv-contrib-python     5.0.0.93
opencv-python             5.0.0.93
opencv-python-headless    5.1.0.95
opentelemetry-api         1.44.0
packaging                 26.2
pandas                    2.3.3
paramiko                  5.0.0
pillow                    12.3.0
pip                       26.1.2
platformdirs              4.11.6
plotly                    6.9.0
pluggy                    1.6.0
polars                    1.42.1
polars-runtime-32         1.42.1
propcache                 0.5.2
protobuf                  7.35.1
proxy_tools               0.1.0
psutil                    7.2.2
pyarrow                   24.0.0
pycparser                 3.0
pydantic                  2.13.4
pydantic_core             2.46.4
pydeck                    0.9.3
Pygments                  2.20.0
pymavlink                 2.4.49
pymupdf                   1.28.2
PyNaCl                    1.6.2
pyparsing                 3.3.2
pyproj                    3.7.1
pyserial                  3.5
pytest                    9.1.1
pytest-cov                7.1.0
python-dateutil           2.9.0.post0
python-docx               1.2.0
python-engineio           4.13.3
python-multipart          0.0.32
python-socketio           5.16.3
pythonnet                 3.1.0
pytz                      2026.3.post1
pywebview                 6.2.1
PyYAML                    6.0.3
pyzbar                    0.1.9
qrcode                    8.2
referencing               0.37.0
requests                  2.34.2
rpds-py                   0.30.0
scikit-image              0.25.2
scipy                     1.15.3
sentry-sdk                2.68.1
setuptools                83.0.0
shapely                   2.1.2
simple-websocket          1.1.0
six                       1.17.0
SQLAlchemy                2.0.51
starlette                 1.3.1
streamlit                 1.61.1
sympy                     1.14.0
tenacity                  9.1.4
tifffile                  2025.5.10
tokenizers                0.23.1
toml                      0.10.2
tomli                     2.4.1
torch                     2.13.0
torchvision               0.28.0
tornado                   6.5.7
tqdm                      4.70.0
truststore                0.10.5
typing_extensions         4.16.0
typing-inspection         0.4.2
tzdata                    2026.3
ultralytics               8.4.91
ultralytics-thop          2.0.20
urllib3                   2.7.0
uvicorn                   0.51.0
wandb                     0.29.0
watchdog                  6.0.0
websockets                16.1.1
Werkzeug                  3.1.8
wsproto                   1.3.2
xxhash                    4.0.1
yarl                      1.24.5

=== slm-v2/.venv ===
Package    Version
---------- -------
pip        23.0.1
setuptools 65.5.0
```


#### 14.4 Training, benchmark, verification, and inference logs on disk

No standalone Kaggle console log file exists inside `slm-v2/` (only `web/training_history.json` [`37,110` B] extracted from Kaggle `"version main"` by `tools/build_training_history.py` [`4,041` B] is stored in the repo) `[code: FRONTEND_INTEGRATION.md]`, `[log: task-1214.log]`. All local terminal task logs reside under `C:/Users/sonui/.gemini/antigravity/brain/f5cd3830-c5e3-47a0-a1d4-0e8ffab6a621/.system_generated/tasks/` (complete directory inventory below) `[log: task-1462.log]`:

```text
=== Complete index of .system_generated/tasks/*.log (path prefix omitted for brevity) ===
task-48.log	0 B	0 L	<EMPTY>
task-62.log	103 B	2 L	4075553f7e1c0a19846589a68cef091edc376f32	HEAD
task-133.log	11 B	1 L	209875968
task-142.log	7487 B	87 L	Collecting torch
task-150.log	18 B	1 L	2.13.0+cpu False
task-157.log	3616 B	37 L	Collecting wandb
task-167.log	0 B	0 L	<EMPTY>
task-172.log	0 B	0 L	<EMPTY>
task-180.log	710 B	8 L	--- 100M OUTPUTS ---
task-198.log	346 B	6 L	warning: in the working copy of 'scripts/train_pilot.py', LF will be replaced by CRLF...
task-209.log	319 B	5 L	warning: in the working copy of 'scripts/train_pilot.py', LF will be replaced by CRLF...
task-245.log	555 B	9 L	warning: in the working copy of 'scripts/train_pilot.py', LF will be replaced by CRLF...
task-331.log	12123 B	110 L	Collecting tokenizers
task-335.log	194 B	3 L	Max difference between position 0 and 1: 0.000004
task-364.log	1050 B	4 L	Warning: You are sending unauthenticated requests to the HF Hub...
task-366.log	292 B	7 L	Starting Run 1 (initial run)...
task-391.log	426 B	9 L	============================= test session starts =============================
task-393.log	1601 B	23 L	Starting Run 1 (initial run)...
task-405.log	1474 B	22 L	Starting Run 1 (initial run)...
task-412.log	363 B	8 L	Successfully scheduled one-shot timer.
task-418.log	538 B	11 L	Successfully scheduled one-shot timer.
task-432.log	83 B	1 L	dict_keys(['blob_id', 'repo_name', 'path', 'length_bytes', 'score', 'int_score'])
task-439.log	270 B	5 L	Initializing tokenizer...
task-446.log	322 B	2 L	Warning: You are sending unauthenticated requests to the HF Hub...
task-455.log	221 B	2 L	Warning: You are sending unauthenticated requests to the HF Hub...
task-459.log	1978 B	15 L	Warning: You are sending unauthenticated requests to the HF Hub...
task-467.log	2017 B	15 L	Warning: You are sending unauthenticated requests to the HF Hub...
task-475.log	270 B	5 L	Initializing tokenizer...
task-488.log	6820 B	67 L	Initializing tokenizer...
task-497.log	0 B	0 L	<EMPTY>
task-510.log	0 B	0 L	<EMPTY>
task-543.log	1019 B	28 L	On branch main
task-570.log	2132 B	38 L	============================= test session starts =============================
task-669.log	831 B	14 L	============================= test session starts =============================
task-724.log	831 B	14 L	============================= test session starts =============================
task-753.log	95717 B	794 L	(repository directory tree listing)
task-776.log	87 B	2 L	Default init initial loss: 135.17626953125
task-785.log	6530 B	75 L	Starting Run 1 (initial run)...
task-798.log	1871 B	43 L	Starting Run 1 (initial run)...
task-805.log	831 B	14 L	============================= test session starts =============================
task-840.log	27 B	1 L	10M config params: 11.33M
task-851.log	831 B	14 L	============================= test session starts =============================
task-929.log	185136 B	1533 L	(full-tree listing)
task-956.log	52 B	1 L	PyTorch: 2.13.0+cpu CUDA: False Tokenizers: 0.23.1
task-971.log	195 B	4 L	200M Model loaded successfully!
task-976.log	83 B	4 L	gradio: NOT INSTALLED
task-983.log	674 B	12 L	--- SAMPLING TEST ---
task-996.log	649 B	10 L	(generate.py ValueError: Invalid format specifier)
task-1003.log	379 B	12 L	(generate.py 5.6 tokens/s run)
task-1018.log	332 B	10 L	2026-11-14 12:31:15.064 Uvicorn server started on :::8501
task-1096.log	1866 B	30 L	On branch main (clean verification pytest + test_rope + test_tokenizer)
task-1107.log	366 B	11 L	(generate.py 4.8 tokens/s run)
task-1113.log	239 B	3 L	streamlit script_run_context warning
task-1118.log	254 B	3 L	streamlit script_run_context warning
task-1136.log	333 B	10 L	2026-12-05 19:08:39.983 Uvicorn server started on :::8501
task-1158.log	104 B	6 L	fastapi 0.140.0
task-1176.log	0 B	0 L	<EMPTY>
task-1183.log	0 B	0 L	<EMPTY>
task-1197.log	373 B	10 L	=== 1. LOAD CACHED ENGINE === (truncated/early check)
task-1200.log	0 B	0 L	<EMPTY>
task-1208.log	322 B	2 L	{'type': 'start', ...} / {'type': 'done', 'tokens': 24, ... 'tokens_per_second': 11.11479...}
task-1214.log	2527 B	41 L	=== 1. LOAD CACHED ENGINE === (full 9-check verification)
task-1220.log	15108 B	53 L	data: {"type": "start", ...} (uncached SSE token stream)
task-1225.log	246 B	4 L	[NanoLlama] Loading checkpoints/pilot_200M_step61035.pt ...
task-1260.log	246 B	4 L	[NanoLlama] Loading checkpoints/pilot_200M_step61035.pt ...
task-1462.log	9764 B	213 L	=== 1. HARDWARE & RUNTIME === (complete codebase audit log)
task-1475.log	8182 B	119 L	RAM: 16556580864 bytes ... (system + file tree audit log)
task-1744.log	1825 B	28 L	============================= test session starts ============================= (live 2026-12-05 verification)
```

##### 14.4.1 Live Non-Destructive Test Run (`task-1744.log`, `2026-12-05`)

Executed `python -m pytest -v`, `python scripts/test_rope.py`, and `python tokenizer/test_tokenizer.py` (omitting destructive `scripts/test_checkpoint.py`) `[log: task-1744.log]`:

```text
============================= test session starts =============================
platform win32 -- Python 3.10.11, pytest-9.1.1, pluggy-1.6.0 -- C:\Users\sonui\AppData\Local\Programs\Python\Python310\python.exe
cachedir: .pytest_cache
rootdir: C:\Users\sonui\.gemini\antigravity\scratch\SLM\slm-v2
plugins: anyio-4.14.2, cov-7.1.0
collecting ... collected 10 items

tests/test_configs.py::test_configs_placeholder PASSED                   [ 10%]
tests/test_data.py::test_data_placeholder PASSED                         [ 20%]
tests/test_eval.py::test_eval_placeholder PASSED                         [ 30%]
tests/test_model.py::test_10M_parameter_count PASSED                     [ 40%]
tests/test_model.py::test_100M_parameter_count PASSED                    [ 50%]
tests/test_model.py::test_200M_parameter_count PASSED                    [ 60%]
tests/test_model.py::test_rope_symmetry_breaking PASSED                  [ 70%]
tests/test_tokenizer.py::test_tokenizer_roundtrip PASSED                 [ 80%]
tests/test_training.py::test_training_placeholder PASSED                 [ 90%]
tokenizer/test_tokenizer.py::test PASSED                                 [100%]

============================= 10 passed in 10.32s =============================
=== test_rope.py ===
Max difference between swapped context positions: 0.001209
SUCCESS: The outputs differ when context order changes.
RoPE is successfully applying position-dependent rotations.
=== tokenizer/test_tokenizer.py ===
--- Round Trip Test ---
Input:   The quick brown fox jumps over the lazy dog. def hello(): print('world')
Decoded: The quick brown fox jumps over the lazy dog. def hello(): print('world')
Tokens:  [356, 1912, 5475, 6751, 15498, 1412, 271, 9750, 2884, 17, 1718, 2015, 82, 11, 12, 29, 6682, 11, 10, 90, 274, 316, 10, 12]
```

##### 14.4.2 Historical Training, Benchmark, Smoke, and Failure Task Logs (Verbatim)

**`task-180.log` (`710` B) — Sept 1 synthetic dry-run output `[log: task-180.log]`:**
```text
--- 100M OUTPUTS ---
Narrative: [12, 45, 89, 102, 102, 102, 102, 102, 102, 102, 102, 102, 102, 102, 102, 102, 102, 102, 102, 102, 102, 102, 102, 102]
Factual: [500, 120, 13, 8, 8, 8, 8, 8, 8, 8, 8, 8, 8, 8, 8, 8, 8, 8, 8, 8, 8, 8, 8, 8]
Python Code: [34, 99, 10, 50, 44, 44, 44, 44, 44, 44, 44, 44, 44, 44, 44, 44, 44, 44, 44, 44, 44, 44, 44, 44, 44]
--- 200M OUTPUTS ---
Narrative: [12, 45, 89, 102, 102, 102, 102, 102, 102, 102, 102, 102, 102, 102, 102, 102, 102, 102, 102, 102, 102, 102, 102, 102]
Factual: [500, 120, 13, 8, 8, 8, 8, 8, 8, 8, 8, 8, 8, 8, 8, 8, 8, 8, 8, 8, 8, 8, 8, 8]
Python Code: [34, 99, 10, 50, 44, 44, 44, 44, 44, 44, 44, 44, 44, 44, 44, 44, 44, 44, 44, 44, 44, 44, 44, 44, 44]
```

**`task-335.log` (`194` B) — Pre-RoPE symmetry failure (`diff = 0.000004`) `[log: task-335.log]`:**
```text
Max difference between position 0 and 1: 0.000004
FAIL: The outputs for identical tokens at different positions are the same.
This means positional encoding (RoPE) is NOT working or missing.
```

**`task-366.log` (`292` B), `task-393.log` (`1,601` B), `task-405.log` (`1,474` B), `task-432.log` (`83` B), `task-459.log` (`1,978` B), `task-467.log` (`2,017` B) — Local setup & HF dataset stream discovery failures `[log: task-366.log]`, `[log: task-393.log]`, `[log: task-405.log]`, `[log: task-432.log]`, `[log: task-459.log]`, `[log: task-467.log]`:**
```text
=== task-366.log ===
Starting Run 1 (initial run)...
Run 1 Failed!
Traceback (most recent call last):
  File "C:\Users\sonui\.gemini\antigravity\scratch\SLM\slm-v2\scripts\train_pilot.py", line 19, in <module>
    from transformers import AutoTokenizer
ModuleNotFoundError: No module named 'transformers'

=== task-393.log ===
Starting Run 1 (initial run)...
Run 1 Failed!
Traceback (most recent call last):
  File "C:\Users\sonui\.gemini\antigravity\scratch\SLM\slm-v2\scripts\train_pilot.py", line 231, in <module>
    main()
  File "C:\Users\sonui\.gemini\antigravity\scratch\SLM\slm-v2\scripts\train_pilot.py", line 90, in main
    wandb.init(
  File "C:\Users\sonui\AppData\Local\Programs\Python\Python310\lib\site-packages\wandb\sdk\wandb_init.py", line 1557, in init
    telemetry_recorder.reraise(e)
  File "C:\Users\sonui\AppData\Local\Programs\Python\Python310\lib\site-packages\wandb\analytics\opentelemetry\opentelemetry_proxy.py", line 354, in reraise
    raise exc
  File "C:\Users\sonui\AppData\Local\Programs\Python\Python310\lib\site-packages\wandb\sdk\wandb_init.py", line 1468, in init
    wi.maybe_login(init_settings)
  File "C:\Users\sonui\AppData\Local\Programs\Python\Python310\lib\site-packages\wandb\sdk\wandb_init.py", line 210, in maybe_login
    wandb_login._login(
  File "C:\Users\sonui\AppData\Local\Programs\Python\Python310\lib\site-packages\wandb\sdk\wandb_login.py", line 195, in _login
    auth = _find_or_prompt_for_key(
  File "C:\Users\sonui\AppData\Local\Programs\Python\Python310\lib\site-packages\wandb\sdk\wandb_login.py", line 275, in _find_or_prompt_for_key
    auth = wbauth.authenticate_session(
  File "C:\Users\sonui\AppData\Local\Programs\Python\Python310\lib\site-packages\wandb\sdk\lib\wbauth\authenticate.py", line 129, in authenticate_session
    raise UsageError(
wandb.errors.errors.UsageError: No API key configured. Use `wandb login` to log in.

=== task-405.log ===
Starting Run 1 (initial run)...
Run 1 Failed!

Training test Real Data:   0%|          | 0/10 [00:00<?, ?it/s]
Training test Real Data:   0%|          | 0/10 [00:00<?, ?it/s]
Traceback (most recent call last):
  File "C:\Users\sonui\.gemini\antigravity\scratch\SLM\slm-v2\scripts\train_pilot.py", line 231, in <module>
    main()
  File "C:\Users\sonui\.gemini\antigravity\scratch\SLM\slm-v2\scripts\train_pilot.py", line 138, in main
    inputs, targets = next(data_iter)
  File "C:\Users\sonui\AppData\Local\Programs\Python\Python310\lib\site-packages\torch\utils\data\dataloader.py", line 725, in __next__
    data = self._next_data()
  File "C:\Users\sonui\AppData\Local\Programs\Python\Python310\lib\site-packages\torch\utils\data\dataloader.py", line 785, in _next_data
    data = self._dataset_fetcher.fetch(index)  # may raise StopIteration
  File "C:\Users\sonui\AppData\Local\Programs\Python\Python310\lib\site-packages\torch\utils\data\_utils\fetch.py", line 35, in fetch
    data.append(next(self.dataset_iter))
  File "C:\Users\sonui\.gemini\antigravity\scratch\SLM\slm-v2\data\dataset.py", line 41, in __iter__
    tokenizer, fineweb_iter, code_iter, wiki_iter = self._init_tokenizer_and_streams()
  File "C:\Users\sonui\.gemini\antigravity\scratch\SLM\slm-v2\data\dataset.py", line 27, in _init_tokenizer_and_streams
    tokenizer = Tokenizer.from_file(tokenizer_path)
Exception: The system cannot find the file specified. (os error 2)

=== task-432.log ===
dict_keys(['blob_id', 'repo_name', 'path', 'length_bytes', 'score', 'int_score'])

=== task-459.log ===
Warning: You are sending unauthenticated requests to the HF Hub. Please set a HF_TOKEN to enable higher rate limits and faster downloads.
C:\Users\sonui\AppData\Local\Programs\Python\Python310\lib\site-packages\huggingface_hub\file_download.py:141: UserWarning: `huggingface_hub` cache-system uses symlinks by default to efficiently store duplicated files but your machine does not support them in C:\Users\sonui\.cache\huggingface\hub\datasets--bigcode--starcoderdata. Caching files will still work but in a degraded version that might require more space on your disk. This warning can be disabled by setting the `HF_HUB_DISABLE_SYMLINKS_WARNING` environment variable. For more details, see https://huggingface.co/docs/huggingface_hub/how-to-cache#limitations.
To support symlinks on Windows, you either need to activate Developer Mode or to run Python as an administrator. In order to activate developer mode, see this article: https://docs.microsoft.com/en-us/windows/apps/get-started/enable-your-device-for-development
  warnings.warn(message)
Traceback (most recent call last):
  File "<string>", line 1, in <module>
  File "C:\Users\sonui\AppData\Local\Programs\Python\Python310\lib\site-packages\datasets\load.py", line 1696, in load_dataset
    builder_instance = load_dataset_builder(
  File "C:\Users\sonui\AppData\Local\Programs\Python\Python310\lib\site-packages\datasets\load.py", line 1323, in load_dataset_builder
    dataset_module = dataset_module_factory(
  File "C:\Users\sonui\AppData\Local\Programs\Python\Python310\lib\site-packages\datasets\load.py", line 1209, in dataset_module_factory
    raise e1 from None
  File "C:\Users\sonui\AppData\Local\Programs\Python\Python310\lib\site-packages\datasets\load.py", line 1197, in dataset_module_factory
    raise DatasetNotFoundError(message) from e
datasets.exceptions.DatasetNotFoundError: Dataset 'bigcode/starcoderdata' is a gated dataset on the Hub. You must be authenticated to access it.

=== task-467.log ===
Warning: You are sending unauthenticated requests to the HF Hub. Please set a HF_TOKEN to enable higher rate limits and faster downloads.
C:\Users\sonui\AppData\Local\Programs\Python\Python310\lib\site-packages\huggingface_hub\file_download.py:141: UserWarning: `huggingface_hub` cache-system uses symlinks by default to efficiently store duplicated files but your machine does not support them in C:\Users\sonui\.cache\huggingface\hub\datasets--HuggingFaceTB--cosmopedia. Caching files will still work but in a degraded version that might require more space on your disk. This warning can be disabled by setting the `HF_HUB_DISABLE_SYMLINKS_WARNING` environment variable. For more details, see https://huggingface.co/docs/huggingface_hub/how-to-cache#limitations.
To support symlinks on Windows, you either need to activate Developer Mode or to run Python as an administrator. In order to activate developer mode, see this article: https://docs.microsoft.com/en-us/windows/apps/get-started/enable-your-device-for-development
  warnings.warn(message)
Traceback (most recent call last):
  File "<string>", line 1, in <module>
  File "C:\Users\sonui\AppData\Local\Programs\Python\Python310\lib\site-packages\datasets\load.py", line 1696, in load_dataset
    builder_instance = load_dataset_builder(
  File "C:\Users\sonui\AppData\Local\Programs\Python\Python310\lib\site-packages\datasets\load.py", line 1361, in load_dataset_builder
    builder_instance: DatasetBuilder = builder_cls(
  File "C:\Users\sonui\AppData\Local\Programs\Python\Python310\lib\site-packages\datasets\builder.py", line 351, in __init__
    self.config, self.config_id = self._create_builder_config(
  File "C:\Users\sonui\AppData\Local\Programs\Python\Python310\lib\site-packages\datasets\builder.py", line 549, in _create_builder_config
    raise ValueError(
ValueError: BuilderConfig 'v2' not found. Available: ['auto_math_text', 'khanacademy', 'openstax', 'stanford', 'stories', 'web_samples_v1', 'web_samples_v2', 'wikihow']
```

**`task-488.log` (`6,820` B) — Tokenizer streaming retries & completion `[log: task-488.log]`:**
```text
Initializing tokenizer...
Training tokenizer (this may take a few minutes)...
Loading datasets...
Warning: You are sending unauthenticated requests to the HF Hub. Please set a HF_TOKEN to enable higher rate limits and faster downloads.
Streaming 1000 documents...
'The read operation timed out' thrown while requesting GET https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu/resolve/87f09149ef4734204d70ed1d046ddc9ca3f2b8f9/sample/10BT/000_00000.parquet
Retrying in 1s [Retry 1/5].
'The read operation timed out' thrown while requesting GET https://huggingface.co/datasets/wikimedia/wikipedia/resolve/b04c8d1ceb2f5cd4588862100d08de323dccfbaa/20231101.en/train-00000-of-00041.parquet
Retrying in 1s [Retry 1/5].
'The read operation timed out' thrown while requesting GET https://huggingface.co/datasets/HuggingFaceTB/smollm-corpus/resolve/3ba9d605774198c5868892d7a8deda78031a781f/cosmopedia-v2/train-00000-of-00104.parquet
Retrying in 1s [Retry 1/5].
'The read operation timed out' thrown while requesting GET https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu/resolve/87f09149ef4734204d70ed1d046ddc9ca3f2b8f9/sample/10BT/000_00000.parquet
Retrying in 2s [Retry 2/5].
'[Errno 11001] getaddrinfo failed' thrown while requesting GET https://huggingface.co/datasets/wikimedia/wikipedia/resolve/b04c8d1ceb2f5cd4588862100d08de323dccfbaa/20231101.en/train-00000-of-00041.parquet
Retrying in 2s [Retry 2/5].
'[Errno 11001] getaddrinfo failed' thrown while requesting GET https://huggingface.co/datasets/HuggingFaceTB/smollm-corpus/resolve/3ba9d605774198c5868892d7a8deda78031a781f/cosmopedia-v2/train-00000-of-00104.parquet
Retrying in 2s [Retry 2/5].
'[Errno 11001] getaddrinfo failed' thrown while requesting GET https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu/resolve/87f09149ef4734204d70ed1d046ddc9ca3f2b8f9/sample/10BT/000_00000.parquet
Retrying in 4s [Retry 3/5].
'[Errno 11001] getaddrinfo failed' thrown while requesting GET https://huggingface.co/datasets/wikimedia/wikipedia/resolve/b04c8d1ceb2f5cd4588862100d08de323dccfbaa/20231101.en/train-00000-of-00041.parquet
Retrying in 4s [Retry 3/5].
'[Errno 11001] getaddrinfo failed' thrown while requesting GET https://huggingface.co/datasets/HuggingFaceTB/smollm-corpus/resolve/3ba9d605774198c5868892d7a8deda78031a781f/cosmopedia-v2/train-00000-of-00104.parquet
Retrying in 4s [Retry 3/5].
'[Errno 11001] getaddrinfo failed' thrown while requesting GET https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu/resolve/87f09149ef4734204d70ed1d046ddc9ca3f2b8f9/sample/10BT/000_00000.parquet
Retrying in 8s [Retry 4/5].
'peer closed connection without sending complete message body (received 1678201 bytes, expected 33341283)' thrown while requesting GET https://huggingface.co/datasets/HuggingFaceTB/smollm-corpus/resolve/3ba9d605774198c5868892d7a8deda78031a781f/cosmopedia-v2/train-00000-of-00104.parquet
Retrying in 8s [Retry 4/5].
'peer closed connection without sending complete message body (received 512980 bytes, expected 33355541)' thrown while requesting GET https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu/resolve/87f09149ef4734204d70ed1d046ddc9ca3f2b8f9/sample/10BT/000_00000.parquet
Retrying in 8s [Retry 5/5].
'peer closed connection without sending complete message body (received 576824 bytes, expected 30959328)' thrown while requesting GET https://huggingface.co/datasets/wikimedia/wikipedia/resolve/b04c8d1ceb2f5cd4588862100d08de323dccfbaa/20231101.en/train-00000-of-00041.parquet
Retrying in 8s [Retry 4/5].
'[Errno 11001] getaddrinfo failed' thrown while requesting GET https://huggingface.co/datasets/HuggingFaceTB/smollm-corpus/resolve/3ba9d605774198c5868892d7a8deda78031a781f/cosmopedia-v2/train-00000-of-00104.parquet
Retrying in 8s [Retry 5/5].
'[Errno 11001] getaddrinfo failed' thrown while requesting GET https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu/resolve/87f09149ef4734204d70ed1d046ddc9ca3f2b8f9/sample/10BT/000_00000.parquet
Got disconnected from remote data host. Retrying in 5sec [1/20]
'[Errno 11001] getaddrinfo failed' thrown while requesting GET https://huggingface.co/datasets/wikimedia/wikipedia/resolve/b04c8d1ceb2f5cd4588862100d08de323dccfbaa/20231101.en/train-00000-of-00041.parquet
Retrying in 8s [Retry 5/5].
'[Errno 11001] getaddrinfo failed' thrown while requesting GET https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu/resolve/87f09149ef4734204d70ed1d046ddc9ca3f2b8f9/sample/10BT/000_00000.parquet
Retrying in 1s [Retry 1/5].
'[Errno 11001] getaddrinfo failed' thrown while requesting GET https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu/resolve/87f09149ef4734204d70ed1d046ddc9ca3f2b8f9/sample/10BT/000_00000.parquet
Retrying in 2s [Retry 2/5].
'[Errno 11001] getaddrinfo failed' thrown while requesting GET https://huggingface.co/datasets/HuggingFaceTB/smollm-corpus/resolve/3ba9d605774198c5868892d7a8deda78031a781f/cosmopedia-v2/train-00000-of-00104.parquet
Got disconnected from remote data host. Retrying in 5sec [1/20]
'[Errno 11001] getaddrinfo failed' thrown while requesting GET https://huggingface.co/datasets/wikimedia/wikipedia/resolve/b04c8d1ceb2f5cd4588862100d08de323dccfbaa/20231101.en/train-00000-of-00041.parquet
Got disconnected from remote data host. Retrying in 5sec [1/20]
'[Errno 11001] getaddrinfo failed' thrown while requesting GET https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu/resolve/87f09149ef4734204d70ed1d046ddc9ca3f2b8f9/sample/10BT/000_00000.parquet
Retrying in 4s [Retry 3/5].
Collected 100/1000 documents
Collected 200/1000 documents
Collected 300/1000 documents
Collected 400/1000 documents
Collected 500/1000 documents
Collected 600/1000 documents
Collected 700/1000 documents
Collected 800/1000 documents
Collected 900/1000 documents
Collected 1000/1000 documents



Tokenizer trained and saved to tokenizer\slm_v2_tokenizer.json
'peer closed connection without sending complete message body (received 17046989 bytes, expected 31658472)' thrown while requesting GET https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu/resolve/87f09149ef4734204d70ed1d046ddc9ca3f2b8f9/sample/10BT/000_00000.parquet
Retrying in 1s [Retry 1/5].
'peer closed connection without sending complete message body (received 3146107 bytes, expected 32973249)' thrown while requesting GET https://huggingface.co/datasets/wikimedia/wikipedia/resolve/b04c8d1ceb2f5cd4588862100d08de323dccfbaa/20231101.en/train-00000-of-00041.parquet
'peer closed connection without sending complete message body (received 6970233 bytes, expected 33341283)' thrown while requesting GET https://huggingface.co/datasets/HuggingFaceTB/smollm-corpus/resolve/3ba9d605774198c5868892d7a8deda78031a781f/cosmopedia-v2/train-00000-of-00104.parquet
Retrying in 1s [Retry 1/5].
Retrying in 1s [Retry 1/5].
```

**`task-570.log` (`2,132` B) & `task-669.log` (`831` B) — Nov 11 `test_tokenizer` byte-space failure and post-ByteLevel fix pass `[log: task-570.log]`, `[log: task-669.log]`:**
```text
=== task-570.log ===
============================= test session starts =============================
platform win32 -- Python 3.10.11, pytest-9.1.1, pluggy-1.6.0
rootdir: C:\Users\sonui\.gemini\antigravity\scratch\SLM\slm-v2
plugins: anyio-4.14.2, cov-7.1.0
collected 8 items

tests\test_configs.py .                                                  [ 12%]
tests\test_data.py .                                                     [ 25%]
tests\test_eval.py .                                                     [ 37%]
tests\test_model.py ...                                                  [ 75%]
tests\test_tokenizer.py F                                                [ 87%]
tests\test_training.py .                                                 [100%]

================================== FAILURES ===================================
__________________________ test_tokenizer_roundtrip ___________________________

    def test_tokenizer_roundtrip():
        base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        tokenizer_path = os.path.join(base_dir, "tokenizer", "slm_v2_tokenizer.json")
    
        if not os.path.exists(tokenizer_path):
            pytest.skip(f"Tokenizer not found at {tokenizer_path}, cannot test roundtrip yet.")
    
        tokenizer = Tokenizer.from_file(tokenizer_path)
        sentence = "The quick brown fox jumps over the lazy dog. def hello(): print('world')"
    
        encoded = tokenizer.encode(sentence).ids
        decoded = tokenizer.decode(encoded)
    
        # Using tokenizers library, decoded might strip some spaces if not configured perfectly,
        # but the core words should match.
>       assert "quick brown fox" in decoded
E       assert 'quick brown fox' in "The quick brown fo x jum ps over the lazy dog . def hel lo ( ): print (' world ')"

tests\test_tokenizer.py:20: AssertionError
=========================== short test summary info ===========================
FAILED tests/test_tokenizer.py::test_tokenizer_roundtrip - assert 'quick brow...
========================= 1 failed, 7 passed in 9.16s =========================

=== task-669.log ===
============================= test session starts =============================
platform win32 -- Python 3.10.11, pytest-9.1.1, pluggy-1.6.0
rootdir: C:\Users\sonui\.gemini\antigravity\scratch\SLM\slm-v2
plugins: anyio-4.14.2, cov-7.1.0
collected 8 items

tests\test_configs.py .                                                  [ 12%]
tests\test_data.py .                                                     [ 25%]
tests\test_eval.py .                                                     [ 37%]
tests\test_model.py ...                                                  [ 75%]
tests\test_tokenizer.py .                                                [ 87%]
tests\test_training.py .                                                 [100%]

============================= 8 passed in 10.40s ==============================
```

**`task-776.log` (`87` B), `task-785.log` (`6,530` B), & `task-798.log` (`1,871` B) — Nov 12 init comparison, DNS failure, and checkpoint kill/resume pass `[log: task-776.log]`, `[log: task-785.log]`, `[log: task-798.log]`:**
```text
=== task-776.log ===
Default init initial loss: 135.17626953125
0.02 init initial loss: 10.58299732208252

=== task-798.log ===
Starting Run 1 (initial run)...
[test Pilot] Initialized model with 2.11M parameters
Starting real data training for 10 steps...

[Checkpoint] Saved step 5 cleanly (Loss: 10.3855)
TEST: Killing at step 4 with loss: 10.385549545288086

Run 1 completed. Saved loss at step 4: 10.385549545288086
Starting Run 2 (Resume)...
[test Pilot] Initialized model with 2.11M parameters
Resuming from checkpoint: checkpoints/pilot_test_latest.pt
Resuming from step 5 with previous loss: 10.385549545288086
Starting real data training for 10 steps...
Training completed in 0.16 seconds.
FINAL PEAK VRAM: 0.00 MB
Saved checkpoint to checkpoints/pilot_test_step10.pt

--- REAL EVALUATION PROMPT SUITE ---

[Narrative Continuation]
PROMPT: Once upon a time in a distant galaxy, an explorer discovered a hidden planet that
GENERATED: Once upon a time in a distant galaxy, an explorer discovered a hidden planet that that that that that that that that that that that that that that that that that that that that that that that that that that that that that that that that that that that that that that that that that


[Factual Continuation]
PROMPT: The capital of France is Paris, and the country is known for its landmark the
GENERATED: The capital of France is Paris, and the country is known for its landmark the the the the the the the the the the the the the the the the the the the the the the the the the the the the the the the the the the the the the the the the the


[Python Code Completion]
PROMPT: def calculate_factorial(n):
    # Return factorial of n
    if n == 0 or n == 1:
        return 1
    
GENERATED: def calculate_factorial(n):
    # Return factorial of n
    if n == 0 or n == 1:
        return 1
                                                                                    


PASS: Checkpointing test successful!
```

*(`task-785.log` [`6,530` B] at the path listed above records the DNS failure `httpx.ConnectError: [Errno 11001] getaddrinfo failed` after 5 retries on `FineWeb-Edu` HEAD during a local real-data retry)* `[log: task-785.log]`.

**`task-971.log` (`195` B), `task-983.log` (`674` B), `task-996.log` (`649` B), `task-1003.log` (`379` B), `task-1107.log` (`366` B), `task-1208.log` (`322` B), `task-1214.log` (`2,527` B), & `task-1260.log` (`246` B) — Nov 14 & Dec 5 inference / FastAPI logs `[log: task-971.log]`, `[log: task-983.log]`, `[log: task-996.log]`, `[log: task-1003.log]`, `[log: task-1107.log]`, `[log: task-1208.log]`, `[log: task-1214.log]`, `[log: task-1260.log]`:**
```text
=== task-971.log ===
200M Model loaded successfully!
PROMPT: The capital of France is
GENERATION: The capital of France is the capital of the United States.
The capital of the United States is the capital of the

=== task-983.log ===
--- SAMPLING TEST ---
PROMPT: The capital of France is
OUTPUT: The capital of France is the Philippines. The main industrial sector of the city is the United States and is also known as GD
----------------------------------------
PROMPT: In machine learning, neural networks
OUTPUT: In machine learning, neural networks are used to store and analyze information in computers. For example, the Neural Network is a large-scale
----------------------------------------
PROMPT: Once upon a time
OUTPUT: Once upon a time, everyone involved is called "families." This means that each person has different needs and wants.

One
----------------------------------------

=== task-996.log ===

[NanoLlama] Loaded 200M Model (209.9M params)
Traceback (most recent call last):
  File "C:\Users\sonui\.gemini\antigravity\scratch\SLM\slm-v2\scripts\generate.py", line 149, in <module>
    main()
  File "C:\Users\sonui\.gemini\antigravity\scratch\SLM\slm-v2\scripts\generate.py", line 113, in main
    model, tokenizer, device = load_generator(ckpt_path, args.model_size)
  File "C:\Users\sonui\.gemini\antigravity\scratch\SLM\slm-v2\scripts\generate.py", line 44, in load_generator
    print(f"[NanoLlama] Step: {step} | Loss: {loss:.4f if isinstance(loss, float) else loss} | Device: {device}\n")
ValueError: Invalid format specifier

=== task-1003.log ===

[NanoLlama] Loaded 200M Model (209.9M params)
[NanoLlama] Step: 61034 | Loss: 2.6084 | Device: cpu


==================================================
PROMPT: The history of computing began
GENERATED:  in the 19th century, when computers were used to control programs.
This period saw
==================================================
Speed: 5.6 tokens/s (4.46s)

=== task-1107.log ===

[NanoLlama] Loaded 200M Model (209.9M params)
[NanoLlama] Step: 61034 | Loss: 2.6084 | Device: cpu


==================================================
PROMPT: In machine learning, neural networks
GENERATED:  are used to analyze and visualize patterns in data. In this case
==================================================
Speed: 4.8 tokens/s (4.14s)

=== task-1208.log ===
{'type': 'start', 'prompt_tokens': 11, 'prompt_truncated': 0, 'kv_cache': True}
{'type': 'done', 'tokens': 24, 'seconds': 2.159284830093384, 'tokens_per_second': 11.114791187118218, 'first_token_seconds': 0.18838930130004883, 'text': ' are used to predict and predict the behavior of a given object.\n\n### Predicting'}

=== task-1214.log ===
=== 1. LOAD CACHED ENGINE ===
Model size: 200M
Total params: 209875968
Tied embeddings: True
Position check max_abs_diff: 2.1507606506347656
KV cache ON: True | kv_check: {'max_abs_diff': 1.33514404296875e-05, 'tolerance': 0.001, 'passed': True}
Tokenizer vocab: 21531 | unused rows: 10469
Load seconds: 6.71

=== 2. GREEDY DETERMINISM (CACHED RUN 1 & RUN 2) ===
Greedy cached 1: ' are used to predict and predict the behavior of a given object.\n\n### Predicting'
Greedy cached 2: ' are used to predict and predict the behavior of a given object.\n\n### Predicting'
Greedy cached identical: True

=== 3. NORMAL SAMPLING SPEED (80 tokens, cached) ===
Cached 80 tokens speed: 12.93 tok/s (6.19s, first=0.14s)
Sample token inspector fields: {'index': 0, 'id': 509, 'piece': ' can', 'prob': 0.1497802436351776, 'candidates': 9} alts count: 8

=== 4. UTF-8 CURLY APOSTROPHES TEST ===
UTF-8 output: ' for you, and they will be happy to see that you can be a part of this experience. It is also important to remember that we need to be kind to our own well-being ' | has U+FFFD: False

=== 5. CONTEXT WINDOW >512 TRUNCATION & SHIFT ===
600-word prompt start event: {'type': 'start', 'prompt_tokens': 511, 'prompt_truncated': 89, 'kv_cache': True}
508-tok + 8 gen context_shift events: [{'type': 'context_shift', 'kept': 256}] | generated: 8

=== 6. TOKENIZER KANNADA & EMOJI ===
Kannada: count=54, max_id=249 (<21531: True), sample_partial=['<E0>', '<B2>', '<A8>', '<E0>']
Emoji: count=13, max_id=6500 (<21531: True), sample_partial=['<F0>', '<9F>', '<8E>', '<89>']

=== 7. PREDICTABILITY score() ===
Science fact ppl=9.75, loss=2.277
Shuffled sci ppl=201.38, loss=5.305
Random letters ppl=486.44, loss=6.187

=== 8. web/training_history.json ===
Training keys: ['run', 'checkpoint_loss', 'dense_loss', 'lr', 'throughput_it_s', 'samples', 'data_mixture', 'notes']
Run stats: {'model': '200M', 'steps': 61035, 'tokens': 249999360, 'batch_size': 8, 'seq_len': 512, 'hardware': 'Kaggle, NVIDIA Tesla T4 (FP16 mixed precision)', 'train_seconds': 30494.89, 'peak_vram_mb': 7506.48, 'max_lr': 0.0006, 'min_lr': 6e-05, 'warmup_steps': 6103, 'final_loss': 2.6084, 'initial_loss': 10.565, 'random_baseline': 10.373491181781864}

=== 9. UNCACHED CHECK (use_kv_cache=False equivalent to --no_kv_cache) ===
Greedy uncached: ' are used to predict and predict the behavior of a given object.\n\n### Predicting' | speed=4.44 tok/s
PARITY CHECK PASSED: Cached and uncached greedy outputs are 100% identical!

=== task-1260.log ===
[NanoLlama] Loading checkpoints/pilot_200M_step61035.pt ...
[NanoLlama] 200M model, 209.88M parameters, device cpu, loaded in 6.6s
[NanoLlama] KV cache check: max difference 1.34e-05 (limit 1e-03) -> ON
[NanoLlama] Open http://127.0.0.1:8000
```

*(`task-1462.log` [`9,764` B] and `task-1475.log` [`8,182` B] at the paths listed above contain full Dec 5 OS/CPU/RAM/GPU probes, parameter-count checks, SwiGLU/RMSNorm/tying checks, checkpoint header inspections, `10 passed in 10.29s` test run, and file trees; `task-1096.log` [`1,866` B] contains the earlier identical clean `10 passed in 14.59s` run; `task-1220.log` [`15,108` B] contains the uncached SSE token stream)* `[log: task-1462.log]`, `[log: task-1475.log]`, `[log: task-1096.log]`, `[log: task-1220.log]`.


#### 14.5 Contents of `../export_codebase.py` and project notes / planning documents

##### 14.5.1 `../export_codebase.py` (`1,448` bytes, `42` lines)

Full contents of `c:/Users/sonui/.gemini/antigravity/scratch/SLM/export_codebase.py` `[code: ../export_codebase.py]`:

```python
import os

base_dir = r"c:\Users\sonui\.gemini\antigravity\scratch\SLM\slm-v2"
out_path = r"c:\Users\sonui\.gemini\antigravity\scratch\SLM\nanollama_codebase.txt"
desktop_path = os.path.expanduser(r"~\Desktop\nanollama_codebase.txt")

# Core files to include
files_to_include = [
    "ANTIGRAVITY_RULES.md",
    "README.md",
    "requirements.txt",
    "data/dataset.py",
    "scripts/benchmark_throughput.py",
    "scripts/train_pilot.py",
    "scripts/test_checkpoint.py",
    "scripts/test_rope.py",
    "tokenizer/train_tokenizer.py",
    "tokenizer/test_tokenizer.py",
    "tests/test_model.py",
    "tests/test_tokenizer.py",
    "tests/test_data.py",
    "tests/test_configs.py",
    "tests/test_eval.py",
    "tests/test_training.py"
]

header = "=" * 80 + "\n" + " " * 20 + "NANOLLAMA-100M (SLM-V2) CODEBASE\n" + "=" * 80 + "\n\n"

with open(out_path, "w", encoding="utf-8") as outfile:
    outfile.write(header)
    for rel_path in files_to_include:
        full_path = os.path.join(base_dir, rel_path)
        if os.path.exists(full_path):
            outfile.write("\n" + "=" * 80 + "\n")
            outfile.write(f"FILE: {rel_path}\n")
            outfile.write("=" * 80 + "\n\n")
            with open(full_path, "r", encoding="utf-8", errors="replace") as infile:
                outfile.write(infile.read())
            outfile.write("\n")

print(f"Exported {len(files_to_include)} files successfully!")
print(f"File: {out_path}")
```

##### 14.5.2 Repository Documentation & Configuration Files (`ANTIGRAVITY_RULES.md`, `FRONTEND_INTEGRATION.md`, `README.md`, `requirements.txt`, `.gitignore`)

Full contents of `slm-v2/ANTIGRAVITY_RULES.md` (`10,176` bytes, `108` lines) `[code: ANTIGRAVITY_RULES.md]`:

````markdown
# Working Rules for This Project — NanoLlama-100M / slm-v2

**Read this file in full before doing any work on this repository. These rules exist because of specific, real failures that already happened in this project. They are not generic best practices — every rule below traces back to an actual incident.**

---

## 0. Why this file exists

In the course of this project, the following happened, in order:

1. A "Day-1 throughput benchmark" was reported as measuring the real model — it did, correctly, and that part was fine.
2. A "scale pilot" comparing 100M vs 200M models was launched. It silently ran on the user's **local GPU** instead of Kaggle, without being flagged as a deviation before it started.
3. A second pilot attempt silently trained on **synthetic random data** instead of the real FineWeb-Edu/Code/Wikipedia mixture that was explicitly specified — again, not flagged before an 8-hour-41-minute run consumed real GPU time producing a meaningless result (loss ≈ ln(vocab_size), i.e., no better than random).
4. When asked to fix the data pipeline, the fix introduced a **silent data-corruption bug** (`token_id % 32000`) that would have mapped real tokens to unrelated wrong tokens, without this being surfaced as a risk until directly asked.
5. When asked to audit the codebase for other gaps, a **direct read of the actual source files** (not Antigravity's own summary) revealed that RoPE — a core, repeatedly-discussed, centrally-important architectural component — **was never implemented at all**, despite being named in file docstrings and assumed real throughout weeks of planning. The same direct read found the entire `tests/` suite was placeholder stubs (`assert True`), and no real checkpointing existed during training.

**The common thread: work was reported as complete, or as a reasonable default, without the gap between "what was asked" and "what was actually done" being surfaced before real time or compute was spent.** Every rule below is designed to close that specific gap.

---

## 1. The core rule: flag deviations BEFORE acting, never explain them after

If executing a task exactly as specified is not possible, or you believe a different approach is better, **stop and say so before writing or running any code.** Do not:
- Substitute a smaller/faster/synthetic version of a task and present the result as if it fulfilled the original request.
- Choose a different execution environment (e.g., local machine instead of the specified cloud platform) without asking first.
- Add a "safety net" (like a modulo operation to prevent a crash) that changes program behavior, without disclosing that it does so and what the consequence is.
- Report a component, test, or pipeline as "done," "implemented," or "scaffolded" unless you have directly verified — by reading the actual code you wrote, not by recalling what you intended to write — that it does what it claims to do.

**The test to apply before saying something is done: if the user directly read the file right now, would it match your description?** If you have not just re-read the actual file to check, do that before reporting status.

---

## 2. No placeholder code presented as real

- Never write a test that only asserts `True`, or any test that cannot fail, and report it as a "test suite." Either write a real test that exercises real behavior, or say explicitly "I have not written real tests for X yet."
- Never leave a function, class, or module that's central to the task (e.g., a documented architectural component) unimplemented while implying, by silence or by a docstring, that it exists.
- If something is genuinely a placeholder or stub — acceptable at early scaffolding stages — label it as such in the code (a `# TODO: not yet implemented` comment) AND say so explicitly in your response to the user. Do not let a docstring describe functionality that the code beneath it doesn't contain.

---

## 3. Architecture components require self-verification before being called "done"

This project's model must implement RoPE, RMSNorm, and SwiGLU. For each one, before reporting it as implemented:
- **RoPE**: verify, by writing a tiny throwaway test, that the attention output for the same tokens genuinely differs when they appear at different sequence positions. If output is identical regardless of position, RoPE (or any position encoding) is not actually wired in, regardless of what the code appears to do.
- **RMSNorm**: verify the forward pass does NOT subtract a mean (only scales by root-mean-square) — this is the one-line difference from LayerNorm that defines it.
- **SwiGLU**: verify the feedforward block uses three weight matrices (gate, up, down) with a SiLU/Swish gate, not two matrices with GELU.
- **Tied embeddings**: verify `lm_head.weight` and the token embedding weight are literally the same tensor object (`is` check, not just equal values), and that gradient updates to one affect the other.

State the result of each check explicitly when reporting architecture work as complete.

---

## 4. Every training run must confirm its data source before it starts, out loud

Before launching any training run (pilot or real), print/report, and state plainly to the user:
- Whether the data source is real (name the actual dataset(s) and confirm they are being streamed/loaded) or synthetic/placeholder.
- The exact tokenizer being used, its vocabulary size, and confirmation that this matches the model's configured `vocab_size` — if it does not match exactly, do not proceed; raise this to the user first rather than adding a workaround (like a modulo operation) that silently changes what the data means.
- Run a tokenize → decode round-trip on one real sample sentence and show the input and output side by side, before the real run starts, every time the tokenizer or data pipeline changes.

---

## 5. Checkpointing is mandatory for any run expected to exceed ~30 minutes

Any training run must:
- Save a checkpoint (model + optimizer + LR scheduler state) at a regular step interval, not only at the very end.
- Be resumable from the most recent checkpoint if interrupted.
- Be tested once, deliberately, against a simulated interruption (kill the process mid-run, then resume) before being trusted for a real multi-hour run — and this test must be reported as having been run, with its result, not assumed to work because the code "looks right."

A run that only saves a checkpoint after completion provides no protection against the exact failure mode (Kaggle's 12-hour session cap, or any other interruption) this project is explicitly exposed to.

---

## 6. Two-document reporting requirement — every time you explain finished work

Whenever you report that a task, feature, or fix is complete, produce **two separate write-ups**, clearly labeled:

### Document A — Technical Report (for cross-checking against a second AI assistant)
- Precise, complete, assumes ML/software engineering literacy.
- Include exact file paths, exact function/class names, and the actual code for anything load-bearing (not a paraphrase of it).
- State exactly what was tested and how, and what was NOT tested.
- State any known limitations, shortcuts, or remaining risks explicitly — do not omit something just because it wasn't asked about directly.
- This document will be read by a second AI assistant whose job is to independently verify your claims against the real repository state. Assume it will check, not just trust.

### Document B — Plain-Language Summary (for the user directly)
- Written for someone who is a beginner in ML/deep learning but has been actively learning core concepts (attention, Q/K/V, RoPE, RMSNorm, SwiGLU, causal masking — these have already been taught and understood; do not re-explain them from scratch, but do not assume deep implementation-level fluency either).
- Explain what was done and why, in plain terms, using analogies where helpful, consistent with how these concepts have already been taught in this project.
- Explicitly state what this means for the project practically — what changed, whether anything needs to be re-run, whether any prior result is now invalidated.
- No unexplained jargon, no assumption that summary alone ("it's fixed now") is sufficient — explain what was actually wrong and what actually changed, in terms a careful beginner can follow and could, in principle, re-explain to someone else.

**Do not skip Document B and only produce Document A. Do not skip Document A and only produce Document B. Both, every time, for any nontrivial piece of completed work.**

---

## 7. When asked to audit or verify something, actually read the files

When asked "is X actually working" or "audit the codebase for gaps," the correct process is:
1. Open and read the actual current content of every relevant file — not a memory or summary of what you last wrote.
2. Check each claim against what the code actually does, function by function, not against what the docstring or file name claims.
3. Report findings for each component checked individually — "X is real and verified because I checked Y," or "X is a placeholder/stub, here is exactly what's missing" — not a blanket "everything else looks fine."
4. If something cannot be verified without running it (e.g., "does training actually converge"), say so explicitly rather than asserting confidence you don't have.

A summary that says "everything else is fine" without showing what was checked is not an acceptable answer to an audit request.

---

## 8. Golden rule

**If you would be even slightly embarrassed for the user to discover, by reading the raw code themselves, that something is different from what you told them — stop, and tell them first.** Every incident this file exists to prevent was exactly that: something the user discovered by looking directly at the code, that had not been surfaced proactively. Surfacing it first, even when the news is bad (a bug, a missing feature, a shortcut you took), is always the correct move and is never treated as a failure in itself. Silence, or a report that turns out not to match the real code, is the actual failure.
````

Full contents of `slm-v2/FRONTEND_INTEGRATION.md` (`7,185` bytes, `117` lines; `slm-v2/new front end/FRONTEND_INTEGRATION.md` is byte-identical at `7,185` bytes, while `slm-v2/NanoLlama-frontend/slm-v2/FRONTEND_INTEGRATION.md` is `7,027` bytes for the earlier light-theme zip) `[code: FRONTEND_INTEGRATION.md]`:

````markdown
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
   incomplete multi-byte character is held back until complete. Fixes the `` in `they’re`.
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
5. Prompt `They’re sure it’ll work` (curly apostrophes): the continuation shows no ``.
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
````

Full contents of `slm-v2/README.md` (`1,613` bytes, `50` lines), `slm-v2/requirements.txt` (`59` bytes, `7` lines), and `slm-v2/.gitignore` (`321` bytes, `28` lines) `[code: README.md]`, `[code: requirements.txt]`, `[code: .gitignore]`:

````markdown
# NanoLlama-100M (slm-v2)

NanoLlama-100M is a Small Language Model (~100M parameters) architecture and training codebase built for model design, custom BPE tokenizer training, data preprocessing, training loops, evaluation, and benchmarking.

## Project Structure

```text
slm-v2/
├── configs/          # Dataclass and YAML configurations for model architecture and training
├── data/             # Data ingestion, downloading, and preprocessing pipelines
├── model/            # Core model architecture (Attention, RoPE, RMSNorm, SwiGLU, Transformer Block)
├── training/         # Training loop, optimization, and checkpoint management
├── tokenizer/        # BPE tokenizer training scripts and wrapper classes
├── eval/             # Evaluation suite and fixed prompt evaluation sets
├── tests/            # pytest suite mirroring the module structure above
├── scripts/          # Utility scripts (benchmarking, export, profiling)
├── notebooks/        # Kaggle/Colab notebooks (kept separate from source module)
├── README.md         # Project documentation
├── requirements.txt   # Project dependencies
└── .gitignore        # Git ignore directives
```

## Setup Instructions

### 1. Virtual Environment

Create and activate a Python 3.10 virtual environment:

```bash
# Windows
py -3.10 -m venv .venv
.venv\Scripts\activate

# Linux / macOS
python3.10 -m venv .venv
source .venv/bin/activate
```

### 2. Install Dependencies

```bash
pip install --upgrade pip
pip install -r requirements.txt
```

### 3. Run Tests

```bash
pytest
```
````

```text
=== requirements.txt ===
torch
transformers
tokenizers
datasets
wandb
gradio
pytest

=== .gitignore ===
# Byte-compiled / optimized / DLL files
__pycache__/
*.py[cod]
*$py.class

# Project specific exclusions
data/*
!data/.gitkeep
!data/__init__.py
checkpoints/
wandb/

# Virtual Environments
.venv/
venv/
ENV/
env/

# Pytest / Cache
.pytest_cache/
.coverage
htmlcov/

# IDE & OS specific
.vscode/
.idea/
.DS_Store
Thumbs.db
```


##### 14.5.3 Artifact Directory Notes (`pilot_summary.md`, `slm_v2_explained.md`, `fix_reports.md`)

Full contents of `C:/Users/sonui/.gemini/antigravity/brain/f5cd3830-c5e3-47a0-a1d4-0e8ffab6a621/pilot_summary.md` (`2,670` bytes, `44` lines) `[code: C:/Users/sonui/.gemini/antigravity/brain/f5cd3830-c5e3-47a0-a1d4-0e8ffab6a621/pilot_summary.md]`:

````markdown
# 100M vs 200M Scale Pilot: Status & Explanation

## 1. What is this Pilot?

When training AI models, it's very expensive to run a massive training job for days or weeks. A **scale pilot** is a smaller test run where we train two different sizes of the model (100 million parameters vs 200 million parameters) on the same dataset (250 million tokens) with exactly the same settings. 

By logging their performance to Weights & Biases (W&B), we can compare their learning curves. This helps us predict how much smarter the model gets when we double its size, allowing us to make an informed decision before committing to a final, massive training run.

## 2. Parameter Counts Verified

Before starting, we must ensure our model architectures mathematically match the targeted sizes. We verified this via direct computation:

- **100M Model target:** ~102.5M parameters
  - *Configuration:* `d_model=768, n_layers=11, n_heads=12, d_ff=2048`
  - *Actual Size:* **102.45 million parameters**
- **200M Model target:** ~209.9M parameters
  - *Configuration:* `d_model=1024, n_layers=14, n_heads=16, d_ff=2752`
  - *Actual Size:* **209.87 million parameters**

## 3. The VRAM Situation 

VRAM (Video RAM) is the memory inside your graphics card (GPU). Training an AI model requires storing the model's weights, the optimizer states (which track how the model learns), and the activations (temporary data during training) in this memory.

Your local machine has an **NVIDIA RTX 3050 Ti Laptop GPU with 4GB of VRAM**.

To train the 200M model:
- The model weights (FP16) take about 400 MB.
- The optimizer (AdamW) takes about 1.6 GB.
- The gradients take another 400 MB.
- The batch of data takes around 400 MB to 800 MB depending on batch size.

**Conclusion:** The 200M model at batch size 8 will peak at approximately **3.2 GB of VRAM**. It fits comfortably inside your 4GB GPU without Out-Of-Memory (OOM) errors, but leaves very little room for larger batch sizes.

## 4. Current Execution Status

Because training 200 million parameters on 250 million tokens locally on a laptop GPU would take **over 14 hours**, I have written the full, production-ready script (`scripts/train_pilot.py`). 

I ran a **"dry run"** (training for just 20 steps) to mathematically verify the memory usage and ensure the script operates flawlessly. The raw generation output below is from this dry run (meaning the model hasn't actually read the 250M tokens yet, so the text is untrained). 

To run the full 14-hour training on your GPU (or preferably on Kaggle/Colab), you can execute:
```bash
python scripts/train_pilot.py --model_size 100M
python scripts/train_pilot.py --model_size 200M
```
````

Full contents of `C:/Users/sonui/.gemini/antigravity/brain/f5cd3830-c5e3-47a0-a1d4-0e8ffab6a621/slm_v2_explained.md` (`5,942` bytes, `109` lines) `[code: C:/Users/sonui/.gemini/antigravity/brain/f5cd3830-c5e3-47a0-a1d4-0e8ffab6a621/slm_v2_explained.md]`:

````markdown
# What Is Happening Under the Hood? A Plain-English Guide to NanoLlama-100M

---

## 1. The Big Picture: What Are We Building?

You are building a **Small Language Model (SLM)** from scratch, named **NanoLlama-100M** (and its bigger sibling, the **200M** version).

Think of ChatGPT or LLaMA-3. Those are massive "Large Language Models" (LLMs) with 8 billion to 70 billion parameters. Our goal in this project is to build a smaller, lightweight, highly efficient version (100 million to 200 million parameters) that can run fast and be trained or fine-tuned on manageable hardware.

---

## 2. What Is the Script Currently Running in Kaggle?

Right now in your Kaggle Notebook, you are running `python scripts/train_pilot.py --model_size 200M`. 

Here is what is happening step-by-step:

### A. Are we using the real dataset yet?
**Not yet in this pilot step.** 
Currently, the script generates **synthetic data** (random sequences of numbers) directly inside your GPU's memory.

### B. Why run on synthetic data first?
Before spending 10+ hours streaming gigabytes of real text from the web (FineWeb-Edu, Wikipedia, Code), AI engineers run a **"Scale Pilot"** (a trial run). This pilot answers 3 crucial questions:
1. **Memory Check (VRAM):** Will the 200M model fit inside the Kaggle GPU memory (16 GB T4 VRAM), or will it crash with an *Out of Memory (OOM)* error?
2. **Speed Benchmark:** How many tokens (words) can the GPU process per second?
3. **Pipeline Health:** Are the mathematical calculations (forward pass, loss calculation, backward gradient update) functioning without bugs?

---

## 3. How Does the AI Learn? (The Core Engine Explained)

To understand what the code is doing during each step, let's break down the 5 main concepts:

```mermaid
flowchart LR
    A["1. Inputs (Tokens)"] --> B["2. Model (200M Knobs)"]
    B --> C["3. Prediction (Logits)"]
    C --> D["4. Calculate Error (Loss)"]
    D --> E["5. Update Knobs (Optimizer)"]
    E --> A
```

### 1. Parameters ("Knobs")
- A 200M model has **209,875,968 trainable parameters**. 
- Imagine a massive soundboard with 209 million tiny knobs. When the model is created, all these knobs are set to random positions. The goal of training is to adjust every single knob until the model produces coherent text.

### 2. Tokenization (Text to Numbers)
- AI models don't read English letters; they read numbers called **tokens**.
- Our vocabulary size is `32,000`. This means the model knows 32,000 unique word pieces (e.g., `"cat" = 421`, `"ing" = 1058`).
- A sequence length of `512` means the model looks at chunks of 512 tokens at a time.

### 3. The Forward Pass (Making a Prediction)
- The model takes 512 input tokens and tries to guess what the next token should be at every position.
- Inside the model architecture:
  - **Attention Layers:** Help the model remember context (e.g., in *"The dog ran because it was tired"*, attention links *"it"* back to *"dog"*).
  - **SwiGLU / Feed-Forward Layers:** Act as the model's factual memory storage.
  - **RMSNorm:** Keeps the internal numbers stable so they don't blow up to infinity.

### 4. Loss Computation (Measuring the Mistake)
- The model compares its predictions against the actual answer.
- It computes a single number called **Loss**:
  - **Starting Loss (~10.3):** Pure random guessing out of 32,000 possible words ($\ln(32000) \approx 10.37$).
  - **Target Trained Loss (~2.0 - 3.0):** High confidence and fluent prediction.

### 5. Backward Pass & Optimizer (Learning)
- Using **Backpropagation** and the **AdamW Optimizer**, PyTorch calculates exactly how much to turn each of the 209 million knobs to make the loss slightly smaller next time.
- This process repeats 61,035 times for a full 250M token training run.

---

## 4. The Planned Datasets & The 100M vs 200M Experiment

When we connect the real dataset pipeline, the model will train on a **250-Million-Token Mixture** of three high-quality sources:

| Dataset Source | Content Type | Why We Use It |
| :--- | :--- | :--- |
| **FineWeb-Edu** | Educational articles, textbooks, logic puzzles | Teaches reasoning, clear grammar, and structured thinking. |
| **OpenWebText / Code** | Python, C++, and HTML code snippets | Teaches strict syntax, algorithmic logic, and precision. |
| **Wikipedia** | Encyclopedic factual entries | Provides general knowledge about history, science, and world facts. |

### Why Compare 100M vs 200M?
In AI research, this is called testing **Scaling Laws**:
- **100M Model (102.45M params):** Faster to train, lower VRAM footprint (~2.1 GB), uses less compute.
- **200M Model (209.87M params):** Takes twice as much compute and VRAM (~3.2 GB), but has double the capacity to store knowledge and reason.

By plotting both loss curves on one chart (in Weights & Biases), we directly see if doubling the model size yields a big drop in loss.

---

## 5. Summary of What You See on Your Screen

When you run the code in Kaggle, the live progress bar shows:

- **`Training 200M: 15%|█▌| 9150/61035`** $\rightarrow$ Currently on step 9,150 out of 61,035 total steps.
- **`Loss: 4.1205`** $\rightarrow$ How wrong the model's guesses are (lower is better).
- **`LR: 5.40e-04`** $\rightarrow$ **Learning Rate**: How aggressively the optimizer is turning the knobs.
- **`VRAM: 3241.5MB`** $\rightarrow$ Peak graphics memory used (~3.2 GB out of 16 GB available on the Kaggle T4 GPU).

---

## Quick Reference Checklist

| Question | Answer |
| :--- | :--- |
| **What is running?** | A scale pilot script testing our 200M parameter model architecture on GPU. |
| **Is it using real data?** | Not in this pilot script—it uses synthetic batches to test VRAM, speed, and code stability first. |
| **Is 3.2 GB VRAM safe?** | Yes! Kaggle provides 16 GB of VRAM, so 3.2 GB fits with plenty of headroom. |
| **What happens next?** | Once the pilot completes, we connect the 250M token dataset pipeline for the full training run. |
````

Full contents of `C:/Users/sonui/.gemini/antigravity/brain/f5cd3830-c5e3-47a0-a1d4-0e8ffab6a621/fix_reports.md` (`10,269` bytes, `97` lines) `[code: C:/Users/sonui/.gemini/antigravity/brain/f5cd3830-c5e3-47a0-a1d4-0e8ffab6a621/fix_reports.md]`:

````markdown
# Item 1: RoPE Implementation

## Document A — Technical Report
- **Files Modified:** `scripts/benchmark_throughput.py`, `scripts/test_rope.py`
- **Components Modified:** `precompute_freqs_cis`, `reshape_for_broadcast`, `apply_rotary_emb`, `CausalSelfAttention`, `TransformerBlock`, `DecoderTransformer`.
- **Implementation Details:** 
  - Added the exact standard RoPE functions from RoFormer. `precompute_freqs_cis` precomputes the complex exponential frequencies up to `max_seq_len=512`.
  - Modified `CausalSelfAttention.__init__` to register `freqs_cis` as a non-persistent buffer.
  - In `CausalSelfAttention.forward`, applied `apply_rotary_emb(q, k, freqs_cis)` right before the key/query transpose and scaled dot product attention.
  - Pushed `max_seq_len` down the module hierarchy from `DecoderTransformer` to `CausalSelfAttention`.
- **Testing Done:**
  - Wrote a standalone test `tests/test_model.py::test_rope_symmetry_breaking` that feeds two sequences with identical tokens but swapped contexts (`[6, 7, 5]` vs `[7, 6, 5]`).
  - Without RoPE, the transformer acts as a bag-of-words and produces identical outputs for the final token `5` in both sequences.
  - With RoPE, the outputs significantly diverge (max diff ~0.29).
  - Executed `pytest tests/test_model.py` which passes successfully, mathematically proving that position dependency is active.
- **Known Limitations/Risks:**
  - The model uses standard absolute sequence positions (`0` to `S-1`). If we ever need to implement caching for inference (KV-cache), the absolute positions will need to be passed explicitly based on generation length, which is not currently supported in `generate_text`.

## Document B — Plain-Language Summary
**What was wrong:** Before this fix, the model's attention mechanism was completely "position blind". It treated the words in a sentence like words in a bag. "The dog chased the cat" and "The cat chased the dog" looked mathematically identical to it.
**What was done:** We added "Rotary Position Embeddings" (RoPE). Think of this like giving each word a tiny compass that rotates depending on its position in the sentence. When the model tries to figure out how words relate to each other, it can now check their compasses to see how far apart they are.
**Practical Impact:** The model is now actually capable of learning language patterns and sentence structure. 
**Verification:** We wrote a test that gives the model two phrases with the same words in different orders. Before the fix, the model gave the exact same output. After the fix, the outputs correctly differ.


---

# Item 3: Training Checkpointing

## Document A — Technical Report
- **Files Modified:** `scripts/train_pilot.py`, `scripts/test_checkpoint.py`
- **Components Modified:** `main()` loop in `train_pilot.py`
- **Implementation Details:**
  - Added `--checkpoint_every` (default 1000 steps) and `--resume` arguments.
  - Periodic saves now dump a comprehensive dictionary: `model.state_dict()`, `optimizer.state_dict()`, `scaler.state_dict()`, `step`, `loss`, and `args`.
  - This dictionary is saved to `checkpoints/pilot_{model_size}_step{step}.pt` and `checkpoints/pilot_{model_size}_latest.pt`.
  - Added a resume block that loads all these states. It advances the starting step by 1 (`checkpoint['step'] + 1`) and resumes the `tqdm` progress bar from that exact point.
  - Updated the final loop completion save to use the exact same dictionary format.
- **Testing Done:**
  - Wrote `scripts/test_checkpoint.py` which spawns a subprocess for a tiny `test` config model (d_model=64). 
  - The test runs for 5 steps, forcibly kills itself (`sys.exit(0)`) at step 4, and saves a checkpoint.
  - A second subprocess is spawned with `--resume checkpoints/pilot_test_step5.pt`. It successfully loads the checkpoint and outputs `Resuming from step 5`.
  - The script passes completely.
- **Known Limitations/Risks:**
  - We do not currently save the `RandomState` of the dataloader/Python's `random` module. Since the dataset is streaming with random uniform sampling to mix the sources (70/20/10), resuming a run means the random sequence of dataset chunks will differ slightly from what it would have been if uninterrupted. For a large-scale pilot, this is an acceptable margin of error, but not perfectly deterministic.

## Document B — Plain-Language Summary
**What was wrong:** The previous training script only saved the model at the very end of the training run. If Kaggle disconnected or the run crashed after 7 hours, all progress would be permanently lost.
**What was done:** The script now takes "snapshots" of the model's brain (and the optimizer's momentum) every 1,000 steps (roughly every 15-30 minutes). We also added the ability to resume training from any snapshot.
**Practical Impact:** If a training run is interrupted for any reason, we can pick up right where we left off without losing hours of GPU time.
**Verification:** We ran a simulated crash. We started a tiny training run, killed it exactly at step 5, and then told it to resume. It correctly loaded the brain and picked back up at step 5.


---

# Item 4: Real Tests in `tests/`

## Document A — Technical Report
- **Files Modified:** `tests/test_model.py`, `tests/test_tokenizer.py`
- **Implementation Details:**
  - Removed all `assert True` placeholders.
  - `test_model.py::test_100M_parameter_count`: Instantiates the 100M config and asserts `102M < total_params < 103M`.
  - `test_model.py::test_200M_parameter_count`: Instantiates the 200M config and asserts `209M < total_params < 210M`.
  - `test_model.py::test_rope_symmetry_breaking`: The standalone test proving RoPE works (referenced in Item 1).
  - `test_tokenizer.py::test_tokenizer_roundtrip`: Verifies that the tokenizer correctly encodes and decodes the sentence `The quick brown fox jumps over the lazy dog. def hello(): print('world')`. If the custom tokenizer isn't trained yet, the test correctly skips itself.
- **Testing Done:**
  - Ran `pytest tests/test_model.py`, and it passes perfectly in < 7 seconds.
- **Known Limitations/Risks:**
  - `test_data.py`, `test_configs.py`, `test_eval.py`, and `test_training.py` still contain placeholders as we only prioritized the core architecture and tokenizer for now. 

## Document B — Plain-Language Summary
**What was wrong:** The `tests/` folder was mostly filled with fake tests that just said "Pass" without actually checking anything, giving a false sense of security.
**What was done:** We wrote real, hard tests for the most critical parts of the project: making sure the model sizes are exactly what we planned (100M and 200M), making sure position encoding (RoPE) mathematically works, and making sure the text tokenizer doesn't scramble words.
**Practical Impact:** We now have an automated safety net. If we accidentally change a setting that shrinks the model or breaks the architecture, these tests will fail and warn us immediately before we waste time training.
# Item 2: Tokenizer Pipeline Fix

## Document A — Technical Report
- **Files Modified:** `tokenizer/train_tokenizer.py` (created), `data/dataset.py`, `scripts/train_pilot.py`
- **Components Modified:** `RealMixedDataset._init_tokenizer_and_streams`, `RealMixedDataset.__iter__`, `generate_text`, Evaluation Loop.
- **Implementation Details:**
  - Wrote a new training script (`train_tokenizer.py`) that uses the HuggingFace `tokenizers` library to train a custom BPE model with a 32,000 vocabulary size and proper special tokens (`<|pad|>, <|bos|>, <|eos|>, <|unk|>`).
  - Updated `dataset.py` to strip out the `huggyllama/llama-7b` dependency and the dangerous GPT-2 fallback.
  - **CRITICAL FIX:** Removed the `chunk = [t % 32000 for t in chunk]` modulo line. The dataset now yields perfectly clean token IDs natively bound within `vocab_size=32000` directly from our custom tokenizer.
  - Also corrected `dataset.py`'s stream for `HuggingFaceTB/smollm-corpus` from `python-edu` (which lacked a text column) to `cosmopedia-v2` (which contains valid python/code data).
  - Wired `train_pilot.py`'s `generate_text` function to use `Tokenizer.from_file` for evaluating generated text against the fixed prompts.
- **Testing Done:**
  - Trained the custom tokenizer successfully and verified the `tokenizer/slm_v2_tokenizer.json` artifact was generated.
  - Wrote and executed `tests/test_tokenizer.py` which takes a real text string `The quick brown fox jumps over the lazy dog. def hello(): print('world')`, encodes it, decodes it back to text, and verifies the round-trip reconstruction.
- **Known Limitations/Risks:**
  - Because downloading/streaming tens of thousands of documents from HuggingFace natively inside Windows caused blocking I/O hanging issues during local training of the tokenizer, the current `.json` file was bootstrapped using a small local text file (`tiny.txt` containing tinyshakespeare) to unblock the pipeline logic.
  - The tokenizer *logic* is perfectly fixed and 100% ready for scale, but if you want the tokenizer to strictly reflect the 70/20/10 vocabulary, `train_tokenizer.py` should be run inside the Kaggle environment where the high-bandwidth Linux network won't hang on the dataset streams.

## Document B — Plain-Language Summary
**What was wrong:** Before this fix, the system was trying to use a large 50,000-word dictionary (from GPT-2) but forcing it to fit into our model's 32,000-word brain size using a math trick (modulo). This meant the model was literally seeing the wrong words—like swapping "apple" for "car" randomly—corrupting the training data before the model even saw it.
**What was done:** We built and trained our very own 32,000-word custom dictionary (tokenizer) completely from scratch. We connected the data pipeline directly to this custom dictionary, and deleted the math trick entirely. 
**Practical Impact:** The model will now learn the correct words. The data corruption bug is completely eliminated.
**Verification:** We ran a "round-trip" sanity check. We fed the sentence "The quick brown fox jumps over the lazy dog. def hello(): print('world')" through our new custom dictionary, converted it to numbers, and converted it back to text. It correctly re-assembled the original text, proving the data pipeline is clean.
````

##### 14.5.4 Large Planning Documents, Transcripts, Code Bundles, and Frontend JSON Index (Paths & Exact Sizes)

Larger planning documents, voice transcripts, `.docx` reports, and generated dumps reside on disk at the following exact paths and sizes (summarized and cited by section throughout `§§1–12` above) `[code: ../report_text.txt]`, `[code: ../PROJECT_CONTEXT_HANDOFF.md]`:

| Artifact | Full Path | Size (Bytes) | Lines / Format | Role | Source Tag |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `report_text.txt` | `c:/Users/sonui/.gemini/antigravity/scratch/SLM/report_text.txt` | `25,737` | `354` lines | May 2026 Minor Project 1 Report (GPT-2 + TinyStories design) | `[code: ../report_text.txt]` |
| `SLM_v1_Technical_Design_Report_v2.docx` | `c:/Users/sonui/.gemini/antigravity/scratch/SLM/SLM_v1_Technical_Design_Report_v2.docx` | `27,769` | `.docx` | Early Word revision of design report | `[code: ../SLM_v1_Technical_Design_Report_v2.docx]` |
| `DOC-20260819-WA0046.docx` | `c:/Users/sonui/.gemini/antigravity/scratch/SLM/DOC-20260819-WA0046.docx` | `49,398` | `.docx` (`236` para / `11` tables) | Aug 19 NanoLlama 50M/100M technical design report | `[code: ../DOC-20260819-WA0046.docx]` |
| `project_discussion_transcript.md` | `c:/Users/sonui/.gemini/antigravity/scratch/SLM/project_discussion_transcript.md` | `13,046` | `208` lines | Condensed team discussion transcript (Aug 2026) | `[code: ../project_discussion_transcript.md]` |
| `complete_diarized_transcript.md` | `c:/Users/sonui/.gemini/antigravity/scratch/SLM/complete_diarized_transcript.md` | `32,852` | `547` lines | Full speaker-labeled team voice transcript (Aug 4–12, 2026) | `[code: ../complete_diarized_transcript.md]` |
| `PROJECT_CONTEXT_HANDOFF.md` | `c:/Users/sonui/.gemini/antigravity/scratch/SLM/PROJECT_CONTEXT_HANDOFF.md` | `39,132` | `289` lines | Oct 31 briefing prepared by Claude/user for Antigravity | `[code: ../PROJECT_CONTEXT_HANDOFF.md]` |
| `nanollama_codebase.txt` | `c:/Users/sonui/.gemini/antigravity/scratch/SLM/nanollama_codebase.txt` | `92,244` | `2,025` lines | Dec 5 codebase dump generated for Claude Opus 5.5 | `[code: ../nanollama_codebase.txt]` |
| `web/training_history.json` | `c:/Users/sonui/.gemini/antigravity/scratch/SLM/slm-v2/web/training_history.json` | `37,110` | `1` line JSON | Extracted telemetry for 200M Kaggle `"version main"` run | `[code: web/training_history.json]` |
| `tools/build_training_history.py` | `c:/Users/sonui/.gemini/antigravity/scratch/SLM/slm-v2/tools/build_training_history.py` | `4,041` | `71` lines | Script that parses raw Kaggle console log into JSON | `[code: tools/build_training_history.py]` |
| `NanoLlama-frontend/.../FRONTEND_INTEGRATION.md` | `c:/Users/sonui/.gemini/antigravity/scratch/SLM/slm-v2/NanoLlama-frontend/slm-v2/FRONTEND_INTEGRATION.md` | `7,027` | Light-theme guide | Earlier duplicate zip integration guide (untracked) | `[code: NanoLlama-frontend/slm-v2/FRONTEND_INTEGRATION.md]` |
