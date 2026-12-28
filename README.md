# Z-Image Turbo + LoRA — Google Colab

Run Z-Image Turbo in ComfyUI with a GPU-enabled Google Colab runtime, using **temporary local storage only**. This is a standalone notebook project, not a fork of ComfyUI's core code and not the Dual Drive edition.

## Quick start

1. Open [Google Colab](https://colab.research.google.com/) and upload [Z_Image_Turbo_LoRA_Colab.ipynb](Z_Image_Turbo_LoRA_Colab.ipynb).
2. Select **Runtime → Change runtime type → GPU**. A notebook cannot allocate a GPU on its own.
3. Run cells 1–4 in order. Wait for each to finish.
4. Open the ComfyUI interface when available. Load [the LoRA workflow](workflows/z_image_turbo_lora.json) using the workflow menu or drag the JSON onto the canvas.
5. Change the prompt, size and LoRA settings, then click **Queue/Run**. Download the generated images before disconnecting.

If using a supported local ComfyUI installation instead of Colab, place the model files into the matching model directories below and load the same workflow JSON. The Colab notebook itself assumes Linux and the Colab runtime.

## Requirements

- GPU-enabled Colab runtime; a T4-class 16 GB or larger GPU is a reasonable starting point, not a guarantee of successful inference.
- Internet access to GitHub and Hugging Face.
- Approximately 21 GB for the downloaded models; allow **30 GB or more** of free disk space for models, packages, temporary files and output.
- ComfyUI and its Python dependencies are installed by Cell 1. No separate requirements installation is necessary for Colab.

The notebook does not require or mount Google Drive, ask for a Hugging Face token for the public files, or upload images automatically.

## Model files

Source: [Comfy-Org/z_image_turbo](https://huggingface.co/Comfy-Org/z_image_turbo/tree/main/split_files).

| Component | Relative ComfyUI path | Approximate size |
|---|---|---:|
| Diffusion model | models/diffusion_models/z_image_turbo_bf16.safetensors | 12.31 GB |
| Text encoder | models/text_encoders/qwen_3_4b.safetensors | 8.04 GB |
| VAE | models/vae/ae.safetensors | 0.34 GB |
| Distill patch LoRA | models/loras/z_image_turbo_distill_patch_lora_bf16.safetensors | 0.16 GB |
| **Total** | | **20.85 GB** |

Sizes are planning estimates, not checksums. Model weights are not included in this repository. Each public download is retried and checked for safetensors readability before being moved to its final path. This is not a cryptographic integrity check. An existing unreadable final file is left intact and reported so you can decide whether to remove it.

## Notebook sections

| Cell | Purpose |
|---|---|
| 1 | Check CUDA, clone/install ComfyUI and report the checkout commit |
| 2 | Check free disk space, reuse readable models, download missing models |
| 3 | Export the two embedded workflows and optionally download the LoRA graph |
| 4 | Start ComfyUI on an available port, wait for the local API and request an access method |
| 5 | Check the selected port and show recent server logs |
| 6 | Stop notebook-managed processes only when explicitly enabled |

## Workflow

```text
UNETLoader → LoraLoaderModelOnly → ModelSamplingAuraFlow ─┐
CLIPLoader → CLIPTextEncode → positive / zero-out negative ├→ KSampler
EmptySD3LatentImage ──────────────────────────────────────┘    │
                                                               ↓
VAELoader ───────────────────────────────────────────────→ VAEDecode → SaveImage
```

The included base workflow omits the LoRA loader. The single-LoRA workflow has an initial strength of 1.0 for the original notebook's distillation patch. It is not a generic style LoRA.

### Starting settings

| Parameter | Value |
|---|---|
| Seed | 1, fixed |
| Width × height | 768 × 768 |
| Batch | 1 |
| Steps | 8 |
| CFG | 1.0 |
| Sampler / scheduler | res_multistep / simple |
| Denoise | 1.0 |
| AuraFlow shift | 3.0 |

These are example starting values, not universal optimal settings. Try 512 × 512 if memory is limited. A fixed seed helps compare changes, but output can differ with model, settings, software or hardware changes.

### Use your own LoRA

1. Upload a compatible Z-Image Turbo LoRA into `/content/ComfyUI/models/loras/` using the Colab Files panel or another authorized transfer method.
2. Refresh ComfyUI's model list or restart the server if it does not appear.
3. Select the file in **Load LoRA (Model Only)** and follow its model card for strength and trigger words.
4. To use several compatible model-only LoRAs, chain loaders between UNETLoader and ModelSamplingAuraFlow. Each feeds its MODEL output into the next MODEL input. Use modest strengths initially and test one at a time. Compatibility varies.

## Storage and access

- Models: `/content/ComfyUI/models/`
- Generated images: `/content/ComfyUI/output/`
- Exported workflows: `/content/Z_Image_Turbo_Base.json` and `/content/Z_Image_Turbo_with_LoRA.json`
- Logs: `/content/comfyui.log` and, if enabled, `/content/cloudflared.log`

Colab VM files are temporary. A new runtime can erase these files. Save important outputs before disconnecting.

Cell 4 defaults to the Colab iframe. The optional Cloudflare Quick Tunnel is public and unauthenticated, and the URL may change; do not share it or use it with sensitive inputs or data. The notebook binds the backend to loopback. The proxy or tunnel can fail even when the local API returns HTTP 200. Use only access methods permitted by the runtime provider. Colab free-tier GPU allocation, runtime duration and interactive UI access are not guaranteed.

## Troubleshooting

| Symptom | Action |
|---|---|
| No GPU / CUDA unavailable | Choose a GPU runtime; reconnect, then run Cell 1. |
| No space left | Check local disk; free space or use a larger runtime. |
| Download failed | Reconnect if necessary; rerun Cell 2. Readable files are reused. |
| Existing model invalid | Verify the specific filename in the error; remove only the broken file if appropriate and rerun Cell 2. |
| UI does not open | Run Cell 5; inspect local API status and logs. If unavailable on Colab, use a supported local or hosted runtime. |
| Port already in use | Cell 4 chooses an available port automatically. |
| Tunnel URL not generated | Local ComfyUI remains active if it started successfully. Review the tunnel log, or use the Colab access mode if available. |
| CUDA out of memory | Reduce resolution and batch size, use a larger GPU or a compatible lower-memory model variant. |
| Missing or incompatible LoRA | Verify the path and architecture; refresh ComfyUI's model list. |
| Missing graph node / sampler | Check the current ComfyUI version and node support. |

## Repository layout

```text
Z-Image-Turbo-LoRA-Colab/
├── Z_Image_Turbo_LoRA_Colab.ipynb
├── README.md
├── THIRD_PARTY.md
├── .gitignore
├── workflows/
│   ├── z_image_turbo_base.json
│   └── z_image_turbo_lora.json
└── tests/
    └── validate.py
```

## Validation

Run from the project folder using Python 3:

```bash
python tests/validate.py
```

The offline checks validate clean notebook metadata, Python syntax, workflow link types and connections, embedded/exported workflow equality, and dynamic port selection. They do not install ComfyUI, download models, perform live GPU inference or verify proxy/tunnel access. The setup follows the user's supplied Colab notebook, but the cleaned version still needs a live end-to-end Colab test. ComfyUI and model downloads point to upstream versions rather than locked releases; Cell 1 prints the installed commit.

## GitHub upload

To keep this notebook separate from other ComfyUI projects, copy this project folder into your existing local repository. Run these commands **from the existing repository root**, not from inside the new project folder.

```bash
git status
git fetch origin
git branch -vv
git log --oneline --left-right HEAD...@{upstream}
```

Compare uncommitted changes and remote differences first. The last command requires a configured upstream. If the current branch is clean and is the intended starting point, create a separate feature branch (or switch to an existing appropriate branch):

```bash
git switch -c feature/z-image-turbo-colab
git add Z-Image-Turbo-LoRA-Colab/
git diff --cached --stat
git commit -m "Add documented Z-Image Turbo LoRA Colab studio"
git push -u origin feature/z-image-turbo-colab
```

Do not add model weights, logs, generated outputs or credentials. No history rewrite or force-push is needed. Review the branch before opening a pull request.

## Credits and licensing

See [THIRD_PARTY.md](THIRD_PARTY.md). This project is an independent setup and workflow, not an official ComfyUI or Z-Image release. No new license is asserted for the user's notebook; the repository owner should decide the applicable license for their own work.
