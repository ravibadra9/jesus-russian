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
