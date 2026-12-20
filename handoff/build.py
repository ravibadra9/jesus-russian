"""Builds MUSE_HANDOFF.md, MUSE_HANDOFF.pdf and channels.json from spec.md and the channel table."""
import json, subprocess
from pathlib import Path

import markdown

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
GUIDE = Path.home() / "Downloads" / "elevenchime_ai_integration_guide (1).md"
EDGE = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"

# name, meaning, voice, voice_id, highlight, palette, music, signature movements, frame, persona, start topic, logo subject
C = [
    ("Щит Михаила", "Michael ki dhaal", "Arthur (deep male)", "e5WNhrdI30aXpS2RSGm1", "#FFE500", "warm golden light, amber sky", "slow choir with bells", "reveal, grow, up", "arch", "Michael protects you and your home", 1, "a golden shield with angel wings"),
    ("Тихий Ангел", "Shaant farishta", "Grace (soft female)", "zbj5pYu7PWmTR3zNpMct", "#8FD3FF", "pale blue dawn light, mist", "gentle piano arpeggios", "breathe, rise, fly", "round", "quiet comfort and calm", 6, "a white angel feather in a blue circle"),
    ("Утренняя Молитва", "Subah ki dua", "Richard (senior male)", "iiidtqDt9FBdT1vfBluA", "#FFB347", "fresh sunrise, peach and orange", "warm strings", "left, rise, up", "none", "begin the day with prayer", 11, "a rising sun behind a cross"),
    ("Ночная Молитва", "Raat ki dua", "Chloe (senior female)", "OPJ9WmjvqcEYIDvbDo9T", "#C9A7FF", "deep blue night, moonlight, candle glow", "soft ambient pad", "rise, open, breathe", "oval", "peace before sleep", 16, "a candle and crescent moon"),
    ("Дом под Крылом", "Pankh ke neeche ghar", "Janet (warm female)", "TgnhEILA8UwUqIMi20rp", "#9BE37A", "cosy home light, honey and wood", "harp", "zoom, grow, left", "photo frame", "family, children and home", 21, "a small house under a white wing"),
    ("Небесный Страж", "Aasmani pehredar", "Géza (deep male)", "dvFCNGUlkyGZJN2MDRW0", "#FF7A5C", "dramatic storm light, red and gold", "low drums with choir", "reveal, right, grow", "arch", "courage against fear", 26, "a silver sword with wings"),
    ("Свет Надежды", "Umeed ki roshni", "Eleanor (calm female)", "S9EGwlCtMF7VXtENq79v", "#5CE1C6", "bright soft daylight, turquoise sky", "flute and pad", "fly, zoom, rise", "round", "hope after hard days", 31, "a lantern with warm light"),
    ("Добрый Пастырь", "Achha charwaha", "Micah (senior male)", "g222INstGYYclfCCjlPM", "#FFD27F", "pastoral meadow, sunset", "cello and strings", "right, arch, left", "arch", "Jesus the shepherd walks with you", 36, "a shepherd staff and a lamb"),
    ("Покров Небес", "Aasman ki chaadar", "Lory (warm female)", "CmoLJ5IFIu3FQ1FZAYIK", "#FF9ECF", "rose evening clouds", "slow female choir", "up, breathe, reveal", "oval", "shelter and intercession", 41, "a soft veil of light over a cross"),
    ("Слово Утешения", "Tasalli ke shabd", "Cody (slow calm male)", "9XfYMbJVZqPHaQtYnTAO", "#B8E0FF", "quiet grey-blue with warm window light", "solo piano", "open, left, zoom", "parchment", "comfort in grief and loneliness", 46, "an open book with light"),
]

TOPICS = """Loneliness: 1 Alone in a full house · 2 Silence at night · 3 Nobody calls · 4 Nobody understands · 5 Feeling forgotten
Fear: 6 Fear of tomorrow · 7 Cannot sleep · 8 Bad dreams · 9 Anxious heart · 10 Fear of bad news
Family: 11 Worry for children · 12 Children far away · 13 Quarrels at home · 14 Missing parents · 15 Protection of the home
Relationships: 16 Broken heart · 17 Betrayal · 18 Gossip behind your back · 19 Envious people · 20 A true companion
Grief: 21 Losing someone · 22 Life after a partner · 23 Tears · 24 Old memories · 25 Words never said
Inner life: 26 Guilt · 27 Forgiving yourself · 28 Forgiving others · 29 Letting go of anger · 30 Exhaustion
Money and work: 31 Money stress · 32 The weight of debt · 33 Job worry · 34 Work without reward · 35 Carrying the household
Health and age: 36 Courage in illness · 37 A loved one is ill · 38 Growing old · 39 Weakness · 40 Not giving up hope
Faith: 41 Prayer seems unanswered · 42 Broken trust · 43 Signs · 44 Waiting · 45 Gratitude
New start: 46 A new day · 47 A new month · 48 Leaving the past · 49 Your own worth · 50 Courage to go on"""


