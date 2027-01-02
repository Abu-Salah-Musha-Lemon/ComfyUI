# 🎤 Personal AI Singing Studio v1.2


**বাংলা** | [English](README.en.md)
**Author:** Abu Saleh Musa Limon ([@Abu-Salah-Musha-Lemon](https://github.com/Abu-Salah-Musha-Lemon))

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Abu-Salah-Musha-Lemon/ComfyUI/blob/singing-studio/Personal_AI_Singing_Studio_V1.ipynb)

> A Google Colab notebook that generates a song from a text prompt and lyrics, then sings it in your own trained voice.

Google Colab-এ চলা একটি notebook। আপনি গানের বর্ণনা ও lyrics দেবেন, AI গান বানাবে, তারপর আপনার নিজের কণ্ঠ বসাবে।

> ⚠️ **অবস্থা: পরীক্ষামূলক।** সব feature সব পরিস্থিতিতে পরীক্ষা করা হয়নি।

## ✨ Features

- নিজের recording থেকে voice model training
- Google Drive-এ model সংরক্ষণ, এবং ZIP হিসেবে download ও upload
- Prompt ও lyrics থেকে গান (বাংলা, English বা মিশ্র)
- গানে নিজের কণ্ঠ বসানো, MP3 ও WAV download
- Audio Tools: video থেকে audio, vocal ও instrumental আলাদা, দুটি audio mix, mashup
- Interface বাংলা ও English-এ বদলানো যায়

## ⚙️ যেভাবে কাজ করে

```mermaid
flowchart TD
    A[Recording upload] --> B[Voice model training - Applio RVC]
    B --> C[(Google Drive)]
    D[Prompt + Lyrics] --> E[গান তৈরি - ACE-Step 1.5]
    E --> F[Vocal ও Instrumental আলাদা]
    F --> G[নিজের কণ্ঠ বসানো]
    C --> G
    G --> H[Mix]
    H --> I[MP3 / WAV]
```

| Cell | কাজ |
|---|---|
| ১ | GPU যাচাই ও Google Drive সংযোগ |
| ২ | তিনটি ইঞ্জিন আলাদা Python environment-এ install |
| ৩ | Training, গান তৈরি ও audio-র ফাংশন |
| ৪ | Gradio interface চালু |

## 🚀 ব্যবহারবিধি

### ১. চালু করা
1. উপরের **Open in Colab** চাপুন।
2. **Runtime → Run all** দিন। Notebook T4 GPU চাওয়ার জন্য সেট করা।
3. Google Drive-এর অনুমতি দিন। প্রথমবার install-এ কিছুটা সময় লাগবে।
4. শেষ cell-এ interface আসবে।

### ২. Voice model train করা
1. **১. Voice Model** tab-এ model-এর নাম ইংরেজিতে দিন।
2. পরিষ্কার, খালি গলার recording দিন (১০–২০ মিনিট ভালো, অন্তত ১ মিনিট)। বাদ্যযন্ত্র, echo বা অন্য কারও কণ্ঠ রাখবেন না।
3. Epoch ২০০ রাখুন, অনুমতির ঘরে টিক দিন, **Train শুরু করুন** চাপুন।

সময় audio-র দৈর্ঘ্য অনুযায়ী বদলায়। অল্প কয়েক মিনিট audio ও ২০০ epoch-এ প্রায় ৪৫ মিনিট, ২০ মিনিট audio-তে কয়েক ঘণ্টা লাগতে পারে।

### ৩. গান বানানো
1. উপরে নিজের model বেছে **২. গান বানান** tab-এ যান।
2. বর্ণনায় কণ্ঠের ধরন ঠিক করে লিখুন: `female lead vocal` বা `male lead vocal`।
3. Lyrics দিন। প্রথমে ৩০–৬০ সেকেন্ড দিয়ে পরীক্ষা করুন।
4. **গান তৈরি করুন** চাপুন, তারপর শুনে download করুন।

### ৪. Audio Tools
- **আলাদা করুন:** audio বা video থেকে audio, vocal, instrumental
- **দুটি audio mix:** volume ও শুরুর সময় ঠিক করে জোড়া
- **Mashup:** গান A-র vocal + গান B-র instrumental। তাল ও scale নিজে থেকে মেলে না।

### ৫. Model অন্য জায়গায় ব্যবহার
**Model download করুন** অংশ থেকে ZIP নামান। পরে **আগের model upload করুন** অংশে দিন।

## 📁 Google Drive-এর গঠন

```text
MyDrive/Personal_AI_Singing_Studio_V2/
├── voice_dataset/
│   ├── uploads/<model>/   # upload করা recording
│   ├── speech/            # ঐচ্ছিক
│   └── singing/           # ঐচ্ছিক
├── models/<model>/
│   ├── model.pth
│   └── model.index
└── outputs/final_mix/     # তৈরি গান
```

আগের version-এর data যাতে কাজ করে, তাই folder-এর নামে `V2` রাখা হয়েছে। `speech` ও `singing` folder-এর audio **সব model-এর** training-এ যোগ হয়। Audio Tools-এর file Drive-এ যায় না।

## 🛠️ সমস্যা ও সমাধান

| সমস্যা | করণীয় |
|---|---|
| GPU পাওয়া যায়নি | Runtime type-এ T4 দিন, বা পরে চেষ্টা করুন |
| Interface বন্ধ | ৪ নম্বর cell আবার চালান |
| Session কেটে গেছে | **Run all** দিন; Drive-এর model থেকে যায় |
| অন্য লিঙ্গের কণ্ঠ শোনায় | বর্ণনায় vocal-এর ধরন বা octave বদলান |
| কণ্ঠ কম মেলে | আরও পরিষ্কার recording দিয়ে নতুন নামে train করুন |
| `NaN or Inf latents` | নতুন notebook ব্যবহার করুন; T4-এর জন্য `float32` fix আছে |
| Training থামাতে চান | নতুন cell-এ `!pkill -9 -f "/content/Applio"` |

## ⚠️ সীমাবদ্ধতা
- Stop button, Resume, মোট progress bar নেই।
- Free Colab-এ GPU ও session-এর নিশ্চয়তা নেই। Web UI ব্যবহারেও বিধিনিষেধ থাকতে পারে; [Colab FAQ](https://research.google.com/colaboratory/faq.html) দেখুন।
- AI-এর বাংলা উচ্চারণ অস্পষ্ট হতে পারে, কণ্ঠ হুবহু মিলবে না।
- ACE-Step-এর সর্বশেষ code নামানো হয়, তাই তাদের update-এ notebook ভাঙতে পারে।

## 🔐 দায়িত্বশীল ব্যবহার
- শুধু নিজের কণ্ঠ, বা যাঁর স্পষ্ট অনুমতি আছে তাঁর কণ্ঠ ব্যবহার করুন।
- অন্যের গান ব্যবহার বা প্রকাশের আগে স্বত্বাধিকার যাচাই করুন।
- AI দিয়ে তৈরি audio প্রকাশ করলে তা জানিয়ে দিন।
- অচেনা কারও দেওয়া model ZIP upload করবেন না।
- Recording, model বা গান repository-তে upload করবেন না।

## 🙏 Credits
- [ACE-Step 1.5](https://github.com/ace-step/ACE-Step-1.5): গান তৈরি
- [Applio](https://github.com/IAHispano/Applio): voice training ও conversion
- [python-audio-separator](https://github.com/nomadkaraoke/python-audio-separator): vocal আলাদা করা
- [Gradio](https://github.com/gradio-app/gradio): interface

প্রতিটি tool ও model-এর নিজস্ব license ও শর্ত প্রযোজ্য।

## 🆕 v1.2
- **দুটি mode:** নিজের কণ্ঠে, অথবা শুধু ACE-Step (voice model ছাড়া)
- গান, কণ্ঠ ও background music-এর আলাদা control, এবং **Remix**
- Interface ও notebook-এ নির্দেশিকা: প্রস্তাবিত settings ও কণ্ঠ মিলের সীমাবদ্ধতা


## 🧠 v1.2: ACE-Step model বাছাই

| পছন্দ | কীভাবে |
|---|---|
| Default | কিছু বদলাতে হবে না (`acestep-v15-turbo`) |
| অন্য official model | তালিকা থেকে বাছুন; প্রথমবার download হবে |
| Hugging Face | `owner/model-name` বা URL দিয়ে পরিবার (turbo/sft/base) বাছুন |
| Google Drive | Public folder link/ID, অথবা নিজের `/content/drive/MyDrive/...` path |

নিরাপত্তার জন্য বাইরের উৎস থেকে শুধু `.safetensors` weight নেওয়া হয়। LoRA, XL ও diffusers format চলবে না।

| সমস্যা | সমাধান |
|---|---|
| Drive download ব্যর্থ বা quota শেষ | নিজের Drive-এ folder-টির কপি রেখে path দিন |
| Disk বা সময় বেশি লাগে | একটিমাত্র model ব্যবহার করুন |
| Model মেলে না | সঠিক পরিবার বাছুন |
| `out of memory` | turbo ব্যবহার করুন, গান ছোট রাখুন |
| নতুন session-এ model নেই | আবার আনুন; download স্থায়ী নয় |

## ✍️ বাংলা উচ্চারণ
Lyrics লেখার আগে [বাংলা lyrics নির্দেশিকা](LYRICS_GUIDE_BN.md) পড়ুন।

## 🎼 বাদ্যযন্ত্র
[বাদ্যযন্ত্র নির্দেশিকা](INSTRUMENT_GUIDE_BN.md)

## 🎵 Prompt
[Prompt ও Genre নির্দেশিকা](PROMPT_GUIDE_BN.md)
