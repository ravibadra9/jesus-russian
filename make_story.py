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
