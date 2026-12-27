# ComfyUI + Flux + SDXL Model Collection (Colab Free 2026)

The commands below are shell commands for a ComfyUI instance at `/content/ComfyUI`. In a Colab code cell, prefix each command with `!`. Check available disk space before downloading large models. The main setup notebooks also provide model download cells backed by `configs/models.json`.

## Flux Schnell FP8

-   Size: \~11 GB
-   Best for: Thumbnail, poster, Facebook post, book cover, UI mockup
-   Speed: Fast
-   Quality: Excellent

``` bash
wget --tries=3 --timeout=60 -O /content/ComfyUI/models/checkpoints/flux-schnell-fp8.safetensors "https://huggingface.co/Comfy-Org/flux1-schnell/resolve/main/flux1-schnell-fp8.safetensors"
```

## Flux Dev FP8

-   Size: \~17--24 GB
-   Best for: Cinematic images, ultra-realistic portraits

``` bash
wget --tries=3 --timeout=60 -O /content/ComfyUI/models/checkpoints/flux-dev-fp8.safetensors "https://huggingface.co/Comfy-Org/flux1-dev/resolve/main/flux1-dev-fp8.safetensors"
```

## SDXL Base

-   Size: \~6.5 GB
-   Best for: LoRA and ControlNet

``` bash
wget --tries=3 --timeout=60 -O /content/ComfyUI/models/checkpoints/sdxl-base.safetensors "https://huggingface.co/stabilityai/stable-diffusion-xl-base-1.0/resolve/main/sd_xl_base_1.0.safetensors"
```

## SDXL Refiner

``` bash
wget --tries=3 --timeout=60 -O /content/ComfyUI/models/checkpoints/sdxl-refiner.safetensors "https://huggingface.co/stabilityai/stable-diffusion-xl-refiner-1.0/resolve/main/sd_xl_refiner_1.0.safetensors"
```

## RealVisXL

``` bash
wget --tries=3 --timeout=60 -O /content/ComfyUI/models/checkpoints/realvisxl.safetensors "https://huggingface.co/SG161222/RealVisXL_V5.0/resolve/main/RealVisXL_V5.0.safetensors"
```

## Juggernaut XL

``` bash
wget --tries=3 --timeout=60 -O /content/ComfyUI/models/checkpoints/juggernautxl.safetensors "https://huggingface.co/RunDiffusion/Juggernaut-XL-v9/resolve/main/Juggernaut-XL_v9_RunDiffusionPhoto_v2.safetensors"
```

## DreamShaper XL

``` bash
wget --tries=3 --timeout=60 -O /content/ComfyUI/models/checkpoints/dreamshaperxl.safetensors "https://huggingface.co/Lykon/DreamShaperXL1_0/resolve/main/DreamShaperXL1_0.safetensors"
```

## Playground v2.5

``` bash
wget --tries=3 --timeout=60 -O /content/ComfyUI/models/checkpoints/playground-v25.safetensors "https://huggingface.co/playgroundai/playground-v2.5-1024px-aesthetic/resolve/main/playground-v2.5.safetensors"
```

## Recommended order

1.  Flux Schnell FP8
2.  RealVisXL
3.  SDXL Base
4.  DreamShaper XL
5.  Juggernaut XL

## LoRA folder

/content/drive/MyDrive/ComfyUI/models/loras/
