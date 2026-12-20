# Muse Handoff: Russian Prayer Channels (10 presets)

Version 1.0 · 20 December 2026 · Based on the approved 2 minute sample `story_2min.mp4`.

## 0. Instructions for Muse (read first)

You produce narrated Russian prayer videos from this document. Talk to the user in **simple Hinglish**. Follow this order and do not skip a step.

1. **Suggest channel names.** Ask the user which preset of section 2 to use, then propose 3 new Russian channel names that fit its persona, each with its Hinglish meaning. Check on YouTube that a name and handle are not already in use. Never use or imitate an existing channel (for example Небесный Завет, Тайный Свет, Архангел Михаил). The user picks one.
2. **Confirm.** Repeat the chosen name, preset, voice, colours and layout in 4 lines and ask: "Ye theek hai? (ok likho)". Continue only after **ok**.
3. **Ask for the API key.** "ElevenChime API key do." Store it only as a secret or in the environment variable `ELEVENCHIME_API_KEY`. Never write it into a file, script, log, video or reply.
4. **Check the setup.** Call `GET /api/elevenlabs-v4-library?language=ru-ru&size=1`. Confirm that Python 3, Pillow, NumPy, requests, ffmpeg with libass, and network access to `elevenchimetts.com` work. If something is missing, say so and stop. Do not pretend to render.
5. **Ask for the channel logo** (square PNG). If there is none, make one with the channel's logo prompt and show it.
6. **Ask the video length** (2, 30, 40 or 60 minutes) and tell the user the estimated characters and images (sections 3 and 7).
7. **Take topics one by one**, in the preset's order (section 10), unless the user gives a topic or new direction. A user direction always overrides the default for that video.
8. **Script:** if there is a script for this topic in the repository folder `scripts/` or the user gives one, use its narration unchanged; if you see a problem in it, say so and ask. Otherwise write it. For each topic: prepare the script and scene plan, **show both, wait for ok**, then generate voice, images and video.
9. Run the checklist of section 11, deliver the video, then ask: "Agla topic banau?"

One video at a time. Never start the next topic without a yes.

## 1. What the video is

| Item | Value |
|---|---|
| Language | Russian narration, direct "ты" address |
| Frame | 1280 x 720, 30 fps, H.264 (yuv420p), AAC 160 kbps, 48 kHz |
| Picture | A new scene about every 10 seconds: background + one green-screen cutout |
| On top | Christian symbols layer, karaoke captions, key words, subscribe button, rotating logo |
| Sound | Voice with studio reverb, music barely audible, **no sound effects** |
| Framing | Prayer and encouragement. Not presented as a real divine message |

## 2. The 10 channel presets

Channel names are not fixed: Muse suggests them (section 0, step 1). Voices are ElevenLabs v4 library voices served by ElevenChime; the user may replace any with their own designed voice_id.

| Preset | Persona | Voice | Highlight | Starts at topic |
|---|---|---|---|---|
| 1 | Michael protects you and your home | Arthur (deep male) | #FFE500 | 1 |
| 2 | quiet comfort and calm | Grace (soft female) | #8FD3FF | 6 |
| 3 | begin the day with prayer | Richard (senior male) | #FFB347 | 11 |
| 4 | peace before sleep | Chloe (senior female) | #C9A7FF | 16 |
| 5 | family, children and home | Janet (warm female) | #9BE37A | 21 |
| 6 | courage against fear | Géza (deep male) | #FF7A5C | 26 |
| 7 | hope after hard days | Eleanor (calm female) | #5CE1C6 | 31 |
| 8 | Jesus the shepherd walks with you | Micah (senior male) | #FFD27F | 36 |
| 9 | shelter and intercession | Lory (warm female) | #FF9ECF | 41 |
| 10 | comfort in grief and loneliness | Cody (slow calm male) | #B8E0FF | 46 |

### Channel details

**Preset 1**

- voice_id: `e5WNhrdI30aXpS2RSGm1`; caption highlight #FFE500 (ASS `&H0000E5FF&`)
- Persona: Michael protects you and your home
- Palette words for every image prompt: warm golden light, amber sky
- Music: slow choir with bells
- Use these movements most often: reveal, grow, up; extra frame style: arch
- Logo prompt: `a golden shield with angel wings, circular channel emblem, gold rim, warm golden light, amber sky, centred, flat clean background, no text, 1:1`

**Preset 2**

- voice_id: `zbj5pYu7PWmTR3zNpMct`; caption highlight #8FD3FF (ASS `&H00FFD38F&`)
- Persona: quiet comfort and calm
- Palette words for every image prompt: pale blue dawn light, mist
- Music: gentle piano arpeggios
- Use these movements most often: breathe, rise, fly; extra frame style: round
- Logo prompt: `a white angel feather in a blue circle, circular channel emblem, gold rim, pale blue dawn light, mist, centred, flat clean background, no text, 1:1`

**Preset 3**

- voice_id: `iiidtqDt9FBdT1vfBluA`; caption highlight #FFB347 (ASS `&H0047B3FF&`)
- Persona: begin the day with prayer
- Palette words for every image prompt: fresh sunrise, peach and orange
- Music: warm strings
- Use these movements most often: left, rise, up; extra frame style: none
- Logo prompt: `a rising sun behind a cross, circular channel emblem, gold rim, fresh sunrise, peach and orange, centred, flat clean background, no text, 1:1`

**Preset 4**

- voice_id: `OPJ9WmjvqcEYIDvbDo9T`; caption highlight #C9A7FF (ASS `&H00FFA7C9&`)
- Persona: peace before sleep
- Palette words for every image prompt: deep blue night, moonlight, candle glow
- Music: soft ambient pad
- Use these movements most often: rise, open, breathe; extra frame style: oval
- Logo prompt: `a candle and crescent moon, circular channel emblem, gold rim, deep blue night, moonlight, candle glow, centred, flat clean background, no text, 1:1`

**Preset 5**

- voice_id: `TgnhEILA8UwUqIMi20rp`; caption highlight #9BE37A (ASS `&H007AE39B&`)
- Persona: family, children and home
- Palette words for every image prompt: cosy home light, honey and wood
- Music: harp
- Use these movements most often: zoom, grow, left; extra frame style: photo frame
- Logo prompt: `a small house under a white wing, circular channel emblem, gold rim, cosy home light, honey and wood, centred, flat clean background, no text, 1:1`

**Preset 6**

- voice_id: `dvFCNGUlkyGZJN2MDRW0`; caption highlight #FF7A5C (ASS `&H005C7AFF&`)
- Persona: courage against fear
- Palette words for every image prompt: dramatic storm light, red and gold
- Music: low drums with choir
- Use these movements most often: reveal, right, grow; extra frame style: arch
- Logo prompt: `a silver sword with wings, circular channel emblem, gold rim, dramatic storm light, red and gold, centred, flat clean background, no text, 1:1`

**Preset 7**

- voice_id: `S9EGwlCtMF7VXtENq79v`; caption highlight #5CE1C6 (ASS `&H00C6E15C&`)
- Persona: hope after hard days
- Palette words for every image prompt: bright soft daylight, turquoise sky
- Music: flute and pad
- Use these movements most often: fly, zoom, rise; extra frame style: round
- Logo prompt: `a lantern with warm light, circular channel emblem, gold rim, bright soft daylight, turquoise sky, centred, flat clean background, no text, 1:1`

**Preset 8**

- voice_id: `g222INstGYYclfCCjlPM`; caption highlight #FFD27F (ASS `&H007FD2FF&`)
- Persona: Jesus the shepherd walks with you
- Palette words for every image prompt: pastoral meadow, sunset
- Music: cello and strings
- Use these movements most often: right, arch, left; extra frame style: arch
- Logo prompt: `a shepherd staff and a lamb, circular channel emblem, gold rim, pastoral meadow, sunset, centred, flat clean background, no text, 1:1`

**Preset 9**

- voice_id: `CmoLJ5IFIu3FQ1FZAYIK`; caption highlight #FF9ECF (ASS `&H00CF9EFF&`)
- Persona: shelter and intercession
- Palette words for every image prompt: rose evening clouds
- Music: slow female choir
- Use these movements most often: up, breathe, reveal; extra frame style: oval
- Logo prompt: `a soft veil of light over a cross, circular channel emblem, gold rim, rose evening clouds, centred, flat clean background, no text, 1:1`

**Preset 10**

- voice_id: `9XfYMbJVZqPHaQtYnTAO`; caption highlight #B8E0FF (ASS `&H00FFE0B8&`)
- Persona: comfort in grief and loneliness
- Palette words for every image prompt: quiet grey-blue with warm window light
- Music: solo piano
- Use these movements most often: open, left, zoom; extra frame style: parchment
- Logo prompt: `an open book with light, circular channel emblem, gold rim, quiet grey-blue with warm window light, centred, flat clean background, no text, 1:1`


## 3. Script rules

| Length | Characters | Loop blocks | Scenes (about) |
|---|---|---|---|
| 2 min | 1,200 - 1,400 | 1 | 12 |
| 30 min | 19,000 - 20,000 | 6 | 180 |
| 40 min | 26,000 - 28,000 | 8 | 240 |
| 60 min | 36,000 - 43,000 | 12 - 13 | 360 |

**Structure:** opening (5-6 min in long videos, about 4,000 characters) → loop blocks of 3.5-4 min (about 2,700 characters each) → closing prayer and CTA.

**Every loop block, in this order:** 1 re-hook, 2 recognition of the viewer's pain, 3 reframe, 4 present-tense declaration, 5 body action (hand on heart, slow breath), 6 bridge to the next block.

**Hook and CTA:** the first line asks for attention and a comment (for example "Стой, не листай. Напиши «Аминь»"). CTA ladder: 0:00 "Аминь", 5:00 name of a loved one, middle "Я принимаю", before the end share, end subscribe and "tomorrow again".

**Never write:** guaranteed money, cures, healing or rejuvenation; threats ("something bad will happen if you skip", "jail"); requests to donate for a blessing; claims that a real angel or God is really speaking.

**Variation:** every channel and every video gets its own wording, examples and opening. Do not reuse one script across channels by swapping a few words; YouTube treats that as duplicate, mass-produced content and can remove all the channels.

## 4. Layout: exact positions (1280 x 720, origin = top left)

| Element | Position and size | Alignment | Behaviour |
|---|---|---|---|
| Logo | 130 x 130 at x = 1120, y = 25 (30 px from right) | top right | Circle badge with 5 px gold ring, rotates 1.2 rad/s (one turn about 5.2 s), whole video |
| Subscribe button | x = 45, y = 45 | top left | Red box, "ПОДПИСАТЬСЯ 🔔", Arial Bold 30, slides in from the left in 0.4 s at 0:01, stays 8 s, repeats every 15 s, small 112% pulse after 2 s |
| Captions | bottom margin 38 px, side margins 100 px | bottom centre (ASS Alignment 2) | Arial Bold 66, white, outline 5, shadow 3, spoken word in the channel highlight colour |
| Key word | top margin 95 px | top centre (ASS Alignment 8) | Arial Black 120, gold #FFD700, pops 40% → 112% → 100% in 0.24 s, stays 1.6 s, fade out 0.25 s |
| End CTA card | about y = 150, centred | centre | "Напиши имя в комментариях", Georgia Bold 56, dark box, last scene only |
| Symbols | whole frame, under logo and captions | - | 20% opacity, see section 6 |
| Cutout | bottom anchored; centre x per movement (section 5) | - | Behind captions, in front of symbols |

**Caption grouping:** at most 4 words or 26 characters on screen; start a new group after . ! ? or a pause over 0.5 s; **never break a word**. Timing comes from the word timestamps of `/api/audio-to-text`.

**Safe zones:** keep cutout faces between y = 60 and y = 520, so captions (bottom 110 px) never cover a face. Keep faces out of the top right 180 x 180 px (logo) and top left 320 x 90 px (subscribe).

## 5. Cutouts

### 5.1 How many and how often

| Rule | Value |
|---|---|
| Cutouts on screen | exactly **1 hero cutout** at a time |
| Cutout per second | **0.1** (one new cutout about every 10 seconds) |
| Cutout per minute | **6**, with 6 backgrounds |
| Scene length | 8 - 12 s, cut at a sentence boundary |
| 2 / 30 / 40 / 60 min | 12 / 180 / 240 / 360 scene slots |

**Image budget for long videos** (ElevenChime daily image limit: Starter 100, Pro 250): make unique images for the first 5 minutes (30 scenes = 60 images). After that reuse the channel library (saved backgrounds and cutouts) with a different pairing, movement, side or frame, and add about 20 new images per video. Never show the same background + cutout pair twice in one video.

### 5.2 Movements (choose by script meaning)

`e = 1 - (1 - min(t/1.1, 1))^3` is the ease-out entry. All cutouts also grow 4% slowly over the scene.

| Name | What happens | Centre x | Height (share of 720) | Use when the script says |
|---|---|---|---|---|
| reveal | fades in from light, 85% → 100% | 0.72 | 0.96 | an angel appears, the hook |
| left | slides in from the left | 0.27 | 0.88 | tiredness, a person's story |
| rise | comes up from below | 0.70 - 0.73 | 0.92 - 1.00 | night worry (blue tint 18%), tears (rain streaks) |
| zoom | 65% → 100% toward the viewer | 0.62 | 0.98 | hands, phone, a memory, family |
| right | slides in from the right | 0.76 | 0.96 | Jesus or a helper arrives |
| grow | 55% → 100% over 4 s | 0.33 | 0.95 | protection, Michael over a house |
| fly | crosses the screen left to right with a gentle wave | moving | 0.55 | peace, dove, fear leaving |
| breathe | size 3.5% up and down every 6 s | 0.72 | 0.92 | breathing, hand on heart |
| arch | inside a church-window arch; outside blurred and darkened to 35%; gold 8 px arch line | 0.50 | 0.80 | shepherd, trust, sacred moment |
| open | width 25% → 100%, pulsing warm glow behind, floats | 0.50 | 0.62 | Bible opens, prayer begins |
| up | hands rise from the bottom | 0.50 | 0.82 | closing prayer and CTA |

