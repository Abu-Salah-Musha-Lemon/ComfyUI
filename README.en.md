# 🎤 Personal AI Singing Studio v1.2

[বাংলা](README.md) | **English**

**Author:** Abu Saleh Musa Limon ([@Abu-Salah-Musha-Lemon](https://github.com/Abu-Salah-Musha-Lemon))

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Abu-Salah-Musha-Lemon/ComfyUI/blob/singing-studio/Personal_AI_Singing_Studio_V1.ipynb)

A Google Colab notebook that generates a song from a prompt and lyrics, then sings it in your own trained voice.

> ⚠️ **Experimental.** Not every feature has been tested in every situation.

## Features
- Train a voice model from your recordings, saved in Google Drive
- Download and re-upload the model as a ZIP
- Generate Bangla, English or mixed songs in your voice (MP3 and WAV)
- Extract audio from video, separate vocals, mix tracks, make mashups
- Switch the interface between Bangla and English

## How it works
```mermaid
flowchart LR
    A[Recordings] --> B[Train voice - Applio]
    C[Prompt and lyrics] --> D[Song - ACE-Step 1.5]
    D --> E[Separate vocals]
    B --> F[Apply your voice]
    E --> F --> G[Mix and download]
```

## Quick start
1. Click **Open in Colab**, then **Runtime → Run all**. The notebook requests a T4 GPU.
2. Allow Google Drive access and wait for installation.
3. Pick **English** at the top of the interface.
4. **Voice Model:** upload clean, solo voice recordings (10–20 minutes recommended, 1 minute minimum), keep 200 epochs, and start training. This can take from under an hour to several hours.
5. **Make a Song:** set the vocal type (male/female), enter lyrics, test with 30–60 seconds first.
6. **Audio Tools:** separate, mix or mash up your files.

Models and songs are stored in `MyDrive/Personal_AI_Singing_Studio_V2/`.

## Limitations
- No Stop button, resume, overall progress bar.
- Free Colab does not guarantee a GPU and may restrict web UIs. See the [Colab FAQ](https://research.google.com/colaboratory/faq.html).
- Bangla pronunciation can be unclear, and the voice will not be an exact match.
- Upstream updates to ACE-Step may break the notebook.

## Responsible use
Use only your own voice or one you have clear permission for. Check rights before using other people's songs, label AI-generated audio, and never upload model files from strangers.

## Credits
[ACE-Step 1.5](https://github.com/ace-step/ACE-Step-1.5), [Applio](https://github.com/IAHispano/Applio), [python-audio-separator](https://github.com/nomadkaraoke/python-audio-separator) and [Gradio](https://github.com/gradio-app/gradio). Each has its own license and terms.

## New in v1.2
- Two modes: your own voice, or ACE-Step only (no voice model)
- Separate song, voice and background-music controls, plus **Remix**
- Built-in guide with suggested settings and voice-match limitations

## New in v1.2: choose the ACE-Step model
Keep the default turbo model, pick another official one, or bring weights from Hugging Face (`owner/model-name`) or a Google Drive folder, choosing the family (turbo/sft/base). For safety only `.safetensors` weights are taken from outside sources. LoRA, XL and diffusers formats are not supported. Downloaded models do not persist across sessions.

## Bangla lyrics
See the [Bangla lyrics guide](LYRICS_GUIDE_BN.md) (in Bangla).

## Instruments
See the [instrument guide](INSTRUMENT_GUIDE_EN.md).

## Prompts
See the [prompt and genre guide](PROMPT_GUIDE_BN.md) (in Bangla).
