# 🎵 Prompt ও Genre নির্দেশিকা

## ১. Prompt লেখার সূত্র
**ধরন + mood + কণ্ঠ + ২–৪টি যন্ত্র + বিশেষ বৈশিষ্ট্য**

```text
soft Bengali pop ballad, nostalgic, clear female lead vocal, acoustic guitar, soft piano, slow build
```
- Prompt English-এ লিখুন, lyrics যে ভাষায় গাইবেন সেই ভাষায়।
- বিপরীত কথা একসাথে দেবেন না, যেমন "calm" আর "aggressive"।
- BPM, key ও তাল আলাদা ঘরে দিন।
- শিল্পীর নাম নয়, সুরের বৈশিষ্ট্য লিখুন।
- নিচের উদাহরণে কণ্ঠ male/female নিজের প্রয়োজনমতো বদলান।

**Custom:** তালিকার বাইরে কিছু চাইলে সূত্র মেনে নিজের মতো লিখুন। দুটি ধরন মেশাতে পারেন, যেমন `folk lo-fi fusion, dotara, mellow drums`।

## ২. গানের কাঠামো

| অংশ | কাজ |
|---|---|
| `[Intro]` | শুরুর সুর |
| `[Verse]` | গল্প |
| `[Pre-Chorus]` | উত্তেজনা বাড়ানো |
| `[Chorus]` / Hook | মূল কথা, বারবার ফেরে |
| `[Bridge]` | নতুন মোড় |
| `[Outro]` | সমাপ্তি |

৩০ সেকেন্ডে একটি verse বা chorus, ৯০ সেকেন্ডে ২টি verse ও ১–২টি chorus, ৩ মিনিটে পূর্ণ কাঠামো রাখুন।

## ৩. Quality ও অন্যান্য settings

| বিষয় | পরামর্শ |
|---|---|
| Quality steps | turbo: ৮; sft/base: ৩২–৫০ |
| Shift | ৩ |
| Seed | পরীক্ষায় -1; পছন্দ হলে সেই সংখ্যা রাখুন |
| Temperature | এই notebook-এ **নেই**। এটি ACE-Step-এর language model-এর setting, যা এখানে ব্যবহার হয় না। বৈচিত্র্যের জন্য Seed বদলান |
| Output | 48 kHz; WAV (24-bit) সংরক্ষণের জন্য, MP3 320 kbps শেয়ারের জন্য |
| Index / Protect | ০.৫ / ০.৩৩ (নিজের কণ্ঠে) |
| Fade out | ৩ সেকেন্ড |

WAV 24-bit মানে গানের মান নিশ্চিত ভালো, তা নয়; আসল মান নির্ভর করে তৈরি হওয়া audio-র ওপর।

## ৪. Genre অনুযায়ী উদাহরণ
নিচের মানগুলো **শুরুর পরামর্শ**, বাঁধা নিয়ম নয়। Lyrics-এর নমুনায় `/` মানে নতুন লাইন।

### 1. Pop
```text
catchy modern pop, clear female lead vocal, bright synth, bass guitar, punchy drums
```
- **বাদ্যযন্ত্র:** synth, bass, drums
- **BPM / Key / তাল:** 100–120 / C major / 4/4
- **কাঠামো:** Verse, Pre-Chorus, Chorus, Verse, Chorus, Bridge, Chorus
- **Lyrics-এর বিষয়:** প্রেম, আশা, বন্ধুত্ব
- **নমুনা:** [Verse] আজ আকাশ খোলা / মনটা ডানা মেলে
- **Sound:** Vocal 0 dB, Music -2 dB, Reverb 0.2, Bass 1, Treble 2
- **টিপ:** Chorus ছোট ও বারবার ফেরার মতো রাখুন

### 2. Hip-hop & rap
```text
Bangla hip hop, confident male rap vocal, deep 808 bass, crisp drums, minimal piano
```
- **বাদ্যযন্ত্র:** 808 bass, drum machine, piano
- **BPM / Key / তাল:** 80–95 / A minor / 4/4
- **কাঠামো:** Intro, Verse, Hook, Verse, Hook
- **Lyrics-এর বিষয়:** জীবনের লড়াই, শহর, স্বপ্ন
- **নমুনা:** [Verse] গলির ভেতর স্বপ্ন বুনি / রাতের আলোয় পথটা চিনি
- **Sound:** Vocal 1 dB, Music -3 dB, Reverb 0.1, Bass 3, Treble 1
- **টিপ:** ছন্দ মিল রাখুন; দ্রুত rap-এ উচ্চারণ ঝাপসা হতে পারে