Arch geometry: semicircle from x = 0.29W to 0.71W starting at y = 40, straight sides down to the bottom.

**Extra channel frames** (use on 1 or 2 scenes per 12, same method as the arch: sharp inside the shape, outside blurred and darkened to 35%, gold 8 px line). These are not in the reference code yet.

| Frame | Geometry (1280 x 720) |
|---|---|
| arch | as above |
| round | circle, diameter 620, centre (640, 360) |
| oval | ellipse 560 x 660, centre (640, 360) |
| photo frame | rectangle 760 x 560, centred, 18 px cream border, tilted 2 degrees |
| parchment | rectangle 800 x 560, centred, torn-paper edge on an old paper texture |
| none | no frame |

**Scene transition:** a warm flash (RGB 255,236,200) from 75% to 0% in the first 0.4 s of each new scene.

**Cutout light:** a soft warm halo (RGB 255,214,140, 45%, blurred) behind every cutout except the Bible.

### 5.3 Green screen removal

`alpha = clip((90 - (G - max(R,B))) * 255 / 70, 0, 255)`, then `G = min(G, max(R,B) + 8)` to remove spill, shrink the mask 1 px, blur 0.8 px, crop to the bounding box. Use 32-bit integers for this maths (16-bit overflows and leaves black boxes).

## 6. Background and symbols

**Background:** 16:9, 1920 x 1080, photorealistic, warm cinematic light, empty space where the cutout will stand. It never stays still: zoom 1.04 → 1.16 (next scene reversed) with a small sideways pan. Draw frames with sub-pixel crop boxes; ffmpeg zoompan jitters.

**Symbols:** transparent PNGs of Bible, sheep, dove, church, praying hands, candle, angel, yellow heart, sparkle, Latin cross, Orthodox cross, Jesus face sticker (white background removed by flood fill). Two layers of 150 symbols each (15 x 10 grid with jitter), size 34 - 58 px, random tilt ±18°, **20% opacity**. Far layer drifts (-14, -12) px/s, near layer (30, -22) px/s, both wrap around. Emoji font: Segoe UI Emoji on Windows, Noto Color Emoji (size 109) on Linux.

## 7. Image prompt directions

Write prompts in English. Build each from three parts: **subject from the script sentence + channel palette words + fixed suffix**.

**Background suffix (keep exactly):**

```
, photorealistic cinematic background, {channel palette}, soft depth of field, empty space for a foreground character, 16:9, no text, no watermark
```

**Cutout suffix (keep exactly):**

```
, photorealistic, full figure inside the frame with margin on all sides, sharp clean edges, evenly lit, isolated on a flat solid pure green #00FF00 background, no shadow on the background, no green on the subject, no text
```

**Aspect:** people and angels 3:4, hands / face / dove 1:1, Bible or wide objects 4:3.

**Direction rules**

- The picture shows the meaning of that sentence, not only a keyword.
- Say age, hair, clothes, pose and facing direction. No green clothes or objects.
- Michael is male: short hair, golden armor, red cloak, large white wings.
- Keep one consistent face for Jesus, Michael and the recurring viewer character: upload the first good image with `/api/upload-reference` and pass `reference_asset_ids`.
- Reject images with broken hands, extra wings, text or cut-off heads, and generate again.

| Script meaning | Background | Cutout |
|---|---|---|
| Hook, stop scrolling | golden sky, sun rays through heavy clouds | Michael reaching forward |
| Tired soul | dim kitchen at night, one lamp | elderly woman on a chair, head on hand |
| Cannot sleep | dark bedroom, blue moonlight | woman in nightgown, hands clasped |
| Worry for children | table with old family photos | wrinkled hands holding an old phone |
| Tears are seen | rain on a window, warm light | close face, eyes closed, one tear |
| Not alone | country road at sunrise, mist | Jesus reaching out a hand |
| Protect this home | village house, lit windows, stars | Michael with sword pointed down |
| Fear leaves | storm clouds opening over mountains | white dove, wings open |
| Breathe | calm lake at dawn | woman, eyes closed, hand on chest |
| Trust tomorrow | forest path with light beams | Good Shepherd with a lamb |
| Shared prayer | old church with candles | open glowing Bible |
| Amen and subscribe | sunrise over hills | hands pressed in prayer |

## 8. Voice, music and mix

**Voice:** `POST /api/tts`, `provider: "elevenlabs"`, `model_id: "eleven_v4"`, `speed: 0.9`, the channel voice_id. For long scripts split at paragraph ends into pieces of at most 4,000 characters, then join the audio. Cache every paid result so a re-render costs nothing.

**Studio voice chain (ffmpeg):**

```
highpass=f=70,equalizer=f=180:t=q:w=1:g=2,equalizer=f=4500:t=q:w=1:g=2,acompressor=threshold=0.1:ratio=3:attack=15:release=200:makeup=1.5,aecho=0.85:0.8:45|80|130:0.3|0.2|0.12
```

**Music:** almost inaudible, about 22 dB under the voice: gain `0.05` on a track normalised to -18 LUFS, plus sidechain ducking `sidechaincompress=threshold=0.03:ratio=4:release=500`, looped. ElevenChime has no music generator. Appendix C synthesizes only the piano and choir tracks. For channels whose music is harp, strings, drums, flute, cello or pad, ask the user for a royalty-free track; if there is none, use the closer of piano or choir and say so.

**Final loudness:** `loudnorm=I=-16:TP=-1.5`. **No sound effects at all.**

## 9. Production pipeline

1. Script (section 3) and a scene plan: `scenes.json` = list of `{cue, russian_text, bg_prompt, cut_prompt, movement}`. Show to the user, wait for ok.
2. Voice: TTS → `voice.mp3`.
3. Word timings: `POST /api/audio-to-text` → `words[]`.
4. Align script paragraphs with the transcribed words to get each scene's start time.
5. Images: `POST /api/generate-deepai` then poll `POST /api/check-image-job`. Result URLs may be relative (`/storage/...`): prefix `https://elevenchimetts.com` and send the key; send no key to other hosts.
6. Render each scene to its own mp4 (parallel), concatenate.
7. Final ffmpeg pass: logo overlay, captions (ASS), voice chain, music.
8. Quality check (section 11), then deliver.

**Scene plan example**

```json
{"cue": "Ты устала", "russian_text": "Ты устала. Не только телом, но и душой.",
 "bg_prompt": "a dim kitchen at night with a single lamp", "cut_prompt": "a tired elderly woman on a chair, head on hand, side view",
 "movement": "left"}
```

## 10. Topics

- Loneliness: 1 Alone in a full house · 2 Silence at night · 3 Nobody calls · 4 Nobody understands · 5 Feeling forgotten
- Fear: 6 Fear of tomorrow · 7 Cannot sleep · 8 Bad dreams · 9 Anxious heart · 10 Fear of bad news
- Family: 11 Worry for children · 12 Children far away · 13 Quarrels at home · 14 Missing parents · 15 Protection of the home
- Relationships: 16 Broken heart · 17 Betrayal · 18 Gossip behind your back · 19 Envious people · 20 A true companion
- Grief: 21 Losing someone · 22 Life after a partner · 23 Tears · 24 Old memories · 25 Words never said
- Inner life: 26 Guilt · 27 Forgiving yourself · 28 Forgiving others · 29 Letting go of anger · 30 Exhaustion
- Money and work: 31 Money stress · 32 The weight of debt · 33 Job worry · 34 Work without reward · 35 Carrying the household
- Health and age: 36 Courage in illness · 37 A loved one is ill · 38 Growing old · 39 Weakness · 40 Not giving up hope
- Faith: 41 Prayer seems unanswered · 42 Broken trust · 43 Signs · 44 Waiting · 45 Gratitude
- New start: 46 A new day · 47 A new month · 48 Leaving the past · 49 Your own worth · 50 Courage to go on

Each channel starts at its own start number (section 2) and goes on in order, wrapping from 50 back to 1. Do not publish the same topic on two channels on the same day.

## 11. Quality checklist (before showing a video)

- [ ] One frame from every scene checked: no black boxes, green edges, see-through faces or cut heads.
- [ ] Faces are not under captions, logo or subscribe button.
- [ ] Captions match the voice; no broken words; Russian spelling and gender endings correct.
- [ ] Picture matches the sentence being spoken.
- [ ] Music barely audible; no sound effects; no clipping.
- [ ] No promise, threat or donation request in the script.
- [ ] Length matches the request. Tell the user anything that was not checked (for example, not listened to).

## 12. ElevenChime API (essentials)

Base URL `https://elevenchimetts.com`, header `x-api-key: <key>`. Full reference in appendix A.

| Step | Call | Notes |
|---|---|---|
| Voices | `GET /api/elevenlabs-v4-library?language=ru-ru` | free read |
| Voice over | `POST /api/tts` | 1 credit per character; poll `/api/check-tts-job` if `log_id` only |
| Word timings | `POST /api/audio-to-text` | `words[].startMs / endMs`, 0 credits |
| Images | `POST /api/generate-deepai` | `style_id: "nano-banana-2"`, `aspect_ratio` |
| Image status | `POST /api/check-image-job` | `status`, `urls[]` |
| Reference images | `POST /api/upload-reference` | keeps characters consistent |

Handle `429` by waiting for `Retry-After`. `402` = no credits, `403` = plan does not allow: stop and tell the user.

## 13. Honest limits

- Only the 2 minute format has been rendered and approved. 30 - 60 minute videos are untested: make a 2 minute sample for each new channel first.
- The code in appendix B is the reference for the approved look. It is written for the 12 scene sample; make its scene list, script, colours and voice come from `scenes.json` and the channel preset.
- The reference code uses Windows fonts (Arial, Georgia, Segoe UI Emoji). On Linux install equivalents that include Cyrillic.


# Appendix A: full ElevenChime API reference

# ElevenChime Studio — Complete Developer API Reference & Integration Guide

> **AI-Ready Specification:** This Markdown file contains the complete, exact reference for every endpoint, plan tier, parameter, option, response field, error code, and code example across the ElevenChime Studio API.

- **Base URL:** `https://elevenchimetts.com`
- **Authentication:** Include your secret API key in every request header:
  - `x-api-key: ec-xxxxxxxxxxxxxxxxxxxxxxxxxxxx`
  - OR `Authorization: Bearer ec-xxxxxxxxxxxxxxxxxxxxxxxxxxxx`
- **Content-Type:** `application/json` (except `POST /api/voice-clone`, which uses `multipart/form-data`)
- **API Key Management:** Generate, regenerate, or revoke keys at `https://elevenchimetts.com/api-credentials`.

---

## Table of Contents

