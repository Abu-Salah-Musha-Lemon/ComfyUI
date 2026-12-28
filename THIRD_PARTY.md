# Third-party components

This repository is a Colab integration, not the upstream model or ComfyUI implementation.

- [ComfyUI](https://github.com/comfyanonymous/ComfyUI): runtime and built-in nodes; installation follows its upstream requirements.
- [Comfy-Org Z-Image Turbo model repository](https://huggingface.co/Comfy-Org/z_image_turbo): model weights, encoder, VAE and optional patch LoRA are retrieved separately at runtime.
- [Z-Image](https://github.com/Tongyi-MAI/Z-Image): upstream model project.
- [Google Colab](https://colab.research.google.com/) and [Google Drive API](https://developers.google.com/workspace/drive/api/guides/about-sdk): execution and storage.
- [Cloudflared](https://github.com/cloudflare/cloudflared): optional tunnel executable.

Refer to each upstream project or model card for applicable licenses and usage conditions. No third-party model weights, service credentials or executables are distributed here. Use only LoRAs you are authorized to use. No new license is assigned to the repository owner's code in this package.
