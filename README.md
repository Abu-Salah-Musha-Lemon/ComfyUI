<div align="center">

# Z-Image Turbo · Dual Drive Studio

**Run Z-Image Turbo BF16 with ComfyUI on Google Colab, using flexible model storage across Google Drive and Hugging Face.**

[![Google Colab](https://img.shields.io/badge/Open%20in-Google%20Colab-F9AB00?style=for-the-badge&logo=googlecolab&logoColor=white)](https://colab.research.google.com/)
[![Python](https://img.shields.io/badge/Python-3.9%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![ComfyUI](https://img.shields.io/badge/UI-ComfyUI-222222?style=for-the-badge)](https://github.com/comfyanonymous/ComfyUI)
[![Hugging Face](https://img.shields.io/badge/Models-Hugging%20Face-FFD21E?style=for-the-badge&logo=huggingface&logoColor=black)](https://huggingface.co/)

</div>

---

## Overview

**Z-Image Turbo Dual Drive Studio** is a Google Colab notebook that sets up ComfyUI for Z-Image Turbo BF16 image generation. It is designed to make large model files easier to manage by supporting two Google Drive folders, Hugging Face downloads, and local session storage.

The notebook checks available files, validates reusable copies, and downloads only the files that are missing or invalid. You can also add custom LoRAs from Google Drive, direct HTTPS links, or local uploads without restarting ComfyUI.

## Features

- **Flexible model sources:** Choose Hugging Face first, Drive first, Hugging Face only, or Drive only.
- **Dual Google Drive support:** Configure two folders using their URLs or folder IDs.
- **Local-only mode:** Run without Google Drive.
- **Smart file handling:** Reuse valid local files and download only missing files.
- **File validation:** Includes safetensors header validation, MD5 checks for Drive copies, retries, and disk-space checks.
- **Custom LoRA support:** Load LoRAs from Drive, direct HTTPS links, or local uploads.
- **Live ComfyUI session:** Launch ComfyUI with a dynamically selected port.
- **Optional public tunnel:** Expose the ComfyUI interface when remote access is needed.
- **Session diagnostics:** Health checks, log scanning, per-file download timing, and server cleanup.
- **Starter workflows:** Includes a base workflow and a multi-LoRA workflow.

## Project Structure

```text
.
├── Z_Turbo_Dual_Drive_Studio.ipynb
├── notebooks/
│   ├── Drive_Owner_Model_Downloader.ipynb
│   ├── Drive_1_Model_Downloader.ipynb
│   └── Drive_2_Model_Downloader.ipynb
├── workflows/
│   ├── z_image_turbo_base.json
│   └── z_image_turbo_multi_lora.json
├── tests/
│   └── validate_repo.py
├── .github/
│   └── workflows/
│       └── validate.yml
├── requirements-colab.txt
├── THIRD_PARTY.md
└── README.md
```

| File or directory | Description |
|---|---|
| `Z_Turbo_Dual_Drive_Studio.ipynb` | Main Google Colab notebook |
| `notebooks/` | Optional Drive provisioning notebooks |
| `workflows/` | Starter ComfyUI workflows |
| `tests/validate_repo.py` | Offline repository validation |
| `.github/workflows/validate.yml` | Automated validation on pushes and pull requests |
| `requirements-colab.txt` | Optional helper dependencies |
| `THIRD_PARTY.md` | Upstream projects and licensing notes |

## Requirements

- A Google account for Google Colab and, optionally, Google Drive.
- A Colab GPU runtime. **T4 or better is recommended.**
- Access to the configured Drive folders if Drive storage is enabled.
- Enough runtime disk space for the model files, temporary downloads, LoRAs, and generated outputs.

The standard model set requires approximately **21 GB** of local runtime storage, before additional LoRAs and outputs.

## Quick Start

1. Download `Z_Turbo_Dual_Drive_Studio.ipynb` from this repository.
2. Open [Google Colab](https://colab.research.google.com/) and select **File → Upload notebook**.
3. Select **Runtime → Change runtime type → GPU** and choose an available GPU runtime.
4. In **Cell 1**, configure `DRIVE_1` and `DRIVE_2` with your Google Drive folder URLs or IDs. For local-only mode, leave them blank or disable `USE_DRIVE`.
5. Select the official model source using `OFFICIAL_SOURCE`.
6. Run the setup and model-resolution cells in order.
7. Review the file timing table to confirm where each model file was obtained.
8. Run **Cell 5** to launch ComfyUI.
9. Open the Colab preview and import a workflow from the `workflows/` directory.
10. Enter a prompt in ComfyUI and queue the workflow to generate an image.

### Useful notebook cells

| Cell | Purpose |
|---|---|
| 1 | Configuration and Google Drive detection |
| 2 | GPU check and ComfyUI installation |
| 3 | Resolve, validate, and download model files |
| 4 | Optionally export a starter workflow |
| 5 | Launch ComfyUI |
| 6 | Restart only the public tunnel |
| 7 | Add a LoRA without restarting ComfyUI |
| 8 | Run health checks and inspect logs |
| 9 | Stop ComfyUI and tunnel processes |

## Official Model Sources

The `OFFICIAL_SOURCE` setting controls how the notebook obtains the four official model files.

| Setting | Behaviour |
|---|---|
| `Hugging Face first` | Try Hugging Face first, then Google Drive |
| `Drive first` | Search Drive 1 and Drive 2 first, then try Hugging Face |
| `Hugging Face only` | Use Hugging Face; do not fall back to Drive |
| `Drive only` | Use Google Drive; fail if the required file is unavailable |

A valid copy already present in the current Colab session is reused before another source is checked.

## Model Storage

The two Drive folders can belong to different Google accounts. The notebook searches both folders recursively, so model files may also be stored in subfolders.

| Model file | Suggested location | Approx. size |
|---|---|---:|
| `z_image_turbo_bf16.safetensors` | Drive 1 | 12.31 GB |
| `ae.safetensors` | Drive 1 | 0.34 GB |
| `qwen_3_4b.safetensors` | Drive 2 | 8.04 GB |
| `z_image_turbo_distill_patch_lora_bf16.safetensors` | Drive 2 (optional) | 0.16 GB |
| **Total** | | **20.85 GB** |

### Drive permissions and quota

- The Google account signed in to the notebook must have permission to read the configured folders.
- Uploads use the storage quota of the account performing the upload, not necessarily the folder owner.
- The main notebook account only needs read access if the model files have already been provisioned.
- Use the owner downloader notebooks when you need to provision files under separate storage accounts.
- Do not make your Drive folders public just to use this notebook.

## Custom LoRA Support

Custom LoRAs are resolved in this order: **Google Drive → current Colab session → direct HTTPS link**.

You can provide LoRAs in the following ways:

1. **Drive subfolder:** Place the `.safetensors` file in a folder named `loras/` inside either configured Drive folder.
2. **Drive root:** Add the exact, case-sensitive filename to `CUSTOM_LORA_NAMES`.
3. **Direct link:** Add an HTTPS link to a `.safetensors` file in `LORA_LINKS`.
4. **Upload later:** Run Cell 7 and choose Drive, Direct link, or Upload from this computer.

For direct links, the notebook checks the safetensors header but does not verify a checksum. Only use links from sources you trust. If a download URL does not contain a filename, provide one using `NAME_FOR_LINK`.

## Included Workflows

### Base workflow

Use `workflows/z_image_turbo_base.json` to verify that the diffusion model, text encoder, and VAE load correctly. It does not require a custom LoRA.

### Multi-LoRA workflow

Use `workflows/z_image_turbo_multi_lora.json` to test up to three chained model-only LoRA loaders.

- Each LoRA dropdown must contain a valid installed filename, even when its strength is `0.0`.
- Use LoRAs compatible with the Z-Image Turbo model family.
- If the official LoRA is not installed, select another installed compatible LoRA or use the base workflow.

**Default workflow settings:** 768 × 768 resolution, 8 steps, CFG 1.0, shift 3, `res_multistep`/`simple` sampling, and a fixed seed of 1. Increase resolution only when the available GPU memory permits it.

For meaningful comparisons, keep the prompt, seed, and sampling settings unchanged while changing LoRA settings.

## Troubleshooting

| Problem | Suggested action |
|---|---|
| Drive returns 404 or permission denied | Check the folder ID, Google account, and sharing permissions. |
| Upload quota error | Use an account with available storage or the owner downloader notebook. |
| A Drive file is not detected | Rerun Cell 1 to refresh the listing, then rerun Cell 3. |
| A newly added LoRA is missing | Run Cell 7 to rescan Drive or add the exact filename/link. |
| LoRA appears to have no effect | Check Cell 8 logs for `lora key not loaded`; verify model compatibility. |
| Public link is unavailable | Run Cell 6 to restart the tunnel. The previous tunnel URL will no longer work. |
| GPU out-of-memory error | Reduce image dimensions and check available GPU memory. |
| Colab session resets | Reconnect and run the notebook again from the beginning. Drive files persist, but runtime-local files and unsaved outputs do not. |

## Security Notes

> **Public tunnel warning:** The optional public tunnel does not provide authentication. Anyone who obtains its URL may be able to access the running ComfyUI session and use its GPU resources.

Keep `PUBLIC_TUNNEL` disabled unless remote access is necessary. Do not publish or share the tunnel URL, and stop the tunnel when it is no longer needed.

Also:
- Keep private Drive folder IDs and credentials out of committed notebooks.
- Do not commit model weights, generated images, or other large private files.
- Check the source of third-party model and LoRA downloads before using them.
- Follow Google Colab's usage terms and the relevant model licences.

## Validation

Run the repository's offline checks locally with Python 3.9 or later:

```bash
python tests/validate_repo.py
```

These checks cover notebook structure, workflow graphs, and fallback logic. They do not download model weights, authenticate with Google Drive, launch ComfyUI, or generate images. A real Colab GPU run is still required to validate the complete workflow.

## Credits and Licensing

This project relies on upstream projects and model assets, including ComfyUI, Z-Image Turbo, Hugging Face, and safetensors. Refer to [`THIRD_PARTY.md`](THIRD_PARTY.md) for upstream references and licensing notes.

No licence for the original project code is specified here. Unless a licence is added, the code should not be assumed to be available for unrestricted reuse.

---

<div align="center">

**Z-Image Turbo · Dual Drive Studio**

*Configure once. Reuse your models. Generate with ComfyUI.*

</div>

---

## 👤 Author & Credits

<div align="center">

### Abu Salah Musha Lemon

**Web Developer · Graphic Designer · Content Creator**

[![GitHub](https://img.shields.io/badge/GitHub-Abu--Salah--Musha--Lemon-181717?style=for-the-badge&logo=github&logoColor=white)](https://github.com/Abu-Salah-Musha-Lemon)
[![Portfolio](https://img.shields.io/badge/Portfolio-Website-4B32C3?style=for-the-badge&logo=googlechrome&logoColor=white)](https://abu-salah-musha-lemon.github.io/Personal-Portfolio/)
[![Facebook](https://img.shields.io/badge/asmnews24-1877F2?style=for-the-badge&logo=facebook&logoColor=white)](https://facebook.com/AbuSalahMushaLemon)

</div>

### 🙏 Acknowledgements

This notebook builds on top of the incredible open-source work by:

- **[comfyanonymous](https://github.com/comfyanonymous/ComfyUI)** — creator of ComfyUI
- **[ltdrdata](https://github.com/ltdrdata/ComfyUI-Manager)** — ComfyUI-Manager
- **[Comfy-Org](https://huggingface.co/Comfy-Org)**, **Stability AI**, **Black Forest Labs (Flux)**, and **Alibaba Tongyi Lab (Z-Image)** — for releasing the open model weights referenced in this notebook
- **[Cloudflare](https://github.com/cloudflare/cloudflared)** — `cloudflared` for the free public tunnel

### 📄 License

This notebook (the setup script itself) is shared freely for personal and educational use. Each downloaded model retains **its own original license** — review the license on its Hugging Face / Civitai model card before redistributing outputs commercially.

### 💬 Feedback / Issues

Found a bug in a download link, a missing model, or want a new section added (a new checkpoint family, a different tunnel provider, etc.)? Reach out via the links above.

<div align="center">

*Last updated:31 December 2026*

</div>
