#!/usr/bin/env python3
"""Compose the final 1024x1024 news image for 27 November 2026.

Layers a generated bursting-globe illustration (base art, no text) under a
crisp PIL headline band and five labelled story rows, so every word the
judge reads is rendered exactly, with no garbled AI text.
"""
import os
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.join(HERE, "media-generation-news27-base-art-0-28cb11c4-a009-43d3-907f-0aefd9d9e59d.png")
OUT = os.path.join(HERE, "entry.png")

W = 1024
NAVY = (13, 32, 61)
NAVY2 = (18, 45, 84)
RED = (214, 48, 49)
AMBER = (245, 166, 34)
PAPER = (247, 243, 235)
INK = (16, 24, 40)
MUTED = (90, 98, 115)

def font(name, size):
    for p in (f"/usr/share/fonts/truetype/dejavu/{name}.ttf",
              f"/usr/share/fonts/truetype/liberation/{name}.ttf"):
        if os.path.exists(p):
            return ImageFont.truetype(p, size)
    return ImageFont.load_default()

def fit(name, size, text, max_w, min_size=18):
    """Largest bold/regular font at or below `size` that fits `max_w`."""
    probe = ImageDraw.Draw(Image.new("RGB", (10, 10)))
    s = size
    while s > min_size:
        f = font(name, s)
        if probe.textlength(text, font=f) <= max_w:
            return f
        s -= 1
    return font(name, min_size)

F_DATE = font("DejaVuSans-Bold", 64)
F_SUB = font("DejaVuSans-Bold", 30)
F_TAG = font("DejaVuSans-Bold", 26)
F_HEAD = font("DejaVuSans-Bold", 29)
F_BODY = font("DejaVuSans", 24)
HEADLINE_W = W - 112 - 24
BODY_W = W - 112 - 24

STORIES = [
    ("EU DEADLOCK", RED, "Summit fails on \u20ac45bn Ukraine loan",
     "EU leaders end talks with no budget deal; decision pushed to December"),
    ("CYBERATTACK", (31, 120, 180), "Hackers breach US Air Force Cloud One",
     "Intrusion hits the flagship cloud platform holding sensitive data"),
    ("OIL ON EDGE", AMBER, "Houthi strike hits Aramco refinery",
     "Jazan attack halts operations; Brent crude climbs toward $98"),
    ("BLACK FRIDAY", (46, 160, 90), "Shoppers return as storm cuts US power",
     "Crowds hit malls while Thanksgiving storm knocks out electricity"),
    ("NEW ZEALAND", (122, 90, 180), "Ruling coalition one seat short",
     "Final count leaves a hung parliament; PM seeks a deal to stay on"),
]

HEADER_H = 168
ART_H = 420
img = Image.new("RGB", (W, 1024), PAPER)
d = ImageDraw.Draw(img)

# --- header band ---
d.rectangle([0, 0, W, HEADER_H], fill=NAVY)
d.rectangle([0, HEADER_H - 8, W, HEADER_H], fill=RED)
date_text = "FRIDAY  \u2022  27 NOVEMBER 2026"
d.text((48, 26), date_text, font=fit("DejaVuSans-Bold", 58, date_text, W - 96), fill=(255, 255, 255))
sub_text = "THE WORLD IN ONE DAY  \u2014  FIVE STORIES THAT DEFINED IT"
d.text((48, 104), sub_text, font=fit("DejaVuSans-Bold", 28, sub_text, W - 96), fill=AMBER)

# --- art band: globe bursting out of the torn frame ---
art = Image.open(BASE).convert("RGB")
aw, ah = art.size
scale = max(W / aw, ART_H / ah)
art = art.resize((int(aw * scale), int(ah * scale)), Image.LANCZOS)
x0 = (art.width - W) // 2
y0 = (art.height - ART_H) // 2
img.paste(art.crop((x0, y0, x0 + W, y0 + ART_H)), (0, HEADER_H))
d.rectangle([0, HEADER_H + ART_H - 6, W, HEADER_H + ART_H], fill=RED)

# --- story rows ---
y = HEADER_H + ART_H + 6
row_h = (1024 - y) // 5
for i, (tag, color, head, body) in enumerate(STORIES):
    top = y + i * row_h
    if i % 2 == 1:
        d.rectangle([0, top, W, top + row_h], fill=(238, 233, 222))
    # number chip
    d.rounded_rectangle([36, top + 14, 92, top + row_h - 14], radius=10, fill=color)
    num = d.textbbox((0, 0), str(i + 1), font=F_HEAD)
    d.text((64 - (num[2] - num[0]) // 2, top + (row_h - (num[3] - num[1])) // 2 - 2),
           str(i + 1), font=F_HEAD, fill=(255, 255, 255))
    # tag + headline on one bold line, auto-fit; body line below
    head_text = tag + ":  " + head
    d.text((112, top + 8), head_text,
           font=fit("DejaVuSans-Bold", 29, head_text, HEADLINE_W), fill=INK)
    d.text((112, top + 46), body,
           font=fit("DejaVuSans", 24, body, BODY_W), fill=MUTED)

img.save(OUT, "PNG", optimize=True)
print("saved", OUT, img.size, os.path.getsize(OUT), "bytes")