### 3. Rock
```text
energetic rock, powerful male vocal, distorted electric guitar, bass, live drums
```
- **বাদ্যযন্ত্র:** electric guitar, bass, drums
- **BPM / Key / তাল:** 120–145 / E minor / 4/4
- **কাঠামো:** Intro, Verse, Chorus, Verse, Chorus, Solo, Chorus
- **Lyrics-এর বিষয়:** প্রতিবাদ, সাহস, স্বাধীনতা
- **নমুনা:** [Verse] ভাঙো দেয়াল, তোলো আওয়াজ / নতুন দিনের শুরু আজ
- **Sound:** Vocal 1 dB, Music -3 dB, Reverb 0.2, Bass 1, Treble 2
- **টিপ:** Guitar বেশি জোরে হলে music volume কমান

### 4. K-pop
```text
K-pop style dance pop, bright female vocals, synth bass, claps, layered hooks
```
- **বাদ্যযন্ত্র:** synth, synth bass, electronic drums
- **BPM / Key / তাল:** 110–128 / F major / 4/4
- **কাঠামো:** Intro, Verse, Pre-Chorus, Chorus, Rap, Bridge, Chorus
- **Lyrics-এর বিষয়:** আত্মবিশ্বাস, তারুণ্য
- **নমুনা:** [Verse] আমি আমার মতোই উজ্জ্বল / থামব না আর এক পল
- **Sound:** Vocal 0 dB, Music -2 dB, Reverb 0.2, Bass 2, Treble 3
- **টিপ:** কোরিয়ান lyrics দিলে ভাষা "মিশ্র" বাছুন

### 5. Latin
```text
latin pop, warm vocal, nylon guitar, congas, shakers, brass accents
```
- **বাদ্যযন্ত্র:** nylon guitar, conga, shaker, brass
- **BPM / Key / তাল:** 90–105 / D minor / 4/4
- **কাঠামো:** Verse, Chorus, Verse, Chorus, Instrumental, Chorus
- **Lyrics-এর বিষয়:** নাচ, উৎসব, রোমান্স
- **নমুনা:** [Verse] তালে তালে রাতটা দোলে / হাসির আলো চোখে জ্বলে
- **Sound:** Vocal 0 dB, Music -2 dB, Reverb 0.25, Bass 2, Treble 1
- **টিপ:** "reggaeton" বা "salsa" লিখে ধরন নির্দিষ্ট করুন

### 6. Electronic
```text
uplifting electronic dance, synth lead, four on the floor kick, deep bass, female vocal
```
- **বাদ্যযন্ত্র:** synth lead, pads, drum machine
- **BPM / Key / তাল:** 120–130 / A minor / 4/4
- **কাঠামো:** Intro, Build, Drop, Verse, Build, Drop
- **Lyrics-এর বিষয়:** উচ্ছ্বাস, রাত, গতি
- **নমুনা:** [Verse] আলোর ঢেউয়ে হারাই / থামার সময় নাই
- **Sound:** Vocal -1 dB, Music 0 dB, Reverb 0.35, Bass 3, Treble 2
- **টিপ:** Lyrics অল্প রাখুন

### 7. R&B
```text
smooth R&B, soulful female vocal, electric piano, warm bass, soft drums
```
- **বাদ্যযন্ত্র:** electric piano, bass, soft drums
- **BPM / Key / তাল:** 65–90 / D minor / 4/4
- **কাঠামো:** Verse, Chorus, Verse, Chorus, Bridge, Chorus
- **Lyrics-এর বিষয়:** ভালোবাসা, অভিমান
- **নমুনা:** [Verse] তোমার নীরবতাও / আমায় কত কথা বলে
- **Sound:** Vocal 1 dB, Music -3 dB, Reverb 0.3, Bass 2, Treble 0
- **টিপ:** সুরে টানের জায়গা দিতে ছোট লাইন লিখুন