1. [Authentication & Headers](#1-authentication--headers)
2. [Plan Access Matrix & Rate Limits](#2-plan-access-matrix--rate-limits)
3. [Text-to-Speech (TTS) — All 8 Providers](#3-text-to-speech-tts--all-8-providers)
4. [Check TTS Job Status](#5-check-tts-job-status)
5. [Voice Libraries Discovery](#6-voice-libraries-discovery)
6. [Voice Cloning (Create, Status, List, Delete)](#7-voice-cloning-create-status-list-delete)
7. [Image Generation (Single & Status Polling)](#8-image-generation-single--status-polling)
8. [Stock Resources Search & Download URLs](#10-stock-resources-search--download-urls)
11. [Social Media Downloaders (YouTube, TikTok, Instagram, Facebook, X/Twitter, Pinterest) & Media Proxy](#11-social-media-downloaders-youtube-tiktok-instagram-facebook-xtwitter-pinterest--media-proxy)
12. [Free Tools API (Webcore Plans: Starter, Pro, Enterprise)](#12-free-tools-api-webcore-plans-starter-pro-enterprise)
    - [AI Text Humanizer (`POST /api/bypass-humanize`)](#121-ai-text-humanizer)
    - [YouTube Extractor (`POST / GET /api/yt-extract`)](#122-youtube-extractor-transcript--thumbnail--title--url)
    - [Long Scripts Translator (`POST /api/translate`)](#123-long-scripts-translator)
13. [AI Script Writer & Scene Query Extractor](#13-ai-script-writer--scene-query-extractor)
14. [Account History Logs](#14-account-history-logs)
15. [HTTP Status & Error Codes](#15-http-status--error-codes)

---

## 1. Authentication & Headers

Pass your API key (`ec-...`) on every request:

```http
x-api-key: YOUR_API_KEY
Content-Type: application/json
```

Alternative Bearer header:

```http
Authorization: Bearer YOUR_API_KEY
Content-Type: application/json
```

> **Note:** Valid API keys belonging to an active paid plan automatically bypass browser Turnstile CAPTCHA checks and guest rate limits.

---

## 2. Plan Access Matrix & Rate Limits

| Plan Tier | API Access Level | Monthly / Quarterly Credits | Max Chars / Request | Parallel Jobs | Cloned Voice Slots | Daily Image Limit | Unlocked Endpoints |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **Free** | None (Web Only) | 0 | 5,000 | 1 | 0 | 5 | Web Dashboard only |
| **Lite** | None (Web Only) | 1M / 2M | 20,000 | 1 | 5 (10 Speechify) | 50 | Web Dashboard only |
| **Image Boost (`img_1k`, `img_2k`, `img_3k`)** | `image_only` | 0 | 0 | 1 | 0 | 1,000 / 2,000 / 3,000 | Single Image Generation + Status + History |
| **Stock Resources (`stock_resources`)** | `stock_only` | 0 | 0 | 1 | 0 | 0 | Stock Search (Getty, Storyblocks, Pexels, Unsplash, Pixabay, SoundCloud), Storyblocks Qualities, Getty Download URL, AI Studios Download URL, Stock Download Proxy, History (Stock API Only) |
| **Starter** *(Webcore)* | `full` | 4M / 6M | 30,000 | 1 | 15 | 100 (`seedream-4-5`, `mai-image-2-6`) | **ALL Core APIs:** All 8 TTS Providers, Voice Clone, Single Image Gen, Social Media Downloaders (YT/TT/IG/FB/X/Pinterest), Audio to Text (STT), Free Tools API (Humanizer, YT Extractor, Translator), AI Script Writer, History *(Stock API requires separate Stock Resources plan)* |
| **Pro** *(Webcore)* | `full` | 8M / 14M | 40,000 | 3 | 30 | 250 (`seedream-4-5`, `mai-image-2-6`, `nano-banana`, `nano-banana-2`, `nano-banana-2-1`, `nano-banana-2-lite`) | **ALL Core APIs** (same full access as Starter, higher limits & Pro image models) |
| **Enterprise** *(Webcore)* | `full` | **Unlimited (0 credit cost)** | 60,000 | 4 | 60 | 600 (**ALL 13 models**) | **ALL Core APIs** with Unlimited TTS & all 12 Image models |

### API Rate Limits (Sliding 60s Window)

| Plan Tier | Generation / Action Limit | Read / Status / Search Limit |
| :--- | :--- | :--- |
| **Free / Lite** | `5 req/min` | `30 req/min` |
| **Starter** | `10 req/min` | `100 req/min` |
| **Pro** | `20 req/min` | `150 req/min` |
| **Enterprise** | `30 req/min` | `200 req/min` |
| **Image Studio Boost** | `50 req/min` | `200 req/min` |
| **Stock Resources** | `90 req/min` | `90 req/min` |
| **Guest / Unauthenticated IP** | `15 req/min` | `15 req/min` |

> **Headers & 429 Handling:** Every API response includes `X-RateLimit-Limit`, `X-RateLimit-Remaining`, and `X-RateLimit-Reset`. Exceeding the limit returns HTTP `429 Too Many Requests` with a `Retry-After` header (in seconds). **API key (`x-api-key`) requests use per-minute API rate limits only** — concurrent job limits (`max_jobs`, single active image/music job) apply strictly to Dashboard Web UI sessions.

---

## 3. Text-to-Speech (TTS) — All 8 Providers

**Endpoint:** `POST https://elevenchimetts.com/api/tts`  
**Plan Required:** `Starter`, `Pro`, or `Enterprise` (`full`)  
**Credit Cost:** `1 credit per character` (`0 credits` on Enterprise or when a provider is in Admin Free Mode).

### Request Parameters (`application/json`)

| Parameter | Type | Required | Description & Allowed Options |
| :--- | :--- | :--- | :--- |
| `provider` | `string` | **Yes** | One of: `speechify`, `elevenlabs` (Official, AI Studios & cloned voices), `amazon`, `google`, `deepbrainai`, `notegpt`, `minimax`, `alpha`. |
| `text` | `string` | **Yes** | Script to synthesize (up to plan `max_chars`; `voiceai` capped at 1,000 chars). |
| `voice_id` | `string` | **Yes** | Voice ID from the provider's Voice Library endpoint or `GET /api/voices` (for cloned voices). |
| `model_id` | `string` | No | **ElevenLabs models:** `eleven_v4`, `eleven_v4_turbo`, `eleven_v3` *(default)*, `eleven_v3_conversational`, `eleven_multilingual_v2`, `eleven_flash_v2_5`, `eleven_flash_v2`, `eleven_turbo_v2_5`, `eleven_turbo_v2`, `eleven_multilingual_v1`, `eleven_monolingual_v1`, `eleven_english_sts_v2`.<br>**MiniMax models:** `speech-2.8-hd` *(default)*, `speech-2.6-hd`, `speech-02-hd`, `speech-02-turbo`, `speech-02-hd-preview`, `speech-02-turbo-preview`, `speech-01-hd`, `speech-01-turbo`, `speech-01-240228`, `speech-01-240228-turbo`. |
| `speed` | `number` | No | Speech speed multiplier (default `1.0`; supported range `0.7`–`1.2` for ElevenLabs, ElevenLabs v4, MiniMax, Microsoft). |
| `stability` | `number` | No | `elevenlabs`: `0.0`–`1.0` (default `0.5`). |
| `similarity_boost` | `number` | No | `elevenlabs`: `0.0`–`1.0` (default `0.75`). |
| `style` | `number` | No | `elevenlabs`: `0.0`–`1.0` (default `0.0`). |
| `speaker_boost` | `boolean` | No | `elevenlabs`: default `true`. |
| `emotion` | `string` | No | `minimax` only: `neutral`, `happy`, `sad`, `angry`, `fearful`, `disgusted`, `surprised`. |
| `prompt` / `alpha_prompt` | `string` | No | `alpha` only: Custom delivery, emotion, accent, and pacing prompt (defaults to clear authoritative German-accented narration). Alpha TTS also supports inline `[emotion]` tags in `text`, 3,000-char chunking for English (1,500 chars for other languages), and 23 languages (`English` + 22 others). |
| `pitch` | `number` | No | `microsoft` only: `0.5`–`1.5` (default `1.0`). |
| `async` | `boolean` | No | Optional. Set `true` to queue in background and return `log_id` immediately for polling via `POST /api/check-tts-job`. |

### Synchronous Response Example (`200 OK`)

```json
{
  "success": true,
  "log_id": 1042,
  "audio_url": "https://dl.dropboxusercontent.com/.../tts_audio.wav?raw=1",
  "cost": 58,
  "remaining_credits": 999942
}
```

### Code Examples

**cURL:**
```bash
curl -X POST "https://elevenchimetts.com/api/tts" \
  -H "x-api-key: YOUR_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "provider": "elevenlabs",
    "voice_id": "VOICE_ID_HERE",
    "text": "Hello! This audio was generated using the Developer API.",
    "model_id": "eleven_v3",
    "speed": 1.0,
    "stability": 0.5,
    "similarity_boost": 0.75,
    "style": 0.0,
    "speaker_boost": true
  }'
```

**Python:**
```python
import requests

res = requests.post(
    "https://elevenchimetts.com/api/tts",
    headers={"x-api-key": "YOUR_API_KEY"},
    json={
        "provider": "minimax",
        "voice_id": "VOICE_ID_HERE",
        "text": "Welcome to our studio!",
        "model_id": "speech-2.8-hd",
        "emotion": "happy",
        "speed": 1.0,
    },
).json()
print(res["audio_url"])
```

**Python (Alpha TTS with Custom Delivery Prompt & Inline Emotions):**
```python
import requests

res = requests.post(
    "https://elevenchimetts.com/api/tts",
    headers={"x-api-key": "YOUR_API_KEY"},
    json={
        "provider": "alpha",
        "voice_id": "puck",
        "text": "[warmly] Welcome! [excited] Alpha TTS supports 23 languages and custom delivery prompts.",
        "prompt": "Speak with genuine warmth and friendliness, with a light Spanish accent.",
    },
).json()
print(res["audio_url"])
```

### Alpha TTS Full Guide (`provider: "alpha"`)
- **Voice IDs:** Fetch the 30 expressive voices (`zephyr`, `puck`, `charon`, `kore`, `fenrir`, etc.) from `GET /api/alpha-tts-voices`.
- **Supported Languages (23):** English, Arabic, Bangla, Dutch, French, German, Hindi, Indonesian, Italian, Japanese, Korean, Marathi, Polish, Portuguese, Romanian, Russian, Spanish, Tamil, Telugu, Thai, Turkish, Ukrainian, Vietnamese.
- **Chunking:** Automatically splits English scripts into 3,000-character chunks and non-English scripts into 1,500-character chunks, synthesized concurrently and merged seamlessly into `.wav`.
- **Custom Prompts & Inline Tags:** Pass `prompt` (or `alpha_prompt`) to control accent, tone, and pacing, and optionally include `[emotion]` tags directly in `text`.

---

## 5. Check TTS Job Status

**Endpoint:** `POST https://elevenchimetts.com/api/check-tts-job`  
**Body:** `{ "log_id": 1042 }`

Returns `status`: `"running"` | `"ready"` (with `audio_url`) | `"failed"`.

---

## 6. Voice Libraries Discovery

**Plan Required:** Active API key (`Starter`, `Pro`, or `Enterprise`).

| Provider | Method & Endpoint | Query Parameters |
| :--- | :--- | :--- |
| **Speechify** | `GET /api/library-voices?provider=speechify` | `search`, `gender`, `language` |
| **NoteGPT** | `GET /api/library-voices?provider=notegpt` | `search`, `gender` |
| **ElevenLabs** | `GET /api/elevenlabs-library` | `page`, `size`, `search_query`, `gender`, `language` |
| **ElevenLabs v4** | `GET /api/elevenlabs-v4-library` | `page`, `size` (1–100, default 36), `search`, `gender`, `language`, `age`, `scenario`, `character` |
| **MiniMax (Hailuo)** | `GET /api/minimax-library` | `page`, `size`, `search_query`, `gender`, `language` |
| **Microsoft TTS** | `GET /api/microsoft-library` | `page`, `size`, `search`, `gender`, `language`, `age`, `scenario`, `character` |
| **Alpha TTS** | `GET /api/alpha-tts-voices` | `page`, `size`, `search`, `gender`, `locale`, `age`, `use_case` |
| **Voice AI** | `GET /api/voice-ai-library` | `page`, `size`, `search`, `language` |

---

## 7. Voice Cloning (Create, Status, List, Delete)

### 7.1 Clone a Voice
- **Endpoint:** `POST https://elevenchimetts.com/api/voice-clone`
- **Content-Type:** `multipart/form-data`
- **Plan Required:** `Starter` (15 slots), `Pro` (30 slots), `Enterprise` (60 slots).

| Form Field | Type | Required | Description |
| :--- | :--- | :--- | :--- |
| `label` | `string` | **Yes** | Display name for the cloned voice. |
| `file` | `file` | **Yes** | Audio sample (`.wav` or `.mp3`, 12s–120s). |
| `remove_noise` | `string` | No | `"true"` *(default)* or `"false"`. |

Returns `{ "success": true, "log_id": 2055 }`.

### 7.2 Check Voice Clone Job Status
- **Endpoint:** `POST https://elevenchimetts.com/api/check-job-status`
- **Body:** `{ "log_id": 2055 }`
- **Response:** `{ "status": "processing" | "zipping" | "ready" | "failed", "url": "...", "details": "..." }`

### 7.3 List My Cloned Voices
- **Endpoint:** `GET https://elevenchimetts.com/api/voices`
- Returns `{ "success": true, "count": N, "data": [{ "id", "name", "voice_id", "provider": "elevenlabs", "preview_url", "created_at" }] }`.
- Use the returned `voice_id` with `provider: "elevenlabs"` in `POST /api/tts`.

### 7.4 Delete Cloned Voice
- **Endpoint:** `DELETE https://elevenchimetts.com/api/voice/{voice_id}` (accepts numeric `id` or string `voice_id`).

### 7.5 My Favorite Voices (List & Toggle)
- **List Endpoint:** `GET https://elevenchimetts.com/api/voice-favorites` *(optional query: `?provider=speechify|elevenlabs|amazon|google|deepbrainai|minimax|alpha|notegpt`)*
- **Response (`200 OK`):** `{ "success": true, "data": [{ "id", "provider", "voice_id", "voice_name", "gender", "locale", "avatar_url", "preview_url" }] }`.
- **Toggle Endpoint:** `POST https://elevenchimetts.com/api/voice-favorites/toggle` with JSON `{ "provider": "elevenlabs", "voice_id": "...", "voice_name": "..." }` -> returns `{ "success": true, "is_favorite": true | false }`.

**Python:**
```python
import requests

res = requests.get(
    "https://elevenchimetts.com/api/voice-favorites",
    headers={"x-api-key": "YOUR_API_KEY"},
).json()
for v in res["data"]:
    print(v["provider"], v["voice_name"], v["voice_id"])
```

---

## 8. Image Generation (Single, Reference Upload & Status Polling)

### 8.0 Upload & Manage Reference Assets (Reuse by Asset ID)
- **Upload Endpoint:** `POST https://elevenchimetts.com/api/upload-reference`
- **List Assets:** `GET https://elevenchimetts.com/api/reference-assets`
- **Delete Single Asset:** `DELETE https://elevenchimetts.com/api/reference-assets/<asset_id>`
- **Bulk / Clear All Assets:** `POST https://elevenchimetts.com/api/reference-assets/delete` with `{"ids": [12, 15]}` or `{"delete_all": true}`
- **Plan Required:** Any active API plan (`Starter`, `Pro`, `Enterprise`, `Image Studio Boost`).
- **Purpose:** Upload 1–16 reference images to VisualGPT CDN **once**. Each image is saved to your personal asset library with an `id` and `url`. Pass `reference_asset_ids: [12, 15]` (or `reference_images: [url]`) in `POST /api/generate-deepai` without re-uploading on every request.

| Input Format | Field | Description |
| :--- | :--- | :--- |
| `multipart/form-data` | `file` or `files` | One or more image files (JPG, PNG, WEBP, max 10MB each, max 16). |
| `application/json` | `image` or `images` | Image URL(s) or base64 `data:image/...` URI(s). |

**Example Response:**
```json
{
  "success": true,
  "url": "https://cdn.static-boost.com/visualgpt/upload-file/2026-12/14/uuid.png",
  "path": "/visualgpt/upload-file/2026-12/14/uuid.png",
  "urls": ["https://cdn.static-boost.com/visualgpt/upload-file/2026-12/14/uuid.png"],
  "paths": ["/visualgpt/upload-file/2026-12/14/uuid.png"],
  "assets": [
    {
      "id": 12,
      "filename": "character.png",
      "url": "https://cdn.static-boost.com/visualgpt/upload-file/2026-12/14/uuid.png",
      "path": "/visualgpt/upload-file/2026-12/14/uuid.png",
      "created_at": "2026-12-14T08:30:00"
    }
  ]
}
```

### 8.1 Start Image Generation
- **Endpoint:** `POST https://elevenchimetts.com/api/generate-deepai`
- **Plan Required:** `Starter`, `Pro`, `Enterprise`, or `Image Studio Boost` (`img_1k` / `img_2k` / `img_3k`).

| Parameter | Type | Required | Description & Allowed Options |
| :--- | :--- | :--- | :--- |
| `prompt` | `string` | **Yes** | Detailed text prompt. |
| `style_id` | `string` | **Yes** | **Free / Lite / Starter:** `nano-banana-2`, `mai-image-2-6`<br>**Pro / Enterprise / Image Boost:** ALL 13 models including `nano-banana`, `nano-banana-2-1`, `nano-banana-3`, `nano-banana-2-lite`, `seedream-4-5`, `gpt-image-2`, `gpt-image-2-5`, `gpt-image-2-6`, `ideogram`, `minimax`, `recraft-v4`. |
| `aspect_ratio` | `string` | No | `16:9` *(default)*, `4:3`, `1:1`, `3:4`, `9:16`. |
| `resolution` | `string` | No | Default `"2k"`. |
| `upscale_4x` | `boolean` | No | Set `true` for 4x (4K) upscaling (default `false`). |
| `speed` | `string` | No | Default `"relaxed"`. |
| `reference_asset_ids` | `array` | No | Array of saved reference asset IDs from `POST /api/upload-reference` or `GET /api/reference-assets` (e.g. `[12, 15]`). |
| `reference_images` | `array` | No | Array of reusable CDN URLs, asset IDs, image URLs, or base64 data URIs. Max: **16** (`gpt-image-2-6`), **14** (`nano-banana-3`), **10** (`nano-banana-2-1`), **4** (`nano-banana`, `nano-banana-2-lite`, `gpt-image-2`, `gpt-image-2-5`), **2** (`nano-banana-2`). |
| `gpt26_mode` | `string` | No | For `gpt-image-2-5` & `gpt-image-2-6`: `"sunburst"` *(default)* or `"flare"`. |
| `gpt26_bg` | `string` | No | For `gpt-image-2-6` & `nano-banana-3`: `"auto"`, `"opaque"`, or `"transparent"`. |
| `gpt26_output_format` | `string` | No | For `gpt-image-2-6`: `"png"` or `"svg"`. |

Returns `{ "success": true, "log_id": 3010 }`.

### 8.2 Check Image Status
- **Endpoint:** `POST https://elevenchimetts.com/api/check-image-job`
- **Body:** `{ "log_id": 3010 }`
- **Ready Response:** `{ "status": "ready", "urls": ["https://..."], "style_id": "...", "aspect_ratio": "16:9", "image_remaining": 49 }`

---

## 10. Stock Resources Search & Download URLs

**Plan Required:** Active `Stock Resources`, `Starter`, `Pro`, or `Enterprise` (Note: `/api/stock/download` requires `Stock Resources`; `/api/stock/search`, `/api/stock/storyblocks-qualities`, `/api/stock/getty-download-url`, and `/api/stock/aistudios-download-url` work on `Stock Resources` and `Starter/Pro/Enterprise`).

### 10.1 Search Stock Media
- **Endpoint:** `GET` or `POST` `https://elevenchimetts.com/api/stock/search`

| Parameter | Type | Required | Allowed Options |
| :--- | :--- | :--- | :--- |
| `query` | `string` | **Yes** | Search keyword or scene phrase. |
| `mediaType` | `string` | No | `image` *(default)*, `video`, or `audio`. |
| `provider` | `string` | No | **Images:** `GettyOfficial_Editorial`, `GettyOfficial_Creative`, `Getty` *(default)*, `Pexels`, `Unsplash`, `Pixabay`.<br>**Videos:** `Storyblocks`, `Getty` *(default)*, `Pexels`, `Pixabay`.<br>**Audio:** `Getty`, `SoundCloud` *(returns direct `url` / `previewUrl` and `duration`)*. |
| `orientation` | `string` | No | `landscape` *(default)*, `portrait`, `any`. |
| `sort` | `string` | No | For Getty Official: `best` *(default)*, `newest`, `oldest`, `mostpopular`. |
| `page` | `integer` | No | Default `1`. |
| `page_size` | `integer` | No | `1`–`50` (default `30`). |

### 10.2 Storyblocks Qualities
- **Endpoint:** `GET` or `POST` `https://elevenchimetts.com/api/stock/storyblocks-qualities`
- **Parameter:** `id` *(required)* — Storyblocks video ID.
- **Returns:** `qualities` map (e.g. `"4K (2160P)"`, `"1080P (FHD)"`, `"720P (HD)"`) with direct signed MP4/MOV URLs.

### 10.3 Getty Asset Download URL
- **Endpoint:** `GET` or `POST` `https://elevenchimetts.com/api/stock/getty-download-url`
- **Parameters:** `id` *(required)*, `mediaType` (`image` *(default)* | `video`).
- **Returns:** `{ "success": true, "download_url": "https://..." }`.

### 10.4 Pixabay & SoundCloud Download URL
- **Endpoint:** `GET` or `POST` `https://elevenchimetts.com/api/stock/aistudios-download-url`
- **Parameters:** `id` *(required)*, `provider` (`Pixabay` | `SoundCloud`), `mediaType` (`image` *(default)* | `video` | `audio`).
- **Returns:** `{ "success": true, "provider": "Pixabay", "mediaType": "image", "download_url": "https://..." }`.

---

## 11. Social Media Downloaders (YouTube, TikTok, Instagram, Facebook, X/Twitter, Pinterest) & Media Proxy

**Plan Required:** Active **Starter, Pro, or Enterprise** (Webcore Plans — `full` API access). Not included in the Stock Resources plan.

All six platform endpoints accept both `POST` (`application/json` or form data) and `GET` (query params). Every successful response also includes signed same-origin attachment links (`proxy_download_url`, `proxy_expires_in: 7200` seconds = 2 hours) powered by `GET /api/media/download`.

### 11.1 YouTube Video & Audio Downloader
- **Endpoint:** `POST` or `GET` `https://elevenchimetts.com/api/youtube-downloader`
- **Resolve Specific Format:** `POST` or `GET` `https://elevenchimetts.com/api/youtube-downloader/download`

| Parameter | Type | Required | Description |
| :--- | :--- | :--- | :--- |
| `url` | `string` | **Yes** | Any YouTube video/shorts URL. |
| `download_type` | `string` | No | `"video_audio"` *(default)* or `"audio_only"`. Controls the default `download_url` / `proxy_download_url`. |
| `format` | `string` | No | Optional quality format (`"1080p"`, `"720p"`, `"480p"`, `"360p"`, `"240p"`, `"144p"`, `"audio"`). Required on `/api/youtube-downloader/download`. |

**Response Fields (`/api/youtube-downloader`):**
- `success` (`boolean`), `platform` (`"youtube"`), `provider` (`"downloader.im"`), `video_id` (`string`), `source_url` (`string`)
- `title` (`string`), `thumbnail` (`string`), `thumbnail_proxy_url` (`string`), `thumbnails` (`object` with `maxres`, `high`, `medium`), `duration` (`number` in seconds), `uploader` (`string`)
- `selected_format` (`string`), `filename` (`string`), `download_url` (`string`), `proxy_download_url` (`string`, relative signed `/api/media/download?...` path), `proxy_expires_in` (`7200`)
- `formats` (`array` of objects): available qualities (`format`, `format_id`, `ext`, `resolution`, `height`, `mode` [`"video_audio"` | `"audio_only"`], `kind`, `filesize`, `filesizeBytes`, `audio_label`, `is_original`).

**Response Fields (`/api/youtube-downloader/download`):**
- `success`, `platform` (`"youtube"`), `format`, `title`, `filename`, `download_url`, `proxy_download_url`, `proxy_expires_in`.

### 11.2 TikTok Video & Audio Downloader (No Watermark HD)
- **Endpoint:** `POST` or `GET` `https://elevenchimetts.com/api/tiktok-downloader`
- **Parameters:** `url` *(required)* — TikTok video URL.

**Response Fields:**
- `success`, `platform` (`"tiktok"`), `title`, `author`
- `hd_url`, `watermark_free_url`, `download_url`, `proxy_download_url`, `proxy_expires_in`
- `music_url`, `music_proxy_url` (original audio MP3)
- `cover`, `cover_proxy_url` (thumbnail cover JPG)

### 11.3 Instagram Downloader (Reels, Videos, Photos & Carousels)
- **Endpoint:** `POST` or `GET` `https://elevenchimetts.com/api/instagram-downloader`
- **Parameters:** `url` *(required)* — Instagram `/reel/...`, `/p/...`, or `/tv/...` URL (tracking query params are stripped automatically).

**Response Fields:**
- `success`, `platform` (`"instagram"`), `shortcode`, `title`, `media_type` (`"video"` | `"image"`)
- `download_url`, `proxy_download_url`, `proxy_expires_in`, `video_url`, `photo_url`
- `total_items` (`integer`)
- `items` (`array`): each item has `index` (1-based), `type` (`"video"` | `"image"`), `ext` (`"mp4"` | `"jpg"`), `quality`, `download_url`, `proxy_url`, `proxy_download_url`, `preview`.

### 11.4 Facebook Video & Reel Downloader (HD / SD / Image)
- **Endpoint:** `POST` or `GET` `https://elevenchimetts.com/api/facebook-downloader`
- **Parameters:** `url` *(required)* — Public Facebook video, Watch, or Reel URL.

**Response Fields:**
- `success`, `platform` (`"facebook"`), `title`, `media_type` (`"video"` | `"image"`)
- `hd_url`, `hd_proxy_url`, `sd_url`, `sd_proxy_url`, `image_url`, `image_proxy_url`
- `download_url`, `proxy_download_url`, `proxy_expires_in`

### 11.5 X (Twitter) Video & Multi-Photo Downloader
- **Endpoint:** `POST` or `GET` `https://elevenchimetts.com/api/twitter-downloader` *(alias: `/api/x-downloader`)*
- **Parameters:** `url` *(required)* — X / Twitter status URL (`https://x.com/.../status/...`).

**Response Fields:**
- `success`, `platform` (`"twitter"`), `title`, `caption`, `media_type` (`"video"` | `"image"` | `"carousel"`), `thumbnail`, `duration`, `total_items`
- `download_url`, `proxy_download_url`, `proxy_expires_in`
- `items` (`array`): each item has `index`, `type` (`"video"` | `"image"`), `ext` (`"mp4"` | `"jpg"`), `quality`, `width`, `height`, `duration`, `download_url`, `proxy_download_url`, `thumbnail`.

### 11.6 Pinterest Video & Image Downloader
- **Endpoint:** `POST` or `GET` `https://elevenchimetts.com/api/pinterest-downloader`
- **Parameters:** `url` *(required)* — Pinterest pin URL (`https://www.pinterest.com/pin/.../`).

**Response Fields:**
- `success`, `platform` (`"pinterest"`), `title`, `caption`, `media_type` (`"video"` | `"image"` | `"carousel"`), `thumbnail`, `duration`, `total_items`
- `download_url`, `proxy_download_url`, `proxy_expires_in`
- `items` (`array`): each item has `index`, `type` (`"video"` | `"image"`), `ext` (`"mp4"` | `"jpg"`), `quality`, `width`, `height`, `duration`, `download_url`, `proxy_download_url`, `thumbnail`.

### 11.7 Signed Media Download Proxy
- **Endpoint:** `GET https://elevenchimetts.com/api/media/download?u=...&e=...&s=...&name=...`
- **Auth:** HMAC signature `s` + expiration `e` (valid for 2 hours). No `x-api-key` header required when fetching a generated `proxy_download_url` directly; streams with `Content-Disposition: attachment`.

**Python Example (All 6 Platforms):**
```python
import requests

BASE = "https://elevenchimetts.com"
HEADERS = {"x-api-key": "YOUR_API_KEY"}

# Example: YouTube
yt = requests.post(
    f"{BASE}/api/youtube-downloader",
    headers=HEADERS,
    json={"url": "https://www.youtube.com/watch?v=jNQXAC9IVRw", "download_type": "video_audio"}
).json()

print("Title:", yt["title"])
print("Formats:", len(yt["formats"]))

# Download via signed same-origin proxy
if yt.get("proxy_download_url"):
    data = requests.get(BASE + yt["proxy_download_url"]).content
    with open("youtube_video.mp4", "wb") as f:
        f.write(data)
```

---

## 12. Free Tools API (Webcore Plans: Starter, Pro, Enterprise)

> **Plan Required:** Active **Starter**, **Pro**, or **Enterprise** plan (`full` API access). All Free Tools API calls deduct **0 credits**.

### 12.1 AI Text Humanizer

Transform robotic or AI-generated text into natural, human-sounding prose designed to bypass AI detectors.

- **Endpoint:** `POST https://elevenchimetts.com/api/bypass-humanize`

#### Request Parameters (`application/json`)

| Parameter | Type | Required | Default | Description & Allowed Options |
| :--- | :--- | :--- | :--- | :--- |
| `text` | `string` | **Yes** | — | Source text to rewrite/humanize. |
| `style` | `string` | No | `"standard"` | One of 8 styles: `standard`, `academic`, `simple`, `flowing`, `informal`, `formal`, `expand`, `shorten`. |
| `ultra` | `boolean` | No | `true` | `true` enables deep anti-detector rewriting pass; `false` for lighter rewriting. |

#### Response (`200 OK`)

```json
{
  "success": true,
  "text": "AI is reshaping how modern software gets built every day.",
  "style": "standard",
  "ultra": true,
  "word_count": 10
}
```

#### Code Examples

**cURL:**
```bash
curl -X POST "https://elevenchimetts.com/api/bypass-humanize" \
  -H "x-api-key: YOUR_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "text": "Artificial intelligence is transforming modern software development rapidly.",
    "style": "academic",
    "ultra": true
  }'
```

**Node.js:**
```javascript
const res = await fetch("https://elevenchimetts.com/api/bypass-humanize", {
  method: "POST",
  headers: { "x-api-key": "YOUR_API_KEY", "Content-Type": "application/json" },
  body: JSON.stringify({
    text: "Artificial intelligence is transforming modern software development rapidly.",
    style: "standard",
    ultra: true
  })
});
console.log(await res.json());
```

**Python:**
```python
import requests

res = requests.post(
    "https://elevenchimetts.com/api/bypass-humanize",
    headers={"x-api-key": "YOUR_API_KEY"},
    json={
        "text": "Artificial intelligence is transforming modern software development rapidly.",
        "style": "flowing",
        "ultra": True,
    },
).json()
print(res["text"])
```

### 12.1.5 Audio to Text Transcription (STT)
- **Endpoint:** `POST https://elevenchimetts.com/api/audio-to-text` *(alias: `/api/free-tools/audio-to-text`)*
- **Auth:** `x-api-key` (`Starter`, `Pro`, or `Enterprise` — 0 credits deducted)
- **Body:** Either `multipart/form-data` with `audio` (or `file`, max 150 MB: `.mp3`, `.wav`, `.m4a`, `.ogg`, `.flac`, `.webm`, `.aac`, `.mp4`) OR `application/json` with `{ "audio_url": "https://..." }`.

**Response (`200 OK`):**
```json
{
  "success": true,
  "text": "Tonight, before you go to bed...",
  "words": [
    { "text": "Tonight,", "startMs": 240, "endMs": 600, "confidence": 0.8833008 },
    { "text": "before", "startMs": 600, "endMs": 840, "confidence": 1 }
  ],
  "srt": "1\n00:00:00,240 --> 00:00:03,600\nTonight, before you go to bed...\n",
  "vtt": "WEBVTT\n\n1\n00:00:00.240 --> 00:00:03.600\nTonight, before you go to bed...\n",
  "duration_seconds": 1494.63,
  "word_count": 2450,
  "char_count": 13420,
  "metadata": {
    "codec": "pcm-s16",
    "duration": 1494.6278,
    "fileSize": 131826216,
    "kind": "audio",
    "mimeType": "audio/wav"
  }
}
```

**Python (`multipart/form-data`):**
```python
import requests

with open("sample.wav", "rb") as f:
    res = requests.post(
        "https://elevenchimetts.com/api/audio-to-text",
        headers={"x-api-key": "YOUR_API_KEY"},
        files={"audio": f},
    ).json()
print(res["text"])
print(res["words"][:5])
with open("transcript.srt", "w", encoding="utf-8") as s:
    s.write(res["srt"])
```

### 12.2 YouTube Extractor (Transcript + Thumbnail + Title + URL)

Extract the full transcript (all languages & modes), title, canonical URL, embed URL, and all thumbnail sizes from any YouTube video.

- **Endpoint:** `POST` or `GET` `https://elevenchimetts.com/api/yt-extract`

#### Request Parameters

| Parameter | Type | Required | Description |
| :--- | :--- | :--- | :--- |
| `url` | `string` | **Yes** | YouTube URL (`watch?v=...`, `youtu.be/...`, `youtube.com/shorts/...`, `youtube.com/live/...`) or 11-character video ID. |

#### Response Fields (`200 OK`)

| Field | Type | Description |
| :--- | :--- | :--- |
| `success` | `boolean` | `true` on success. |
| `video_id` | `string` | 11-character YouTube video ID. |
| `url` | `string` | Canonical YouTube watch URL (`https://www.youtube.com/watch?v=...`). |
| `title` | `string` | Video title (automatically falls back to YouTube oEmbed if upstream omits metadata). |
| `embed_url` | `string` | YouTube embed URL (`https://www.youtube.com/embed/...`). |
| `thumbnail` | `string` | Best-resolution thumbnail URL (`maxres` / `standard` / `high` / `medium`). |
| `thumbnails` | `object` | Map of available thumbnail URLs by resolution (`maxres`, `high`, `medium`, `default`, etc.). |
| `transcript_lang` | `string \| null` | Primary selected language code (prefers `"en"` if available). |
| `transcript` | `string` | Full combined plain-text transcript for `transcript_lang`. |
| `transcripts` | `object` | Nested map `{ lang_code: { mode: "full text..." } }` (e.g. `en -> default / auto`). |
| `word_count` | `integer` | Word count of `transcript`. |
| `data` | `object` | Raw upstream payload (includes timestamped subtitle segments). |

#### Example Response

```json
{
  "success": true,
  "video_id": "jNQXAC9IVRw",
  "url": "https://www.youtube.com/watch?v=jNQXAC9IVRw",
  "title": "Me at the zoo",
  "embed_url": "https://www.youtube.com/embed/jNQXAC9IVRw",
  "thumbnail": "https://i.ytimg.com/vi/jNQXAC9IVRw/maxresdefault.jpg",
  "thumbnails": {
    "maxres": "https://i.ytimg.com/vi/jNQXAC9IVRw/maxresdefault.jpg",
    "high": "https://i.ytimg.com/vi/jNQXAC9IVRw/hqdefault.jpg",
    "medium": "https://i.ytimg.com/vi/jNQXAC9IVRw/mqdefault.jpg"
  },
  "transcript_lang": "en",
  "transcript": "All right, so here we are, in front of the elephants...",
  "transcripts": {
    "en": {
      "auto": "All right, so here we are, in front of the elephants..."
    }
  },
  "word_count": 39
}
```

#### Code Examples

**cURL:**
```bash
curl -X POST "https://elevenchimetts.com/api/yt-extract" \
  -H "x-api-key: YOUR_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "https://www.youtube.com/watch?v=jNQXAC9IVRw"}'
```

**Python:**
```python
import requests

res = requests.post(
    "https://elevenchimetts.com/api/yt-extract",
    headers={"x-api-key": "YOUR_API_KEY"},
    json={"url": "https://www.youtube.com/watch?v=jNQXAC9IVRw"},
).json()
print(res["title"], res["url"], res["thumbnail"])
print(res["transcript"])
```

---

### 12.3 Long Scripts Translator

Translate massive scripts, YouTube transcripts, and long-form documents across 100+ languages with automatic paragraph-aware chunking (no character limit failures or broken sentences).

- **Endpoint:** `POST https://elevenchimetts.com/api/translate`

#### Request Parameters (`application/json`)

| Parameter | Type | Required | Default | Description |
| :--- | :--- | :--- | :--- | :--- |
| `text` | `string` | **Yes** | — | Text or long script of any length to translate. |
| `source_lang` | `string` | No | `"auto"` | `"auto"` for automatic language detection, or any ISO code below. |
| `target_lang` | `string` | No | `"en"` | Target ISO language code from the supported list below. |

#### Supported Language Codes

- **Common:** `auto` *(source only)*, `en` (English), `ur` (Urdu), `ar` (Arabic), `hi` (Hindi), `es` (Spanish), `fr` (French), `de` (German), `pt` (Portuguese), `zh-CN` (Chinese Simplified), `zh-TW` (Chinese Traditional), `ja` (Japanese), `ko` (Korean), `ru` (Russian), `it` (Italian), `tr` (Turkish), `bn` (Bengali), `id` (Indonesian), `fa` (Persian), `ps` (Pashto), `pa` (Punjabi), `sd` (Sindhi).
- **Full ISO Code List:** `af`, `sq`, `am`, `ar`, `hy`, `az`, `eu`, `be`, `bn`, `bs`, `bg`, `ca`, `ceb`, `ny`, `zh-CN`, `zh-TW`, `co`, `hr`, `cs`, `da`, `nl`, `en`, `eo`, `et`, `tl`, `fi`, `fr`, `fy`, `gl`, `ka`, `de`, `el`, `gu`, `ht`, `ha`, `haw`, `iw`, `hi`, `hmn`, `hu`, `is`, `ig`, `id`, `ga`, `it`, `ja`, `jw`, `kn`, `kk`, `km`, `rw`, `ko`, `ku`, `ky`, `lo`, `la`, `lv`, `lt`, `lb`, `mk`, `mg`, `ms`, `ml`, `mt`, `mi`, `mr`, `mn`, `my`, `ne`, `no`, `ps`, `fa`, `pl`, `pt`, `pa`, `ro`, `ru`, `sm`, `gd`, `sr`, `st`, `sn`, `sd`, `si`, `sk`, `sl`, `so`, `es`, `su`, `sw`, `sv`, `tg`, `ta`, `te`, `th`, `tr`, `uk`, `ur`, `uz`, `vi`, `cy`, `xh`, `yi`, `yo`, `zu`.

#### Response (`200 OK`)

```json
{
  "success": true,
  "text": "ہمارے چینل میں خوش آمدید! آج ہم AI کے مستقبل کا جائزہ لے رہے ہیں۔",
  "source_lang": "auto",
  "target_lang": "ur",
  "char_count": 64
}
```

#### Code Examples

**cURL:**
```bash
curl -X POST "https://elevenchimetts.com/api/translate" \
  -H "x-api-key: YOUR_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "text": "Welcome to our channel! Today we are exploring the future of AI.",
    "source_lang": "auto",
    "target_lang": "ur"
  }'
```

**Python:**
```python
import requests

res = requests.post(
    "https://elevenchimetts.com/api/translate",
    headers={"x-api-key": "YOUR_API_KEY"},
    json={
        "text": "Welcome to our channel! Today we are exploring the future of AI.",
        "source_lang": "en",
        "target_lang": "es",
    },
).json()
print(res["text"])
```

---

## 13. AI Script Writer & Scene Query Extractor

- **Endpoint:** `POST` or `GET` `https://elevenchimetts.com/api/script-writer`
- **Plan Required:** `Starter`, `Pro`, or `Enterprise` (`full` API access). Not included in Stock Resources.

| Parameter | Type | Required | Description |
| :--- | :--- | :--- | :--- |
| `prompt` | `string` | **Yes** | Topic, story prompt, or narrative text (aliases: `user_prompt`, `text`, `topic`). |
| `raw` | `boolean` | No | Set `true` to run a direct AI pass using your own `system_prompt` (ideal for structured JSON output). |
| `system_prompt` | `string` | No | Custom system instructions (aliases: `system_instruction`, `instructions`, `system`). |
| `genre` | `string` | No | Story genre/style (default `"general"`). |
| `language` | `string` | No | Output language (default `"Auto"`). |
| `words` | `string \| int` | No | Target word count (`250`–`30000`) or preset: `"short"` (250), `"medium"` (600), `"long"` (1500), `"extra_long"` (3000), `"movie"` (5000). |

---

## 14. Account History Logs

- **Endpoint:** `GET https://elevenchimetts.com/api/history?limit=20`
- **Plan Required:** Any active API plan (`Starter`, `Pro`, `Enterprise`, `Image Boost`, `Stock Resources`).
- **Response:** `{ "success": true, "data": [{ "id", "action", "status", "url", "job_id", "created_at" }] }`

---

## 15. HTTP Status & Error Codes

| Status Code | Meaning |
| :--- | :--- |
| `200 OK` | Request succeeded (`success: true`). |
| `400 Bad Request` | Missing/invalid parameters or failed security challenge. |
| `401 Unauthorized` | Missing or invalid `x-api-key` / Bearer token. |
| `402 Payment Required` | Insufficient credits for TTS generation. |
| `403 Forbidden` | Current plan tier does not unlock the requested endpoint or model. |
| `404 Not Found` | Target media or resource could not be found / is private. |
| `410 Gone` | Signed `/api/media/download` link expired (TTL: 2 hours). |
| `429 Too Many Requests` | API rate limit (req/min) or daily generation limit reached (concurrent job limits apply to Dashboard Web UI only). |
| `500 / 502` | Upstream provider error or temporary service busy. |
| `503 Service Unavailable` | Requested module or voice/image provider is currently in scheduled maintenance. |


# Appendix B: reference render code

## make_video.py

~~~python
"""NZ layout + Bible-animation editing: moving realistic stills, punch-ins, karaoke captions, key words,
cards, dust and light, SFX and ducked music.

  python make_video.py --test            offline render with placeholders (no API, no credits)
  python make_video.py voices            list Russian voices
  python make_video.py --voice VOICE_ID  real render

The API key is read from the ELEVENCHIME_API_KEY environment variable only.
Paid results are cached in work/, so a re-run does not pay twice.
Optional: assets/images/*.{jpg,png}, assets/logo.png, assets/music.mp3 are used when present.
"""
import argparse, hashlib, json, os, re, subprocess, sys, time
from pathlib import Path

import wave
from concurrent.futures import ThreadPoolExecutor

import numpy as np
import requests
from PIL import Image, ImageChops, ImageDraw, ImageFilter, ImageFont

ROOT = Path(__file__).resolve().parent
REVERB = "highpass=f=70,equalizer=f=180:t=q:w=1:g=2,equalizer=f=4500:t=q:w=1:g=2,acompressor=threshold=0.1:ratio=3:attack=15:release=200:makeup=1.5,aecho=0.85:0.8:45|80|130:0.3|0.2|0.12"  # studio chain: warmth, compression, room reverb
WORK, ASSETS, OUT = ROOT / "work", ROOT / "assets", ROOT / "output"
BASE = "https://elevenchimetts.com"
W, H, FPS, SR = 1280, 720, 30, 48000
STYLE = "photorealistic cinematic photograph, warm golden light, soft depth of field, no text, no watermark. "
KEYWORDS = {"минуту": "СТОЙ", "сердце": "СЕРДЦЕ", "любим": "ТЫ ЛЮБИМ", "защитой": "ЗАЩИТА", "вдох": "ВДОХ",
            "выдох": "ВЫДОХ", "миром": "МИР", "силы": "СИЛА", "аминь": "АМИНЬ"}
CARDS = {"забыта": "Ты под защитой. Ты не один.", "архангел": "Молитва", "комментариях": "Напиши «Аминь»"}
def api_key():
    key = None
    if os.name == "nt":  # the saved value wins: this process may hold an older copy
        import winreg
        try:
            with winreg.OpenKey(winreg.HKEY_CURRENT_USER, "Environment") as k:
                key = winreg.QueryValueEx(k, "ELEVENCHIME_API_KEY")[0]
        except OSError:
            pass
    key = key or os.environ.get("ELEVENCHIME_API_KEY")
    if not key or not key.startswith("ec-"):
        sys.exit("ELEVENCHIME_API_KEY is not set: run set_key.bat")
    return key


def api(method, path, **kw):
    r = requests.request(method, BASE + path, headers={"x-api-key": api_key()}, timeout=600, **kw)
    if not r.ok:
        sys.exit(f"{path} failed: HTTP {r.status_code} {r.text[:300]}")
    return r.json()


def poll(path, log_id):
    for _ in range(120):
        d = api("POST", path, json={"log_id": log_id})
        if d.get("status") == "ready":
            return d
        if d.get("status") == "failed":
            sys.exit(f"{path} job {log_id} failed")
        time.sleep(5)
    sys.exit(f"{path} job {log_id} timed out")


def fetch(url, dest):
    if url.startswith("/"):  # served by ElevenChime itself, which needs the key
        r = requests.get(BASE + url, headers={"x-api-key": api_key()}, timeout=600)
    else:  # third-party media host: no key
        r = requests.get(url, timeout=600)
    r.raise_for_status()
    dest.write_bytes(r.content)
    return dest


def run(*args):
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", *map(str, args)], check=True, cwd=ROOT)


def duration(path):
    return float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(path)]))


def rel(path):
    return path.relative_to(ROOT).as_posix()


def voice_over(text, voice, speed):
    tag = hashlib.sha1(f"{text}|{voice}|{speed}".encode()).hexdigest()[:10]
    audio, words = WORK / f"voice_{tag}.mp3", WORK / f"words_{tag}.json"
    if not audio.exists():
        d = api("POST", "/api/tts", json={"provider": "elevenlabs", "voice_id": voice, "text": text,
                                          "model_id": "eleven_v4", "speed": speed})
        url = d.get("audio_url") or poll("/api/check-tts-job", d["log_id"])["audio_url"]
        fetch(url, audio)
    if not words.exists():
        with audio.open("rb") as f:
            d = api("POST", "/api/audio-to-text", files={"audio": (audio.name, f)})
        words.write_text(json.dumps(d["words"], ensure_ascii=False), encoding="utf-8")
    return audio, json.loads(words.read_text(encoding="utf-8"))


def angel_image():
    if (ASSETS / "logo.png").exists():
        return ASSETS / "logo.png"
    raw = WORK / "angel_raw.png"
    if not raw.exists():
        d = api("POST", "/api/generate-deepai", json={
            "style_id": "nano-banana-2", "aspect_ratio": "1:1",
            "prompt": "Archangel Michael, golden wings, red cloak, warm heavenly light, painterly icon style, centered portrait, no text"})
        fetch(poll("/api/check-image-job", d["log_id"])["urls"][0], raw)
    return round_badge(Image.open(raw))


def round_badge(img):
    img = img.convert("RGBA").resize((180, 180))
    mask = Image.new("L", img.size, 0)
    ImageDraw.Draw(mask).ellipse((0, 0, 179, 179), fill=255)
    img.putalpha(mask)
    ImageDraw.Draw(img).ellipse((1, 1, 178, 178), outline=(255, 205, 80, 255), width=5)
    img.save(WORK / "angel_badge.png")
    return WORK / "angel_badge.png"


def stamp(sec):
    cs = int(round(sec * 100))
    return f"{cs // 360000}:{cs // 6000 % 60:02d}:{cs // 100 % 60:02d}.{cs % 100:02d}"


def plain(word):
    return re.sub(r"[^а-яё]", "", word.lower())


def group_words(words):
    """Caption pages of whole words: at most 4 words / 26 characters, new page after punctuation or a pause."""
    group = []
    for w in words:
        if group and (len(group) == 4 or sum(len(x["text"]) + 1 for x in group) + len(w["text"]) > 26
                      or w["startMs"] - group[-1]["endMs"] > 500 or group[-1]["text"][-1:] in ".!?"):
            yield group
            group = []
        group.append(w)
    if group:
        yield group


def captions(words, total):
    head = f"""[Script Info]
PlayResX: {W}
PlayResY: {H}
WrapStyle: 0

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Cap,Arial,82,&H00FFFFFF,&H00FFFFFF,&H00101010,&H80000000,-1,0,0,0,100,100,0,0,1,5,3,5,100,100,0,1
Style: Key,Arial Black,120,&H0000D7FF,&H0000D7FF,&H00101010,&H80000000,-1,0,0,0,100,100,2,0,1,5,4,8,40,40,95,1
Style: Card,Georgia,56,&H00FFFFFF,&H00FFFFFF,&H00301A10,&H00301A10,-1,0,0,0,100,100,0,0,3,14,0,2,60,60,60,1
Style: Sub,Arial,30,&H00FFFFFF,&H00FFFFFF,&H000000CC,&H000000CC,-1,0,0,0,100,100,0,0,3,12,0,7,40,40,40,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
    events = []
    pages = list(group_words(words))
    for p, page in enumerate(pages):
        page_end = page[-1]["endMs"] / 1000 + 0.4
        if p + 1 < len(pages):
            page_end = min(page_end, pages[p + 1][0]["startMs"] / 1000)
        for i, w in enumerate(page):
            start = w["startMs"] / 1000
            end = page[i + 1]["startMs"] / 1000 if i + 1 < len(page) else page_end
            text = " ".join(("{\\c&H00E5FF&}" + x["text"] + "{\\c&HFFFFFF&}") if j == i else x["text"]
                            for j, x in enumerate(page))
            events.append(f"Dialogue: 0,{stamp(start)},{stamp(end)},Cap,,0,0,0,,{text}")
    # subscribe button: slides in from the left every 15 seconds, stays 8
    for t in range(1, int(total), 15):
        events.append(f"Dialogue: 1,{stamp(t)},{stamp(min(t + 8, total))},Sub,,0,0,0,,"
                      "{\\move(-320,45,45,45,0,400)\\fad(0,300)\\t(2000,2150,\\fscx112\\fscy112)\\t(2150,2300,\\fscx100\\fscy100)}ПОДПИСАТЬСЯ 🔔")
    seen = set()
    for w in words:
        key, t = plain(w["text"]), w["startMs"] / 1000
        if key in KEYWORDS:
            events.append(f"Dialogue: 2,{stamp(t)},{stamp(t + 1.6)},Key,,0,0,0,,"
                          "{\\fscx40\\fscy40\\t(0,140,\\fscx112\\fscy112)\\t(140,240,\\fscx100\\fscy100)\\fad(0,250)}" + KEYWORDS[key])
        if key in CARDS and key not in seen:
            seen.add(key)
            events.append(f"Dialogue: 3,{stamp(t)},{stamp(min(t + 4, total))},Card,,0,0,0,,{{\\fad(300,300)}}{CARDS[key]}")
    path = WORK / "captions.ass"
    path.write_text(head + "\n".join(events) + "\n", encoding="utf-8-sig")
    return path


def storyboard(words):
    """[(start_seconds, picture)] from storyboard.json: a picture begins where its cue is spoken."""
    spoken = [plain(w["text"]) for w in words]
    segments = []
    for item in json.loads((ROOT / "storyboard.json").read_text(encoding="utf-8")):
        cue = [plain(t) for t in item["cue"].split()]
        hit = next((i for i in range(len(spoken)) if spoken[i:i + len(cue)] == cue), None)
        if hit is None:
            sys.exit(f"storyboard cue not found in the voiceover: {item['cue']}")
        segments.append((words[hit]["startMs"] / 1000 if segments else 0.0, item))

    def one(segment):
        start, item = segment
        return start, picture(item["image"], item["prompt"])

    with ThreadPoolExecutor(3) as pool:
        return list(pool.map(one, segments))


def picture(name, prompt, aspect="16:9", style=STYLE):
    dest = WORK / name
    if not dest.exists():
        d = api("POST", "/api/generate-deepai", json={"style_id": "nano-banana-2", "aspect_ratio": aspect, "prompt": style + prompt})
        fetch(poll("/api/check-image-job", d["log_id"])["urls"][0], dest)
        print("image", name, "ready", flush=True)
    return dest


def plan_shots(segments, words, total):
    """Each picture: a wide shot, then a punch-in from the word nearest its middle."""
    shots = []
    for n, (start, path) in enumerate(segments):
        end = segments[n + 1][0] if n + 1 < len(segments) else total
        mid = min((w["startMs"] / 1000 for w in words), key=lambda t: abs(t - (start + end) / 2))
        shots += [(start, mid, path, n, 0), (mid, end, path, n, 1)]
    return shots


def cut_out(path, size=140):
    """Sticker on a white background -> transparent PNG: flood-fill the white from the edges."""
    img = Image.open(path).convert("RGB")
    img.thumbnail((512, 512))
    mark = (255, 0, 255)
    w, h = img.size
    for xy in [(x, y) for x in range(0, w, 16) for y in (0, h - 1)] + [(x, y) for y in range(0, h, 16) for x in (0, w - 1)]:
        if min(img.getpixel(xy)) > 225:
            ImageDraw.floodfill(img, xy, mark, thresh=40)
    rgba = np.array(img.convert("RGBA"))
    rgba[np.all(rgba[:, :, :3] == mark, axis=2), 3] = 0
    out = Image.fromarray(rgba)
    out = out.crop(out.getbbox())
    out.thumbnail((size, size))
    return out


def symbols(jesus):
    """Christian symbol sprites as transparent PNGs: Windows emoji, two drawn crosses, a Jesus sticker."""
    folder = ASSETS / "symbols"
    folder.mkdir(parents=True, exist_ok=True)
    font = ImageFont.truetype("seguiemj.ttf", 109)
    for name, char in (("bible", "\U0001F4D6"), ("sheep", "\U0001F411"), ("dove", "\U0001F54A"), ("church", "\u26EA"),
                       ("prayer", "\U0001F64F"), ("candle", "\U0001F56F"), ("angel", "\U0001F47C"), ("heart", "\U0001F49B"),
                       ("star", "\u2728")):
        img = Image.new("RGBA", (180, 180))
        ImageDraw.Draw(img).text((90, 90), char, font=font, embedded_color=True, anchor="mm")
        img.crop(img.getbbox()).save(folder / f"{name}.png")
    gold = (255, 205, 80, 255)
    latin = [(44, 6, 66, 134), (18, 34, 92, 56)]
    for name, bars, slant in (("cross", latin, False), ("cross_orthodox", latin + [(36, 14, 74, 22)], True)):
        img = Image.new("RGBA", (110, 140))
        d = ImageDraw.Draw(img)
        for bar in bars:
            d.rectangle(bar, fill=gold)
        if slant:
            d.line((30, 92, 80, 112), fill=gold, width=12)
        img.crop(img.getbbox()).save(folder / f"{name}.png")
    cut_out(jesus).save(folder / "jesus.png")
    return [Image.open(f).convert("RGBA") for f in sorted(folder.glob("*.png"))]


def symbol_layer(sprites, seed, cols=15, rows=10, opacity=0.2):
    """One screen-sized wrap-around layer with cols x rows symbols; scrolling it costs the same for any number."""
    rng = np.random.default_rng(seed)
    layer = Image.new("RGBA", (W, H))
    order = rng.permutation(cols * rows)
    for i in range(cols * rows):
        sprite = sprites[order[i] % len(sprites)].copy()
        sprite.thumbnail((int(rng.integers(34, 58)),) * 2, Image.LANCZOS)
        sprite = sprite.rotate(rng.uniform(-18, 18), resample=Image.BICUBIC, expand=True)
        x = int((i % cols + 0.5 + rng.uniform(-0.3, 0.3)) * W / cols - sprite.width / 2)
        y = int((i // cols + 0.5 + rng.uniform(-0.3, 0.3)) * H / rows - sprite.height / 2)
        for dx in (-W, 0, W):
            for dy in (-H, 0, H):
                if -sprite.width < x + dx < W and -sprite.height < y + dy < H:
                    tile = Image.new("RGBA", (W, H))
                    tile.paste(sprite, (x + dx, y + dy))
                    layer.alpha_composite(tile)
    layer.putalpha(layer.getchannel("A").point(lambda a: int(a * opacity)))
    return layer


def background(shots, total, sprites):
    """Frames are drawn here (sub-pixel crop boxes, so slow moves do not jitter) and piped to ffmpeg."""
    glow = Image.new("L", (W, H), 0)
    d = ImageDraw.Draw(glow)
    for x in range(-200, W, 260):
        d.polygon([(W * 0.75, -80), (x, H + 80), (x + 90, H + 80)], fill=26)
    glow = glow.filter(ImageFilter.GaussianBlur(30))
    light = Image.new("RGB", (W, H), (255, 224, 160))
    near, far = symbol_layer(sprites, 11), symbol_layer(sprites, 23)
    out = WORK / "background.mp4"
    enc = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                            "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "19",
                            "-pix_fmt", "yuv420p", str(out)], stdin=subprocess.PIPE)
    loaded, previous, frame_no = {}, None, 0
    for start, end, path, n, punch in shots:
        if path not in loaded:
            loaded[path] = Image.open(path).convert("RGB")
        img = loaded[path]
        iw, ih = img.size
        cw = min(iw, ih * W / H)
        zoom_a, zoom_b = (1.22, 1.34) if punch else (1.03, 1.15)
        if n % 2:
            zoom_a, zoom_b = zoom_b, zoom_a
        length = max(1, int(round(end * FPS)) - frame_no)
        for k in range(length):
            u = k / length
            z = zoom_a + (zoom_b - zoom_a) * u
            bw, bh = cw / z, cw / z * H / W
            x = min(max(iw * 0.5 + iw * 0.02 * (u - 0.5) - bw / 2, 0), iw - bw)
            y = min(max(ih * 0.45 - bh / 2, 0), ih - bh)
            frame = img.resize((W, H), Image.BILINEAR, box=(x, y, x + bw, y + bh))
            if not punch and previous is not None and k < 10:  # new picture: short dissolve
                frame = Image.blend(previous, frame, (k + 1) / 11)
            t = frame_no / FPS
            shown = Image.composite(light, frame, glow.point(lambda v: int(v * (0.75 + 0.25 * np.sin(t * 0.9)))))
            for layer, vx, vy in ((far, -14, -12), (near, 30, -22)):
                moved = ImageChops.offset(layer, int(vx * t) % W, int(vy * t) % H)
                shown.paste(moved, (0, 0), moved)
            enc.stdin.write(shown.tobytes())
            frame_no += 1
        previous = frame
    enc.stdin.close()
    if enc.wait():
        sys.exit("background render failed")
    return out


def write_wav(path, samples):
    with wave.open(str(path), "wb") as f:
        f.setnchannels(1)
        f.setsampwidth(2)
        f.setframerate(SR)
        f.writeframes((np.clip(samples, -1, 1) * 32767).astype(np.int16).tobytes())


def music_bed(total):
    """assets/music.mp3 if present, else a soft pad synthesized here (no licence question)."""
    music = ASSETS / "music.mp3"
    if music.exists():
        return music
    n = int(total * SR)
    t = np.arange(n) / SR
    chords = [(220, 261.63, 329.63), (174.61, 220, 261.63), (261.63, 329.63, 392), (196, 246.94, 293.66)]
    pad = np.zeros(n)
    for i in range(int(total // 8) + 1):
        envelope = np.clip(1 - np.abs(t - (i * 8 + 4)) / 6, 0, 1)
        for f in chords[i % 4]:
            pad += envelope * (np.sin(2 * np.pi * f / 2 * t) + 0.5 * np.sin(2 * np.pi * f * 1.003 * t))
    write_wav(WORK / "pad.wav", pad * 0.06 * np.clip(t / 2, 0, 1) * np.clip((total - t) / 2, 0, 1))
    return WORK / "pad.wav"


def render(audio, words, segments, logo, jesus, name):
    total = duration(audio) + 1.5
    ass = captions(words, total)
    shots = plan_shots(segments, words, total)
    base = background(shots, total, symbols(jesus))
    music = music_bed(total)
    fx = f"{REVERB}," if REVERB else ""
    graph = ("[1:v]format=rgba,scale=130:130,rotate=a=t*1.2:c=none:ow=iw:oh=ih[logo];"
             f"[0:v][logo]overlay=W-w-30:25:shortest=0[b];[b]subtitles={rel(ass)}[v];"
             f"[2:a]{fx}aresample={SR},apad,asplit[vo][key];[3:a]aresample={SR},volume=0.05[m];"
             "[m][key]sidechaincompress=threshold=0.03:ratio=5:release=500[d];"
             "[vo][d]amix=inputs=2:duration=first:normalize=0,loudnorm=I=-16:TP=-1.5[a]")
    out = OUT / name
    run("-i", base, "-loop", "1", "-framerate", FPS, "-i", logo, "-i", audio, "-stream_loop", "-1", "-i", music,
        "-filter_complex", graph, "-map", "[v]", "-map", "[a]", "-t", f"{total:.2f}",
        "-c:v", "libx264", "-preset", "veryfast", "-crf", "21", "-pix_fmt", "yuv420p", "-c:a", "aac", "-ar", SR, "-b:a", "160k", out)
    print(f"Done: {out} ({duration(out):.1f}s, {len(segments)} pictures)")
    return out


def test_voice(text):
    """A Windows Russian voice if one is installed (offline), else a tone."""
    audio, src = WORK / "test_voice.wav", WORK / "test_text.txt"
    src.write_text(text, encoding="utf-8")
    ps = ("Add-Type -AssemblyName System.Speech; $s=New-Object System.Speech.Synthesis.SpeechSynthesizer;"
          "$v=$s.GetInstalledVoices()|?{$_.VoiceInfo.Culture.Name -eq 'ru-RU'}|select -First 1; if(!$v){exit 2};"
          f"$s.SelectVoice($v.VoiceInfo.Name); $s.SetOutputToWaveFile('{audio}');"
          f"$s.Speak((Get-Content -Raw -Encoding UTF8 '{src}')); $s.Dispose()")
    if subprocess.run(["powershell", "-NoProfile", "-Command", ps]).returncode:
        print("No Russian Windows voice: using a tone.")
        run("-f", "lavfi", "-i", "sine=frequency=220:duration=60", "-af", "volume=0.1", audio)
    return audio


def placeholder_images(count):
    images = []
    for i in range(count):
        rng = np.random.default_rng(i)
        top, bottom = rng.integers(10, 90, 3), rng.integers(120, 235, 3)
        ramp = np.linspace(0, 1, 900)[:, None, None]
        base = np.repeat(top + (bottom - top) * ramp, 1600, axis=1)
        cloud = Image.fromarray((rng.random((18, 32)) * 255).astype(np.uint8)).resize((1600, 900), Image.BICUBIC)
        base += (np.array(cloud)[:, :, None] - 128) * 0.35
        img = Image.fromarray(np.clip(base, 0, 255).astype(np.uint8))
        d = ImageDraw.Draw(img)
        for layer, shade in enumerate((70, 35)):
            pts = [(x, 640 + layer * 110 + rng.integers(-90, 70)) for x in range(0, 1800, 200)]
            d.polygon(pts + [(1600, 900), (0, 900)], fill=(shade // 2, shade // 2, shade))
        dest = WORK / f"test_scene_{i}.png"
        img.save(dest)
        images.append(dest)
    return images


def placeholders(text):
    audio = test_voice(text)
    total = duration(audio)
    tokens = text.split()
    weight = [len(t) + (7 if t[-1] in ".!?" else 2) for t in tokens]
    words, at = [], 0.0
    for token, w in zip(tokens, weight):
        length = total * w / sum(weight)
        words.append({"text": token, "startMs": int(at * 1000), "endMs": int((at + length * 0.85) * 1000)})
        at += length
    pictures = placeholder_images(7)
    segments = [(i * total / 7, p) for i, p in enumerate(pictures)]
    return audio, words, segments, round_badge(Image.new("RGB", (512, 512), (170, 60, 50))), pictures[0]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("command", nargs="?", choices=["render", "voices"], default="render")
    ap.add_argument("--voice", help="ElevenLabs voice_id")
    ap.add_argument("--speed", type=float, default=0.9)
    ap.add_argument("--script", default="script.txt")
    ap.add_argument("--test", action="store_true")
    ap.add_argument("--clip", help="also cut START,SECONDS into output/clip.mp4")
    a = ap.parse_args()
    for d in (WORK, ASSETS / "images", OUT):
        d.mkdir(parents=True, exist_ok=True)
    if a.command == "voices":
        d = api("GET", "/api/elevenlabs-library", params={"language": "ru", "size": 20})
        (WORK / "voices.json").write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8")
        print(json.dumps(d, ensure_ascii=False, indent=1)[:6000])
        return
    text = (ROOT / a.script).read_text(encoding="utf-8").strip()
    if a.test:
        render(*placeholders(text), "test.mp4")
        return
    if not a.voice:
        sys.exit("Pass --voice VOICE_ID (run: python make_video.py voices)")
    audio, words = voice_over(text, a.voice, a.speed)
    logo = round_badge(Image.open(ASSETS / "logo.png")) if (ASSETS / "logo.png").exists() else angel_image()
    jesus = picture("jesus_sticker.png", "face of Jesus Christ, gentle smile, soft halo, cute flat emoji sticker icon, "
                    "simple vector style, centered, plain white background", "1:1", "")
    out = render(audio, words, storyboard(words), logo, jesus, "sample.mp4")
    if a.clip:
        start, length = a.clip.split(",")
        run("-ss", start, "-i", out, "-t", length, "-c:v", "libx264", "-crf", "20", "-pix_fmt", "yuv420p",
            "-c:a", "aac", OUT / "clip.mp4")


if __name__ == "__main__":
    main()

~~~

## make_story.py

~~~python
"""2 minute cutout video: script_2min.txt + assets/story2/bg_XX.png + cut_XX.png (green screen).

  python make_story.py --voice VOICE_ID
"""
import argparse, difflib, re, subprocess
from concurrent.futures import ProcessPoolExecutor

import numpy as np
from PIL import Image, ImageChops, ImageDraw, ImageFilter

import make_video as mv

W, H, FPS = mv.W, mv.H, mv.FPS
STORY = mv.ASSETS / "story2"
KEYWORDS = {"стой": "СТОЙ", "аминь": "АМИНЬ", "устала": "ТЫ УСТАЛА", "слеза": "СЛЁЗЫ", "михаил": "МИХАИЛ",
            "страх": "БЕЗ СТРАХА", "вдохни": "ВДОХ", "выдохни": "ВЫДОХ", "покой": "ПОКОЙ", "подпишись": "ПОДПИШИСЬ"}

# one movement per scene; x = centre of the cutout, size = height as a share of the frame
SCENES = [
    dict(move="reveal", x=0.72, size=0.96),
    dict(move="left", x=0.27, size=0.88),
    dict(move="rise", x=0.70, size=0.92, tint=(40, 70, 150)),
    dict(move="zoom", x=0.62, size=0.98),
    dict(move="rise", x=0.73, size=1.00, rain=True),
    dict(move="right", x=0.76, size=0.96),
    dict(move="grow", x=0.33, size=0.95),
    dict(move="fly", x=0.50, size=0.55),
    dict(move="breathe", x=0.72, size=0.92),
    dict(move="arch", x=0.50, size=0.80),
    dict(move="open", x=0.50, size=0.62, glow=True),
    dict(move="up", x=0.50, size=0.82),
]


def key_green(path):
    """Green screen -> transparent, with the green spill taken off the edges."""
    a = np.array(Image.open(path).convert("RGB")).astype(np.int32)  # int16 overflows in the alpha maths
    r, g, b = a[:, :, 0], a[:, :, 1], a[:, :, 2]
    other = np.maximum(r, b)
    alpha = np.clip((90 - (g - other)) * 255 / 70, 0, 255)
    rgba = np.dstack([r, np.minimum(g, other + 8), b, alpha]).astype(np.uint8)
    img = Image.fromarray(rgba)
    img.putalpha(img.getchannel("A").filter(ImageFilter.MinFilter(3)).filter(ImageFilter.GaussianBlur(0.8)))
    return img.crop(img.getchannel("A").point(lambda v: 255 if v > 30 else 0).getbbox())


def ease(u):
    u = min(max(u, 0.0), 1.0)
    return 1 - (1 - u) ** 3


def pose(scene, sprite, t, length):
    """(picture, left, top) of the cutout at time t of its scene."""
    e, move = ease(t / 1.1), scene["move"]
    height = scene["size"] * H * (1 + 0.04 * t / length)
    cx, bottom, alpha, squeeze = scene["x"] * W, H + 4, min(1.0, t / 0.4), 1.0
    if move == "reveal":
        height *= 0.85 + 0.15 * e
        alpha = e
    elif move == "left":
        cx -= (1 - e) * W * 0.55
    elif move == "right":
        cx += (1 - e) * W * 0.45
    elif move in ("rise", "up"):
        bottom += (1 - e) * H * 0.6
    elif move == "zoom":
        height *= 0.65 + 0.35 * e
    elif move == "grow":
        height *= 0.55 + 0.45 * ease(t / 4)
    elif move == "fly":
        u = t / length
        cx, bottom = (-0.25 + 1.5 * u) * W, H * (0.66 - 0.2 * u) + 28 * np.sin(t * 2.2)
    elif move == "breathe":
        height *= 1 + 0.035 * np.sin(2 * np.pi * t / 6)
    elif move == "open":
        squeeze, bottom = 0.25 + 0.75 * e, H * 0.80 + 8 * np.sin(t * 1.5)
    elif move == "arch":
        bottom = H * 0.97
    width = sprite.width * height / sprite.height * squeeze
    if width > W * 0.95:
        width, height = W * 0.95, height * W * 0.95 / width
    img = sprite.resize((max(2, int(width)), max(2, int(height))), Image.BILINEAR)
    if alpha < 1:
        img.putalpha(img.getchannel("A").point(lambda v: int(v * alpha)))
    return img, int(cx - img.width / 2), int(bottom - img.height)


def paste(frame, img, left, top, rim=True):
    """Cutout with a soft warm light behind it, so it sits in the picture."""
    if rim:
        pad = 30
        halo = Image.new("L", (img.width + 2 * pad, img.height + 2 * pad))
        halo.paste(img.getchannel("A"), (pad, pad))
        small = halo.resize((halo.width // 6, halo.height // 6)).filter(ImageFilter.GaussianBlur(3))
        halo = small.resize(halo.size, Image.BILINEAR).point(lambda v: int(v * 0.45))
        frame.paste((255, 214, 140), (left - pad, top - pad), halo)
    frame.paste(img, (left, top), img)


def arch_mask():
    mask = Image.new("L", (W, H))
    d = ImageDraw.Draw(mask)
    d.pieslice((W * 0.29, 40, W * 0.71, 40 + W * 0.42), 180, 360, fill=255)
    d.rectangle((W * 0.29, 40 + W * 0.21, W * 0.71, H), fill=255)
    return mask


def render_scene(job):
    """One scene to its own mp4 (run in parallel)."""
    i, first_frame, frames, jesus = job
    scene = SCENES[i]
    bg = Image.open(STORY / f"bg_{i + 1:02d}.png").convert("RGB")
    sprite = key_green(STORY / f"cut_{i + 1:02d}.png")
    sprites = [Image.open(f).convert("RGBA") for f in sorted((mv.ASSETS / "symbols").glob("*.png"))]
    near, far = mv.symbol_layer(sprites, 11), mv.symbol_layer(sprites, 23)
    rng = np.random.default_rng(i)
    drops = rng.random((140, 3))
    arch = arch_mask() if scene["move"] == "arch" else None
    out = mv.WORK / f"story_{i:02d}.mp4"
    enc = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                            "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "19",
                            "-pix_fmt", "yuv420p", str(out)], stdin=subprocess.PIPE)
    length = frames / FPS
    for k in range(frames):
        t, u = k / FPS, k / frames
        z = 1.04 + 0.12 * (u if i % 2 == 0 else 1 - u)
        bw, bh = bg.width / z, bg.height / z
        x = (bg.width - bw) * (0.5 + 0.3 * (u - 0.5) * (-1 if i % 3 == 0 else 1))
        y = (bg.height - bh) * 0.5
        frame = bg.resize((W, H), Image.BILINEAR, box=(x, y, x + bw, y + bh))
        if "tint" in scene:
            frame = Image.blend(frame, Image.new("RGB", (W, H), scene["tint"]), 0.18)
        if scene.get("glow"):
            light = Image.new("L", (W, H))
            r = 260 + 30 * np.sin(t * 2)
            ImageDraw.Draw(light).ellipse((W / 2 - r, H * 0.5 - r, W / 2 + r, H * 0.5 + r), fill=110)
            frame.paste((255, 225, 150), (0, 0), light.resize((W // 8, H // 8)).filter(ImageFilter.GaussianBlur(12)).resize((W, H)))
        if arch:  # a church window: sharp inside the arch, dark and soft outside
            inside = frame.copy()
            paste(inside, *pose(scene, sprite, t, length))
            frame = Image.eval(frame.filter(ImageFilter.GaussianBlur(9)), lambda v: int(v * 0.35))
            frame.paste(inside, (0, 0), arch)
            d = ImageDraw.Draw(frame)
            d.arc((W * 0.29, 40, W * 0.71, 40 + W * 0.42), 180, 360, fill=(230, 185, 90), width=8)
            for side in (0.29, 0.71):
                d.line((W * side, 40 + W * 0.21, W * side, H), fill=(230, 185, 90), width=8)
        if scene.get("rain"):
            d = ImageDraw.Draw(frame, "RGBA")
            for px, py, speed in drops:
                xx, yy = px * W, (py * H + t * (420 + 300 * speed)) % H
                d.line((xx, yy, xx - 4, yy + 16 + 14 * speed), fill=(200, 220, 255, 75), width=2)
        for layer, vx, vy in ((far, -14, -12), (near, 30, -22)):
            gt = (first_frame + k) / FPS
            moved = ImageChops.offset(layer, int(vx * gt) % W, int(vy * gt) % H)
            frame.paste(moved, (0, 0), moved)
        if not arch:
            paste(frame, *pose(scene, sprite, t, length), rim=scene["move"] != "open")
        if i and t < 0.4:  # burst of light on each new scene
            frame = Image.blend(frame, Image.new("RGB", (W, H), (255, 236, 200)), 0.75 * (1 - t / 0.4))
        enc.stdin.write(frame.tobytes())
    enc.stdin.close()
    if enc.wait():
        raise RuntimeError(f"scene {i + 1} failed")
    return out


def scene_starts(words, paragraphs):
    """Align the script's words with the transcribed ones; return the second each paragraph begins."""
    script = [mv.plain(t) for p in paragraphs for t in p.split()]
    spoken = [mv.plain(w["text"]) for w in words]
    at = {}
    for a, b, n in difflib.SequenceMatcher(None, script, spoken, autojunk=False).get_matching_blocks():
        for k in range(n):
            at[a + k] = b + k
    starts, first = [], 0
    for p in paragraphs:
        hit = next((at[j] for j in range(first, len(script)) if j in at), len(words) - 1)
        starts.append(words[hit]["startMs"] / 1000 if starts else 0.0)
        first += len(p.split())
    return starts


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--voice", required=True)
    a = ap.parse_args()
    text = (mv.ROOT / "script_2min.txt").read_text(encoding="utf-8").strip()
    paragraphs = [p for p in re.split(r"\n\s*\n", text) if p.strip()]
    assert len(paragraphs) == len(SCENES)
    audio, words = mv.voice_over(text, a.voice, 0.9)
    total = mv.duration(audio) + 2.0
    print(f"voice ready: {total - 2:.1f}s", flush=True)

    mv.KEYWORDS, mv.CARDS = KEYWORDS, {}
    ass = mv.captions(words, total)
    s = ass.read_text(encoding="utf-8-sig")
    # captions move to the lower third so they do not cover faces
    s = re.sub(r"(Style: Cap,Arial,)82(.*?,)5,100,100,0,1", r"\g<1>66\g<2>2,100,100,38,1", s)
    last = scene_starts(words, paragraphs)
    s += f"Dialogue: 3,{mv.stamp(last[-1] + 1)},{mv.stamp(total)},Card,,0,0,540,,{{\\fad(300,0)}}Напиши имя в комментариях\n"
    ass.write_text(s, encoding="utf-8-sig")

    jesus = mv.WORK / "jesus_sticker.png"
    mv.symbols(jesus)
    logo = mv.round_badge(Image.open(mv.ASSETS / "logo.png")) if (mv.ASSETS / "logo.png").exists() else mv.angel_image()
    frames = [int(round(t * FPS)) for t in last + [total]]
    jobs = [(i, frames[i], frames[i + 1] - frames[i], jesus) for i in range(len(SCENES))]
    with ProcessPoolExecutor(6) as pool:
        parts = list(pool.map(render_scene, jobs))
    listing = mv.WORK / "story.txt"
    listing.write_text("".join(f"file '{p.name}'\n" for p in parts), encoding="utf-8")

    music = mv.music_bed(total)
    graph = ("[1:v]format=rgba,scale=130:130,rotate=a=t*1.2:c=none:ow=iw:oh=ih[logo];"
             f"[0:v][logo]overlay=W-w-30:25[b];[b]subtitles={mv.rel(ass)}[v];"
             f"[2:a]{mv.REVERB},aresample={mv.SR},apad,asplit[vo][key];[3:a]aresample={mv.SR},volume=0.05[m];"
             "[m][key]sidechaincompress=threshold=0.03:ratio=4:release=500[d];"
             "[vo][d]amix=inputs=2:duration=first:normalize=0,loudnorm=I=-16:TP=-1.5[a]")
    out = mv.OUT / "story_2min.mp4"
    mv.run("-f", "concat", "-safe", "0", "-i", listing, "-loop", "1", "-framerate", FPS, "-i", logo, "-i", audio,
           "-stream_loop", "-1", "-i", music, "-filter_complex", graph, "-map", "[v]", "-map", "[a]", "-t", f"{total:.2f}",
           "-c:v", "libx264", "-preset", "veryfast", "-crf", "21", "-pix_fmt", "yuv420p", "-c:a", "aac", "-ar", mv.SR,
           "-b:a", "160k", out)
    print(f"Done: {out} ({mv.duration(out):.1f}s)")
    print("scene starts:", [round(t, 1) for t in last])


if __name__ == "__main__":
    main()

~~~

# Appendix C: music synthesis code

~~~python
"""Two original background tracks, synthesized here (no licence question):
  assets/music_piano.mp3  gentle piano arpeggios with warm strings
  assets/music_choir.mp3  slow choir-like voices with church bells
Copy the one you like to assets/music.mp3."""
import subprocess, wave
from pathlib import Path

import numpy as np

ASSETS = Path(__file__).resolve().parent / "assets"
SR, BAR, SECONDS = 48000, 4.0, 96.0
# Am  F  C  G  |  Dm  Am  F  E  (MIDI note numbers)
CHORDS = [(57, 60, 64), (53, 57, 60), (60, 64, 67), (55, 59, 62), (62, 65, 69), (57, 60, 64), (53, 57, 60), (52, 56, 59)]
rng = np.random.default_rng(5)


def hz(note):
    return 440 * 2 ** ((note - 69) / 12)


def add(mix, start, sound, pan=0.0):
    i = int(start * SR)
    sound = sound[: max(0, len(mix) - i)]
    mix[i:i + len(sound), 0] += sound * (1 - max(pan, 0))
    mix[i:i + len(sound), 1] += sound * (1 + min(pan, 0))


def times(length):
    return np.arange(int(length * SR)) / SR


def piano(note, length=3.0, loud=1.0):
    t, f = times(length), hz(note)
    tone = sum(a * np.sin(2 * np.pi * f * k * (1 + 0.0004 * k * k) * t) * np.exp(-t * (1.1 + 0.7 * k))
               for k, a in enumerate((1, 0.45, 0.22, 0.1, 0.05), 1))
    return tone * np.clip(t / 0.006, 0, 1) * np.clip((length - t) / 0.3, 0, 1) * loud


def voices(note, length, attack=1.4):
    """Several slightly detuned singers/players with vibrato."""
    t, f = times(length), hz(note)
    out = np.zeros_like(t)
    for _ in range(5):
        phase = 2 * np.pi * f * (1 + rng.uniform(-0.004, 0.004)) * t
        phase += 0.6 * np.sin(2 * np.pi * rng.uniform(4.6, 5.6) * t + rng.uniform(0, 6)) * np.clip(t / 2, 0, 1)
        out += sum(np.sin(phase * k) * a for k, a in ((1, 1), (2, 0.35), (3, 0.18), (4, 0.06)))
    return out / 5 * np.clip(t / attack, 0, 1) * np.clip((length - t) / 1.4, 0, 1)


def bell(note, length=6.0):
    t, f = times(length), hz(note)
    return sum(a * np.sin(2 * np.pi * f * r * t) * np.exp(-t * d)
               for r, a, d in ((1, 1, 0.7), (2.0, 0.6, 1.0), (2.76, 0.4, 1.6), (5.4, 0.2, 2.6))) * np.clip(t / 0.004, 0, 1)


def save(name, mix):
    fade = int(2 * SR)
    mix[:fade] *= np.linspace(0, 1, fade)[:, None]
    mix[-fade:] *= np.linspace(1, 0, fade)[:, None]
    mix = mix / np.abs(mix).max() * 0.8
    raw = ASSETS / f"{name}.wav"
    with wave.open(str(raw), "wb") as f:
        f.setnchannels(2)
        f.setsampwidth(2)
        f.setframerate(SR)
        f.writeframes((mix * 32767).astype(np.int16).tobytes())
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(raw), "-af",
                    "aecho=0.8:0.75:110|230|390:0.35|0.25|0.15,loudnorm=I=-18:TP=-2", "-ar", str(SR), "-b:a", "192k",
                    str(ASSETS / f"{name}.mp3")], check=True)
    raw.unlink()


def main():
    ASSETS.mkdir(exist_ok=True)
    piano_mix = np.zeros((int(SECONDS * SR), 2))
    choir_mix = np.zeros_like(piano_mix)
    for bar in range(int(SECONDS / BAR)):
        start, (a, b, c) = bar * BAR, CHORDS[bar % len(CHORDS)]
        # piano: flowing eighth notes, a bass note and a slow melody note over soft strings
        for i, note in enumerate((a, c, b + 12, c, a + 12, c, b + 12, c)):
            add(piano_mix, start + i * BAR / 8, piano(note, loud=0.5 if i else 0.7), pan=(i % 3 - 1) * 0.25)
        add(piano_mix, start, piano(a - 12, 4.0, 0.8))
        add(piano_mix, start + 2.0, piano((c, b, a)[bar % 3] + 12, 3.5, 0.75), pan=0.2)
        for k, note in enumerate((a, b, c)):
            add(piano_mix, start, voices(note, BAR + 1.2) * 0.13, pan=(k - 1) * 0.5)
        # choir: wide long chords, a high voice that moves mid-bar, a bell every other bar
        for k, note in enumerate((a - 12, a, b, c)):
            add(choir_mix, start, voices(note, BAR + 1.4) * 0.45, pan=(k - 1.5) * 0.35)
        add(choir_mix, start, voices(c + 12, 2.4, 0.8) * 0.3, pan=-0.2)
        add(choir_mix, start + 2.0, voices((b if bar % 2 else a) + 12, 2.8, 0.8) * 0.3, pan=0.2)
        if bar % 2 == 0:
            add(choir_mix, start, bell(a + 12) * 0.3, pan=0.3)
    save("music_piano", piano_mix)
    save("music_choir", choir_mix)
    print("ok")


if __name__ == "__main__":
    main()

~~~
