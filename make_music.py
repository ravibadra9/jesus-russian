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
