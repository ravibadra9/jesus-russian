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

{CHANNELS}

### Channel details

{DETAILS}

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

{TOPICS}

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
