# ACE Step 1.5 Audio Generation Guide

## Purpose

This guide explains the most important settings in ACE Step 1.5 for
beginners.

## Workflow

1.  Write or refine lyrics.
2.  Create a **Clip Prompt** (music style only).
3.  Paste lyrics into the Lyrics field.
4.  Choose generation settings.
5.  Generate multiple versions by changing only the Seed.

------------------------------------------------------------------------

# Example Lyrics

Use the following structure (excerpt):

``` text
[Intro]
ওহো... আমার প্রিয়...

[Verse 1]
ওহো আমার প্রিয়,
তোমায় ছাড়া কিছুই নেই।

[Pre-Chorus]
নীরব রাতের পথ ধরে
হাঁটি আমরা পাশাপাশি।

[Chorus]
ওহো আমার প্রিয়,
তুমিই আমার পৃথিবী।
```

------------------------------------------------------------------------

# Clip Prompt

The Clip Prompt describes **how the song should sound**, not what it
should sing.

Example:

``` text
Modern Bengali Romantic Pop Ballad with cinematic emotion and soft Arabic-inspired textures.

Warm emotional male vocal with expressive dynamics.

Soft piano, fingerstyle acoustic guitar, cinematic strings,
subtle oud, ney flute, warm bass, gentle drums.

Dreamy nighttime atmosphere.

Professional studio mix with analog warmth,
wide stereo image, hall reverb.

Genre: Bengali Romantic Pop Ballad
Mood: Romantic, Dreamy, Emotional
Tempo: 80 BPM
Key: D Major
```

------------------------------------------------------------------------

# Lyrics Field

Contains only the lyrics and section labels:

-   Intro
-   Verse
-   Pre-Chorus
-   Chorus
-   Bridge
-   Outro

Never place production notes here.

------------------------------------------------------------------------

# Parameter Guide

## Seed

Random starting point.

Same prompt + same lyrics + same seed = nearly identical result.

Recommendation: - Exploring: Random - Final version: Fixed

------------------------------------------------------------------------

## Control After Generate

-   Fixed
-   Random
-   Increment

Beginners should use Random while exploring and Fixed after finding a
favorite.

------------------------------------------------------------------------

## BPM

Controls song speed.

-   60--70 Slow Ballad
-   75--90 Romantic Pop
-   100--120 Dance Pop

Recommendation: 80 BPM

------------------------------------------------------------------------

## Language

Examples:

-   bn = Bengali
-   en = English
-   ar = Arabic

Use the language matching the lyrics.

------------------------------------------------------------------------

## Key

Defines tonal center.

Common:

-   C
-   D
-   E
-   F
-   G
-   A
-   B

Higher letters do not mean better quality.

------------------------------------------------------------------------

## Scale

Major: - Bright - Romantic - Hopeful

Minor: - Emotional - Deep - Cinematic

For the example song: D Major

------------------------------------------------------------------------

## CFG Scale

How strongly the model follows the prompt.

Low: Creative but may ignore prompt.

High: Follows prompt closely.

Recommended: 5--7

------------------------------------------------------------------------

## Temperature

Creativity.

0.4 Stable

0.7 Balanced

1.0 Highly creative

Recommendation: 0.7--0.8

------------------------------------------------------------------------

## Top-P

Controls probability pool.

Recommendation: 0.9

------------------------------------------------------------------------

## Top-K

Candidate selection size.

Recommendation: 40

------------------------------------------------------------------------

## Min-P

Filters unlikely choices.

Recommendation: 0.05

------------------------------------------------------------------------

## Generate Audio Codes

Usually keep enabled unless a workflow specifically requires disabling
it.

------------------------------------------------------------------------

# KSampler

## Steps

More steps generally improve refinement but increase generation time.

Recommendation: 30--40

## CFG

Same idea as Prompt CFG.

Recommendation: 5--7

## Sampler

Common choices:

-   Euler
-   Euler a
-   DPM++
-   DDIM

Recommendation: DPM++ 2M if available, otherwise Euler.

## Scheduler

Common:

-   Karras
-   Normal
-   Exponential

Recommendation: Karras

## Denoise

1.0 = fully new generation.

0.4--0.6 = remix.

Recommendation: 1.0 for new songs.

------------------------------------------------------------------------

# Recommended Beginner Preset

  Setting       Value
  ------------- --------
  BPM           80
  Language      bn
  Key           D
  Scale         Major
  CFG           6
  Temperature   0.75
  Top-P         0.9
  Top-K         40
  Min-P         0.05
  Steps         35
  Scheduler     Karras
  Denoise       1.0

------------------------------------------------------------------------

# Troubleshooting

**Lyrics sound robotic** - Reduce repetition. - Shorter lines. - Better
verse/chorus structure.

**Music ignores prompt** - Increase CFG slightly.

**Output too random** - Lower Temperature.

**Output repetitive** - Change Seed. - Increase Top-K slightly.

**Generation too slow** - Reduce Steps.

------------------------------------------------------------------------

# Best Practices

-   Keep Clip Prompt and Lyrics separate.
-   Generate at least 5--10 versions with different Seeds.
-   Change only one parameter at a time.
-   Save good Seeds.
-   Keep lyrics concise and singable.