def rgb_to_ass(colour):
    return f"&H00{colour[5:7]}{colour[3:5]}{colour[1:3]}&"


def channels():
    table = ["| Preset | Persona | Voice | Highlight | Starts at topic |", "|---|---|---|---|---|"]
    details, data = [], []
    for i, (name, meaning, voice, vid, colour, palette, music, moves, frame, persona, start, logo) in enumerate(C, 1):
        table.append(f"| {i} | {persona} | {voice} | {colour} | {start} |")
        logo_prompt = f"{logo}, circular channel emblem, gold rim, {palette}, centred, flat clean background, no text, 1:1"
        details += [f"**Preset {i}**", "",
                    f"- voice_id: `{vid}`; caption highlight {colour} (ASS `{rgb_to_ass(colour)}`)",
                    f"- Persona: {persona}", f"- Palette words for every image prompt: {palette}", f"- Music: {music}",
                    f"- Use these movements most often: {moves}; extra frame style: {frame}",
                    f"- Logo prompt: `{logo_prompt}`", ""]
        data.append(dict(id=i, voice_id=vid, highlight=colour, palette=palette, music=music,
                         movements=moves.split(", "), frame=frame, persona=persona, start_topic=start, logo_prompt=logo_prompt))
    (HERE / "channels.json").write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
    return "\n".join(table), "\n".join(details)


def main():
    table, details = channels()
    topics = "\n".join(f"- {line}" for line in TOPICS.splitlines())
    text = (HERE / "spec.md").read_text(encoding="utf-8")
    text = text.replace("{CHANNELS}", table).replace("{DETAILS}", details).replace("{TOPICS}", topics)
    text += "\n\n# Appendix A: full ElevenChime API reference\n\n" + GUIDE.read_text(encoding="utf-8")
    text += "\n\n# Appendix B: reference render code\n"
    for name in ("make_video.py", "make_story.py"):
        text += f"\n## {name}\n\n~~~python\n{(ROOT / name).read_text(encoding='utf-8')}\n~~~\n"
    text += f"\n# Appendix C: music synthesis code\n\n~~~python\n{(ROOT / 'make_music.py').read_text(encoding='utf-8')}\n~~~\n"
    assert not __import__("re").search(r"ec-[0-9a-f]{20,}", text), "an API key is in the document"
    (HERE / "MUSE_HANDOFF.md").write_text(text, encoding="utf-8")

    body = markdown.markdown(text, extensions=["tables", "fenced_code", "sane_lists"])
    css = """@page{size:A4;margin:14mm} body{font-family:'Segoe UI',Arial,sans-serif;font-size:10pt;line-height:1.45;color:#1c1c1c}
    h1{font-size:18pt;color:#6b4a0c;border-bottom:2px solid #c99a3b;padding-bottom:4px} h2{font-size:13pt;color:#6b4a0c;margin-top:18px}
    h3{font-size:11pt} table{border-collapse:collapse;width:100%;margin:8px 0} td,th{border:1px solid #bbb;padding:4px 6px;vertical-align:top;font-size:9pt}
    th{background:#f4ead2} tr{page-break-inside:avoid} pre{background:#f5f5f5;border:1px solid #ddd;padding:8px;white-space:pre-wrap;word-break:break-word;font-size:8pt}
    code{font-family:Consolas,monospace;font-size:8.5pt} h1,h2,h3{page-break-after:avoid}"""
    html = HERE / "handoff.html"
    html.write_text(f"<!doctype html><meta charset='utf-8'><style>{css}</style>{body}", encoding="utf-8")
    pdf = HERE / "MUSE_HANDOFF.pdf"
    subprocess.run([EDGE, "--headless=new", "--disable-gpu", f"--user-data-dir={HERE.parent / 'work' / 'edge'}", "--no-first-run", "--no-pdf-header-footer", f"--print-to-pdf={pdf}", html.as_uri()],
                   check=True, timeout=90, capture_output=True)
    print(pdf, pdf.stat().st_size)


if __name__ == "__main__":
    main()
