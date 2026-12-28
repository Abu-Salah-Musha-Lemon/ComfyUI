# Z-Image Turbo · Dual Drive Studio

A Google Colab project that runs Z-Image Turbo BF16 in ComfyUI. Store the diffusion model, text encoder and LoRAs across two Google Drive folders, retrieve existing files automatically, and download missing official weights only when necessary.

## Highlights

- Dual Google Drive folder discovery by URL or ID, with local-only mode.
- Model resolution: **Drive 1 → Drive 2 → Colab cache → Hugging Face**.
- Custom LoRA discovery, transfer progress, retries, disk-space checks and safetensors validation.
- Optional persistent uploads, destination-owner verification, account quota checks and MD5 verification.
- Dynamic-port ComfyUI launcher, Colab iframe, optional public tunnel, health checks and server cleanup.
- A CPU-only owner downloader and two editable native-node sample workflows.

## Repository

| File | Purpose |
|---|---|
| `Z_Turbo_Dual_Drive_Studio.ipynb` | Main Colab notebook |
| `notebooks/Drive_Owner_Model_Downloader.ipynb` | One-time model provisioning with the storage account that owns the folder |
| `workflows/z_image_turbo_base.json` | Starter workflow with no LoRA dependency |
| `workflows/z_image_turbo_multi_lora.json` | Three configurable model-only LoRA slots |
| `requirements-colab.txt` | Optional helper dependencies (Colab normally provides these; ComfyUI installs its own requirements) |
| `tests/validate_repo.py` | Offline notebook, workflow and fallback checks |
| `.github/workflows/validate.yml` | GitHub Actions offline validation |
| `THIRD_PARTY.md` | Upstream projects and licensing notes |

## Quick start

1. Download the main notebook from this repository. Open [Google Colab](https://colab.research.google.com/) and use **File → Upload notebook**.
2. Select **Runtime → Change runtime type → GPU** (for example, T4 if available).
3. In **Configuration**, enter the folder URLs or IDs in `DRIVE_1` and `DRIVE_2`. Leave them blank and turn off `USE_DRIVE` for local-only mode.
4. Run the configuration, setup and model-resolution cells in order. Authorize a Google account that can read the configured folders.
5. If a required official file is missing from Drive, answer `y` to request storage or `n` for temporary Colab storage. The upload guard allows saving only into a folder owned by the authenticated account; otherwise the validated local copy is retained.
6. Export an example workflow from Cell 4 or use a JSON file in `workflows/`. Run the launcher and open the ComfyUI iframe. Import the JSON in ComfyUI and queue a prompt.
7. Run the inventory and health checks if generation fails. Stop servers only when finished.

The Colab UI may occasionally require reauthorization or have browser/proxy limitations. Cloudflare's optional quick tunnel is public and unauthenticated. Keep it disabled unless appropriate for your environment; never share its link, and never expose sensitive files. Neither the tunnel nor this notebook guarantees access or extends a Colab session. Follow the platform's usage terms.

## Storage layout

```text
Account A (Drive 1)                 Account B (Drive 2)
  z_image_turbo_bf16.safetensors      qwen_3_4b.safetensors
  ae.safetensors                     z_image_turbo_distill_patch_lora_bf16.safetensors
                                     loras/
                                       my_style.safetensors
                  \                 /
                    Colab runtime
                         |
                      ComfyUI
```

The model files can also be inside subdirectories. The loader searches both Drive folders recursively. Custom LoRA files should be in a `loras/` subfolder; for files directly inside a root, enter the exact comma-separated filenames in `CUSTOM_LORA_NAMES`. Case and spelling matter.

| File | Suggested storage | Approx. size (decimal GB) |
|---|---|---:|
| `z_image_turbo_bf16.safetensors` | Drive 1 | 12.31 |
| `ae.safetensors` | Drive 1 | 0.34 |
| `qwen_3_4b.safetensors` | Drive 2 | 8.04 |
| `z_image_turbo_distill_patch_lora_bf16.safetensors` (optional) | Drive 2 | 0.16 |
| **Total** | | **20.85** |

Allow additional storage for LoRAs, outputs, download staging, ComfyUI and dependencies. The full model set needs approximately 21 GB of local disk when loaded into a fresh runtime, even if stored across two Drives.

**Keep storage ownership separate:** Google Drive folder access is not the same as file ownership. To split quotas, use the owner downloader twice, once in a CPU runtime authorized as each storage account. Choose the corresponding profile and folder ID. The main execution account only needs read access to both folders. Do not make your folders public just to run the notebook. Files uploaded by the wrong account may need manual ownership transfer. The downloader does not delete or overwrite existing files.

## Workflows and LoRA setup

- **Base workflow:** start here to verify that the diffusion model, Qwen encoder and VAE load successfully.
- **Multi-LoRA workflow:** three chained model-only LoRA loaders default to the optional official LoRA filename with strength zero. Select compatible Z-Image Turbo LoRA files and set their strengths as desired. This example needs a valid filename in each dropdown, even when strength is zero. If the official LoRA is not installed, choose an installed compatible file or use the base workflow.
- Keep the original custom workflow if you already have one. No personal prompts or personal LoRA weights are bundled.
- Default starting settings: 768 × 768, 8 steps, CFG 1.0, shift 3, res_multistep/simple, seed 1 (fixed). Try 1024 × 1024 only when memory allows. Compare LoRAs with identical prompt, seed and sampling settings. Loading a safetensors header does not establish architecture compatibility or image quality.

## Troubleshooting

| Symptom | Fix |
|---|---|
| Drive 404 / permission denied | Share the folder with the execution account; check ID and authorization. |
| Wrong account quota | Use the CPU owner downloader with the destination owner's account. Check ownership before deleting any old file. |
| Files found in Drive but missing locally | Re-run configuration to refresh the catalog, then the resolution cell. Check local disk and transfer logs. |
| Custom LoRA missing | Place the exact file in a `loras/` folder or populate `CUSTOM_LORA_NAMES`. Refresh the UI after copying. |
| LoRA has no effect | Check loader warnings for unmatched keys, compare fixed-seed outputs and verify model-family compatibility. |
| GPU missing or out of memory | Select an available GPU, reduce resolution and batch size; runtime availability is not guaranteed. |
| Port already in use | Launch cell chooses an available port. Use the generated iframe/link; do not hardcode 8188. |
| Tunnel fails | The local server can still be healthy; check logs and use your supported access method. |
| Session reset | Reconnect and rerun. Drive weights persist but local cache, previews and unsaved outputs do not. |

For image retention, use Save Image. Optionally enable `MOUNT_FOR_OUTPUT` and set a writable mounted Drive path; that mount's ownership and quota apply.

## Validation

Run locally with Python 3.9+:

```bash
python tests/validate_repo.py
```

These checks validate JSON, compile code cells, check graph connection consistency, check clean notebooks and simulate model fallback logic. They do not download models, authenticate to Drive, run ComfyUI, or validate GPU image generation. Upstream ComfyUI and Colab dependencies may change over time.

## Publishing on GitHub

Create an empty repository, extract this package, then run these commands from its root:

```bash
git init
git add .
git commit -m "Initial Z-Image Turbo Dual Drive Studio release"
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/YOUR_REPOSITORY.git
git push -u origin main
```

Before pushing, clear notebook outputs and keep private folder links, OAuth credentials, generated images and large model weights out of the repository. The distributed notebooks contain blank Drive configuration fields for this reason. A license for your original repository code has not been selected; choose one if you intend to allow reuse. See [third-party notes](THIRD_PARTY.md).
