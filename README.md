# ComfyUI Ultimate Colab Setup

A collection of Google Colab notebooks for setting up [ComfyUI](https://github.com/comfyanonymous/ComfyUI) and downloading selected **image**, **video**, and **audio** models. Choose the notebook that matches the task and runtime you want.

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Abu-Salah-Musha-Lemon/ComfyUI/blob/develop/ComfyUI_Colab_Setup_v2.ipynb)
![License](https://img.shields.io/badge/license-varies%20by%20model-lightgrey)
![ComfyUI](https://img.shields.io/badge/ComfyUI-Compatible-blue)
![Platform](https://img.shields.io/badge/platform-Google%20Colab-orange)

---

## Table of Contents

- [Features](#features)
- [Badge Legend](#badge-legend)
- [Quick Start Guide](#quick-start-guide)
- [Notebook Structure](#notebook-structure)
- [Hardware Compatibility](#hardware-compatibility)
- [Image Models](#image-models)
- [Video Models](#video-models)
- [Audio Models](#audio-models)
- [Warnings & Known Limitations](#warnings--known-limitations)
- [Troubleshooting](#troubleshooting)
- [Disk Cleanup](#disk-cleanup)
- [Optional Features](#optional-features)
- [Credits & Licenses](#credits--licenses)

---

## Features

✅ One-click ComfyUI installation
✅ Google Drive integration (persist models across sessions)
✅ FLUX, SDXL, SD1.5, Pony, and ControlNet support
✅ WAN, LTX Video, Hunyuan Video, and Allegro integration
✅ Audio generation support (music + voice)
✅ Automatic dependency management
✅ Workflow guidance and built-in ComfyUI examples
✅ Beginner-friendly, form-based cell UI
✅ Model downloads can be selected from notebook cells — run only the models you need

---

## Badge Legend

| Badge | Meaning |
|---|---|
| ✅ **Stable** | Well-tested, actively maintained, reliable results |
| ⚠️ **Experimental** | Newer, less battle-tested, may need extra custom nodes, or has a shrinking community |
| 🔥 **Heavy Model** | Large VRAM/storage footprint — plan accordingly |
| 🆓 **Colab Free Friendly** | Realistically runs on a free-tier T4 (~15 GB VRAM) |

---

## Quick Start Guide

1. **Choose a notebook** from the list below for image, video, or audio work, and select its GPU or CPU version where available.
2. **Run setup cells in order.** Enable Google Drive persistence in the setup cell if you want models or outputs to survive a Colab reset.
3. **Install custom nodes only when needed** by the model or workflow you plan to use.
4. **Run the model download cells you need.** Some notebooks group several downloads in one cell; check before using “Run all.”
5. **Run the launch cell** to start ComfyUI. Notebooks that use Cloudflare print a temporary public URL; anyone with that link can access the instance.

> New to ComfyUI? Start with **SDXL** (image) and **ACE-Step** (audio) — both are ✅ Stable and 🆓 Colab Free Friendly, so you'll get working results on the free tier before committing disk space to heavier models.

---

## Available Notebooks

The repository contains separate notebooks rather than one notebook with every setup path:

- `ComfyUI_Colab_Setup_v2.ipynb` — general setup with image, video, and audio model sections.
- `ComfyUI_Colab_Setup_Image.ipynb` and `ComfyUI_Colab_Setup_Video.ipynb` — focused image and video setups.
- `ComfyUI_Colab_Setup_Audio.ipynb` — general audio setup.
- `Audio/ComfyUI_Colab_Setup_Audio_GPU.ipynb` and `Audio/ComfyUI_Colab_Setup_Audio_CPU.ipynb` — ACE-Step and voice/TTS setup for GPU and CPU runtimes.
- `Audio/ComfyUI_ACE_Step_1.5_Turbo_EN.ipynb` and `Audio/ComfyUI_ACE_Step_1.5_Turbo_Only.ipynb` — focused ACE-Step workflows.

Follow the section order shown inside the notebook you choose. The available cells and model options differ between notebooks.

---

## Hardware Compatibility

| GPU | VRAM | Recommended Models | Notes |
|---|---|---|---|
| **Colab Free (T4)** | ~15 GB | SDXL, SD1.5, Pony, Flux Schnell FP8, ACE-Step, WAN 2.2 (5B) | Reliable tier for images + audio + lightweight video. Avoid Hunyuan Video and full-precision LTX-2.3. |
| **Colab Pro (L4)** | ~24 GB | SDXL, Flux, ControlNet stacks, WAN 2.2 (14B GGUF/FP8), LTX-2.3 (FP8) | Comfortable headroom for most single-model video workflows. |
| **A100 (40/80 GB)** | 40–80 GB | HunyuanVideo (full), LTX-2.3 (BF16), WAN 2.2 (14B FP16), multi-model pipelines | Production-tier; can keep multiple large models loaded simultaneously. |
| **Local NVIDIA GPU (8–12 GB)** | 8–12 GB | SD1.5, Pony (fp16), LTX-Video (2B distilled), AnimateDiff | Use `--lowvram` launch flags; expect slower generation. |
| **Local NVIDIA GPU (16–24 GB)** | 16–24 GB | SDXL, Flux, WAN 2.2, most ControlNets, HunyuanVideo 1.5 (quantized) | Sweet spot for serious local generation across all three modalities. |

---

## Image Models

| Model | Badge | VRAM | Storage | Best Use Cases | Recommended GPU |
|---|---|---|---|---|---|
| **FLUX (Schnell FP8)** | ✅🆓 | ~8–12 GB | ~11 GB | Fast few-step generation — posters, mockups, thumbnails | T4 or better |
| **SDXL Base 1.0** | ✅🆓 | ~8–10 GB | ~6.5 GB | General-purpose high-res images; foundation for most LoRAs/ControlNets | T4 or better |
| **SD 1.5** | ✅🆓 | ~4–6 GB | ~2–4 GB | Lightweight generation, broadest community LoRA/embedding ecosystem | Any CUDA GPU |
| **Pony Diffusion V6 XL** | ✅🆓 | ~6–8 GB | ~6.9 GB | SDXL fine-tune popular in anime/illustration/furry communities; supports both SFW and mature content depending on prompting | T4 or better |
| **ControlNet (SD1.5 / SDXL)** | ✅🆓 | +1–3 GB on top of base checkpoint | ~700 MB–1.5 GB per model | Structural control — pose, depth, canny, sketch-to-image, inpainting | Same tier as base checkpoint |
| **LoRA** | ✅🆓 | Negligible add-on | 50–500 MB each | Style/character fine-tuning, contrast fixes, offset-noise corrections | Same tier as base checkpoint |
| **Upscalers (ESRGAN)** | ✅🆓 | ~2–4 GB | 65 MB each | Post-generation resolution/detail enhancement | Any CUDA GPU |

---

## Video Models

| Model | Badge | VRAM | Storage | Best Use Cases | Recommended GPU |
|---|---|---|---|---|---|
| **WAN 2.2 (5B TI2V)** | ✅🆓 | ~10–12 GB | ~11 GB | Reliable text/image-to-video on limited hardware; Apache 2.0 (commercial-safe) | T4 or better |
| **WAN 2.2 (14B, GGUF/FP8)** | ✅ | ~16–24 GB (quantized) / 54–65 GB (FP16) | 14–30 GB depending on quant | Best quality/VRAM balance among the "premium" video models | L4 / RTX 4090 or better |
| **LTX Video 2.3 (GGUF)** | ⚠️🔥 | ~11–16 GB (Q3–Q4 quant) | ~11–13 GB | Native synchronized audio+video in one pass; fastest premium video model | L4 / RTX 4090 recommended; tight on T4 |
| **LTX Video 2.3 (FP8/BF16)** | 🔥 | 16–32 GB | 16–42 GB | Full-quality audio+video generation, production use | A100 / RTX 4090+ |
| **Hunyuan Video 1.5** | ⚠️🔥 | ~24 GB (official), reports of 14 GB+ with aggressive quantization | ~15–20 GB | Most cinematic aesthetic — rich color, real bokeh, strong motion consistency | L4 / A100 recommended |
| **Hunyuan Video (original 13B)** | 🔥 | 24–80 GB depending on precision | ~26–47 GB | Highest fidelity/motion realism when hardware is not a constraint | A100 / H100 |
| **Allegro** | ⚠️ | ~12–24 GB | ~12–15 GB (diffusers format, multi-folder) | Short (6s) text-to-video clips; simpler pipeline, but less actively developed than WAN/LTX/Hunyuan in 2026 | RTX 3060 12GB or better |

---

## Audio Models

| Model | Badge | VRAM | Storage | Best Use Cases | Recommended GPU |
|---|---|---|---|---|---|
| **ACE-Step 1.5 (Music)** | ✅🆓 | ~6–10 GB | ~13.7 GB | Fast full-song generation from text/lyrics prompts | T4 or better |
| **Music Models (general)** | ✅🆓 | Varies (ACE-Step is the primary supported model in this notebook) | Varies | Instrumental/song generation, backing tracks | T4 or better |
| **Voice Models (TTS)** | ⚠️ | ~2–6 GB | Varies by engine | Text-to-speech narration, voiceovers — typically installed via a dedicated custom node (e.g. an F5-TTS or Kokoro ComfyUI node) rather than a single checkpoint download | Any CUDA GPU |

---

## Warnings & Known Limitations

> ⚠️ **Colab Free limitations**
> Free-tier sessions disconnect after periods of inactivity and have a hard usage-time ceiling per day. Large downloads (10 GB+) can eat a meaningful chunk of your session just transferring data — download only the models you plan to use in that session.

> ⚠️ **Google Drive storage usage**
> Enabling `USE_GOOGLE_DRIVE = True` persists models across sessions but consumes your Drive quota. A full multi-model setup (image + video + audio) can easily exceed 100 GB. Check your remaining Drive space before downloading heavy models.

> ⚠️ **Runtime disconnection**
> Colab's local disk is ephemeral — anything not saved to Drive is lost on disconnect/recycle, including downloaded models. Re-run the relevant download cells after a fresh runtime unless Drive persistence is enabled.

> ⚠️ **Large model downloads**
> Video models (WAN, LTX, Hunyuan, Allegro) range from 10–47 GB. Verify free disk space with the Disk Cleanup section before starting, and prefer quantized (FP8/GGUF) variants on free-tier hardware.

---

## Troubleshooting

### CUDA Out of Memory
- Switch to a quantized (FP8/GGUF) variant of the model instead of BF16/FP16.
- Reduce resolution, frame count, or batch size before increasing precision.
- Add ComfyUI launch flags: `--lowvram` or `--novram` for severely constrained GPUs.
- Close/unload unused models between generations (ComfyUI Manager → "Free model and node cache").

### Missing Custom Nodes
- Open **ComfyUI Manager → Install Missing Custom Nodes** after loading a workflow with red-highlighted nodes.
- For GGUF-format models specifically, confirm `ComfyUI-GGUF` (by city96) is installed.
- Restart ComfyUI after installing any new custom node.

### Google Drive Mount Issues
- Re-run the Drive mount cell — Colab occasionally needs a second authorization prompt.
- If mounting hangs, disconnect and reconnect the runtime, then retry.
- Confirm you're signed into the correct Google account if models appear "missing" after mounting.

### Model Download Failures
- Re-run the download cell. The shared downloader writes to a temporary `.part` file, validates the result, and removes a failed temporary file; a retry starts the download again.
- Check the Hugging Face repo hasn't renamed/moved the file (repos are occasionally reorganized).
- Gated repos (some Civitai/HF models) may require an API token — see that model's cell notes.

### Dependency Conflicts
- Restart the Colab runtime after installing new custom node requirements (Python package changes often need a fresh kernel).
- Run the Essential Dependencies cell again if a node's `pip install` step was interrupted.
- If two custom nodes pin conflicting package versions, prioritize the more actively maintained node and check its GitHub issues for known fixes.

---

## Disk Cleanup

Run the disk usage check cell periodically (`!df -h` / directory size breakdown) to see what's consuming space. Remove models you're no longer actively using with `rm` before downloading new large models — Colab's local disk is limited regardless of Drive integration.

---

## Optional Features

- **Google Drive persistence** — keep models across sessions (`USE_GOOGLE_DRIVE = True`)
- **Cloudflare tunnel launch** — get a shareable public URL for your ComfyUI instance
- **Workflow guidance** — use ComfyUI's built-in examples and the workflow notes in the relevant notebook
- **Per-model toggle cells** — enable/disable individual files instead of running a giant block

---

## Credits & Licenses

This notebook downloads third-party open-weight models; **each model retains its own license** (Apache 2.0, CreativeML OpenRAIL, custom research licenses, etc.). Review the license on each model's Hugging Face/Civitai page before commercial use. This notebook itself is provided as-is for educational and personal-use setup automation.

Model sources include: Stability AI, Black Forest Labs (FLUX), Tencent (Hunyuan Video), Alibaba (WAN), Lightricks (LTX Video), RhymesAI (Allegro), ACE-Step, Comfy-Org, and the broader open-source ComfyUI community.