### 8. Country
```text
country ballad, heartfelt male vocal, acoustic guitar, fiddle, light drums
```
- **বাদ্যযন্ত্র:** acoustic guitar, fiddle, banjo
- **BPM / Key / তাল:** 85–110 / G major / 4/4
- **কাঠামো:** Verse, Chorus, Verse, Chorus, Bridge, Chorus
- **Lyrics-এর বিষয়:** গ্রাম, ঘরে ফেরা, স্মৃতি
- **নমুনা:** [Verse] মেঠো পথের শেষে / মায়ের ডাক ভেসে আসে
- **Sound:** Vocal 0 dB, Music -2 dB, Reverb 0.2, Bass 0, Treble 1
- **টিপ:** গল্পের মতো verse লিখুন

### 9. Afrobeats
```text
afrobeats, relaxed male vocal, syncopated percussion, log drum, plucked guitar
```
- **বাদ্যযন্ত্র:** percussion, log drum, guitar
- **BPM / Key / তাল:** 100–115 / F major / 4/4
- **কাঠামো:** Intro, Verse, Hook, Verse, Hook, Outro
- **Lyrics-এর বিষয়:** আনন্দ, নাচ, প্রশংসা
- **নমুনা:** [Verse] চলো নাচি আজ / ভুলে সব কাজ
- **Sound:** Vocal 0 dB, Music -1 dB, Reverb 0.2, Bass 3, Treble 1
- **টিপ:** সহজ, পুনরাবৃত্ত hook দিন

### 10. Reggae
```text
laid back reggae, warm male vocal, offbeat guitar, deep bass, one drop drums, organ
```
- **বাদ্যযন্ত্র:** guitar, bass, drums, organ
- **BPM / Key / তাল:** 70–90 / G major / 4/4
- **কাঠামো:** Verse, Chorus, Verse, Chorus, Bridge, Chorus
- **Lyrics-এর বিষয়:** শান্তি, ঐক্য, প্রকৃতি
- **নমুনা:** [Verse] ধীরে বয় হাওয়া / শান্তি খুঁজে পাওয়া
- **Sound:** Vocal 0 dB, Music -2 dB, Reverb 0.25, Bass 3, Treble 0
- **টিপ:** "offbeat guitar" কথাটা রাখুন

### 11. Jazz & blues
```text
slow jazz blues, smoky female vocal, upright bass, brushed drums, piano, saxophone
```
- **বাদ্যযন্ত্র:** piano, upright bass, sax, brushed drums
- **BPM / Key / তাল:** 60–100 / F major / 4/4
- **কাঠামো:** Verse, Verse, Solo, Verse
- **Lyrics-এর বিষয়:** একাকিত্ব, রাতের শহর
- **নমুনা:** [Verse] বৃষ্টিভেজা রাতে / চায়ের কাপটা হাতে
- **Sound:** Vocal 1 dB, Music -3 dB, Reverb 0.35, Bass 1, Treble -1
- **টিপ:** Blues-এ প্রথম লাইন দুবার গাওয়ার রীতি আছে

### 12. Classical
```text
indian classical fusion, expressive vocal with slow alap, sitar, tabla, tanpura drone
```
- **বাদ্যযন্ত্র:** sitar, tabla, tanpura (পাশ্চাত্যে: strings, piano, woodwinds)
- **BPM / Key / তাল:** 60–90 / D major / 4/4
- **কাঠামো:** Alap, Sthayi, Antara, Taan
- **Lyrics-এর বিষয়:** ভক্তি, ঋতু, বিরহ
- **নমুনা:** [Verse] শ্রাবণ মেঘে মন / খোঁজে আপনজন
- **Sound:** Vocal 1 dB, Music -3 dB, Reverb 0.4, Bass 0, Treble 0
- **টিপ:** রাগের নাম দিলেও AI সঠিক রাগ মানবে এমন নিশ্চয়তা নেই। পাশ্চাত্য ধাঁচে "orchestral classical, strings" লিখুন

