# ComfyUI — Audio Models (Colab Setup)

Two self-contained Google Colab notebooks for running ComfyUI with ACE-Step 1.5 (music generation) and Voice/TTS models. One is built for a GPU (T4) runtime, the other for a GPU-free (CPU-only) runtime.

## 📁 Files

| File | When to use |
|---|---|
| `ComfyUI_Colab_Setup_Audio_GPU.ipynb` | ✅ **Default choice.** Use this when Colab assigns you a free T4 GPU runtime. |
| `ComfyUI_Colab_Setup_Audio_CPU.ipynb` | Use when your GPU quota has run out, you just want to test the setup/workflow, or you're on a machine with no GPU at all. **Much slower** — not meant for real generation work. |

---

## 🗺️ Notebook Structure (same in both versions)

1. GPU / CPU check
2. Environment setup — clone ComfyUI, Google Drive integration, install dependencies
3. Install `requirements.txt`
4. Custom nodes & essential dependencies
5. **Audio Models** — create folders → ACE-Step (Music) Options 1–4 → check installed models → delete a model → Voice Models (TTS)
6. Workflows
7. Disk cleanup
8. **Launch + Cloudflare Tunnel** (runs in the background, non-blocking) + Status/Stop
9. Troubleshooting

---

## 🎵 ACE-Step 1.5 — What Each Option Gives You

Each Option cell downloads that option's required model files and does not depend on another Option cell. It does depend on the earlier Environment Setup and model-configuration cells, which define `WORKSPACE` and `_model_args`. Run those setup cells first, then run only the Option you want.

| Option | Diffusion Model | Size | Type |
|---|---|---|---|
| 1 — Turbo | `acestep_v1.5_turbo.safetensors` | ~4.46 GB | ✅ Recommended (free T4) |
| 2 — XL Turbo | `acestep_v1.5_xl_turbo_bf16.safetensors` | ~9.97 GB | ⚠️ 4B DiT, needs more VRAM |
| 3 — XL Base | `acestep_v1.5_xl_base_bf16.safetensors` | ~9.97 GB | ⚠️ 4B DiT, double CFG pass |
| 4 — XL SFT | `acestep_v1.5_xl_sft_bf16.safetensors` | ~9.97 GB | ⚠️ 4B DiT, double CFG pass |

### ⚠️ Text Encoder Rule (important)

- **Qwen 0.6B is always mandatory** — it's the base text encoder for every ACE-Step 1.5 model and can never be skipped. Every Option cell downloads it **automatically**.
- Alongside it, you also need a **second encoder** — pick with the dropdown:
  - **1.7B** — balanced, the default recommendation (used in Options 1, 3, 4)
  - **4B** — best quality, heaviest (default for Option 2, commonly paired with XL Turbo)
- 1.7B and 4B **cannot** be used together — pick one.
- **VAE** (`ace_1.5_vae.safetensors`, ~0.31 GB) is required by every Option and downloads automatically in each cell.

If a file is already on disk (e.g. VAE, or the same encoder from another Option), it gets skipped automatically — no redundant re-downloading.

### Which One to Pick

- **Free T4 GPU, everyday use:** Option 1 (Turbo) + 1.7B — safe, fast, no VRAM issues.
- **Want better quality, willing to risk OOM:** Option 2 (XL Turbo) — the lightest of the XL trio.
- **CPU-only runtime:** Stick to Option 1 only, avoid XL entirely (could take hours per generation).

---

## 🚀 Launch & Tunnel (Section 8)

- ComfyUI runs **in the background** (non-blocking) — after running the launch cell, you can still freely run other cells (model download/delete) while it's running.
- The Cloudflare Tunnel URL is found by polling a log file with a 60-second timeout. If startup fails, the cell reports the log path; inspect it with `!tail -n 40 /content/cloudflared.log` or `!tail -n 40 /content/comfyui.log`.
- After downloading/deleting a model, ComfyUI **doesn't need a restart** — just click the 🔄 refresh icon on the Loader node in the browser; the link stays the same.
- Section 8b has a **Status/Stop** cell — check whether it's running, or stop it.

---

## ⚠️ General Notes

- Colab's **free tier session is ephemeral** — everything is lost on disconnect unless saved to Google Drive. Mounting/symlinking the `models/` folder to Drive is a good habit to avoid re-downloading every session.
- The tunnel URL is **public** for the duration of the session — don't share it if you're working with anything private.
- Every model has its own **license** — check before commercial use.
- When trying a new combination for the first time, test with a short (15–20 second), low-step generation first before running a full song.

---

## 🛠️ Quick Troubleshooting

| Issue | Cause / Fix |
|---|---|
| “Run all” starts several large downloads | Expected: all enabled Option cells run. Run setup, then only the Option cell you need. |
| No deploy link appears | Run the Status cell in Section 8b and inspect the log paths printed by the launch cell. You can then retry the launch cell. |
| New model not showing in ComfyUI | Click the 🔄 refresh icon on the Loader node, or reload the page |
| OOM / CUDA out of memory | Switch from an XL model (Option 2/3/4) back to Option 1 (Turbo) |
