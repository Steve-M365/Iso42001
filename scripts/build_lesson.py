#!/usr/bin/env python3
"""Render a lesson MP4: title slide (PIL) + narration MP3 -> ffmpeg mux.
Usage: build_lesson.py <title> <subtitle> <narration.mp3> <out.mp4>"""
import sys, subprocess
from PIL import Image, ImageDraw, ImageFont
title, subtitle, audio, out = sys.argv[1:5]
img = Image.new("RGB", (1920, 1080), (16, 24, 40))
d = ImageDraw.Draw(img)
try:
    f1 = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 72)
    f2 = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 40)
except Exception:
    f1 = f2 = ImageFont.load_default()
d.rectangle([0, 980, 1920, 1080], fill=(0, 150, 136))
d.text((120, 380), title, font=f1, fill=(255, 255, 255))
d.text((120, 500), subtitle, font=f2, fill=(180, 200, 220))
d.text((120, 1010), "ISO/IEC 42001 Study Series — original material", font=f2, fill=(255,255,255))
slide = "/tmp/lesson-slide.png"; img.save(slide)
subprocess.run(["ffmpeg","-y","-loop","1","-i",slide,"-i",audio,
  "-c:v","libx264","-tune","stillimage","-c:a","aac","-b:a","160k",
  "-pix_fmt","yuv420p","-shortest",out], check=True)
print(out)