### 13. Folk
```text
Bengali folk baul song, earthy male vocal, dotara, ektara, bamboo flute, dhol
```
- **বাদ্যযন্ত্র:** দোতারা, একতারা, বাঁশি, ঢোল
- **BPM / Key / তাল:** 80–110 / G major / 4/4
- **কাঠামো:** Mukh (মুখ), Antara, Mukh, Antara, Mukh
- **Lyrics-এর বিষয়:** নদী, মাটি, আত্মার খোঁজ
- **নমুনা:** [Verse] ও মাঝি রে, নাও ভাসাও / আপন ঘরের খবর দাও
- **Sound:** Vocal 0 dB, Music -2 dB, Reverb 0.2, Bass 0, Treble 1
- **টিপ:** ভাটিয়ালির জন্য "slow bhatiyali, flute" ও BPM ৬৫–৭৫

### 14. Lo-fi
```text
lofi chill hop, soft mellow vocal, dusty drums, vinyl crackle, jazzy electric piano
```
- **বাদ্যযন্ত্র:** electric piano, mellow drums, bass
- **BPM / Key / তাল:** 70–85 / A minor / 4/4
- **কাঠামো:** Intro, Verse, Loop, Verse, Outro
- **Lyrics-এর বিষয়:** পড়া, রাত জাগা, স্মৃতি
- **নমুনা:** [Verse] জানালার পাশে বসে / দিনগুলো যায় ভেসে
- **Sound:** Vocal -2 dB, Music 0 dB, Reverb 0.35, Bass 2, Treble -3
- **টিপ:** শুধু পটভূমি চাইলে "শুধু বাদ্যযন্ত্র" টিক দিন

### 15. Acoustic
```text
intimate acoustic, gentle female vocal, fingerpicked acoustic guitar, light cajon
```
- **বাদ্যযন্ত্র:** acoustic guitar, cajon
- **BPM / Key / তাল:** 70–95 / C major / 4/4
- **কাঠামো:** Verse, Chorus, Verse, Chorus, Outro
- **Lyrics-এর বিষয়:** ব্যক্তিগত অনুভূতি
- **নমুনা:** [Verse] চুপিচুপি বলি / তোমার পথে চলি
- **Sound:** Vocal 1 dB, Music -4 dB, Reverb 0.2, Bass -1, Treble 1
- **টিপ:** কম যন্ত্র হলে কণ্ঠ বেশি স্পষ্ট হয়

### 16. Cinematic
```text
epic cinematic orchestral, soaring female vocal, strings, brass, taiko drums, choir
```
- **বাদ্যযন্ত্র:** strings, brass, taiko, choir
- **BPM / Key / তাল:** 70–100 / D minor / 4/4
- **কাঠামো:** Intro, Build, Climax, Breakdown, Climax
- **Lyrics-এর বিষয়:** বীরত্ব, যাত্রা, বিজয়
- **নমুনা:** [Verse] আঁধার পেরিয়ে / উঠব দাঁড়িয়ে
- **Sound:** Vocal 0 dB, Music -1 dB, Reverb 0.45, Bass 2, Treble 1
- **টিপ:** Intro থেকে ধাপে ধাপে বড় করতে "slow build" লিখুন

### 17. Ambient
```text
calm ambient soundscape, airy pads, soft piano, nature textures, no drums
```
- **বাদ্যযন্ত্র:** pad, piano, field sounds
- **BPM / Key / তাল:** 60–75 / C major / Auto
- **কাঠামো:** Intro, Texture, Swell, Outro
- **Lyrics-এর বিষয়:** সাধারণত lyrics ছাড়া
- **নমুনা:** (lyrics লাগে না)
- **Sound:** Vocal 0 dB, Music 0 dB, Reverb 0.4, Bass 0, Treble -1
- **টিপ:** "শুধু বাদ্যযন্ত্র" টিক দিন

## ৫. ফল ভালো না হলে

| সমস্যা | করণীয় |
|---|---|
| ধরন মিলছে না | Genre-এর নাম prompt-এর শুরুতে দিন |
| Music এলোমেলো | যন্ত্র ২–৩টিতে নামান |
| কথা অস্পষ্ট | BPM ও music volume কমান; [বাংলা lyrics নির্দেশিকা](LYRICS_GUIDE_BN.md) দেখুন |
| যন্ত্র শোনা যাচ্ছে না | নাম আগে লিখুন; AI তবু না মানতে পারে |

আরও দেখুন: [বাদ্যযন্ত্র নির্দেশিকা](INSTRUMENT_GUIDE_BN.md)
