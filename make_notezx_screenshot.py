#!/usr/bin/env python3
"""make_notezx_screenshot.py - Generate high-resolution PNG store screenshot for Notez X:."""
from PIL import Image, ImageDraw, ImageFont
import pathlib

def create_screenshot(output_path="notezx_store_screenshot.png"):
    width, height = 1366, 768
    img = Image.new("RGB", (width, height), color="#0f172a")
    draw = ImageDraw.Draw(img)

    font_large = font_medium = font_small = font_mono = None
    font_paths = [
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
        "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"
    ]
    mono_paths = [
        "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf",
        "/usr/share/fonts/truetype/liberation/LiberationMono-Regular.ttf"
    ]

    for p in font_paths:
        if pathlib.Path(p).exists():
            font_large = ImageFont.truetype(p, 18)
            font_medium = ImageFont.truetype(p, 14)
            font_small = ImageFont.truetype(p, 12)
            break
    for p in mono_paths:
        if pathlib.Path(p).exists():
            font_mono = ImageFont.truetype(p, 13)
            break

    if not font_large:
        font_large = ImageFont.load_default()
        font_medium = font_large
        font_small = font_large
        font_mono = font_large

    # 1. Header Bar
    draw.rectangle([0, 0, width, 65], fill="#1e1b4b", outline="#312e81", width=1)
    draw.rounded_rectangle([20, 12, 60, 52], radius=10, fill="#312e81", outline="#818cf8", width=2)
    draw.text((32, 20), "🎵", fill="#ffffff", font=font_small)

    draw.text((75, 14), "Notez X:", fill="#ffffff", font=font_large)
    draw.text((160, 17), "Vatican Archive Musical Notes Organizer", fill="#818cf8", font=font_small)
    draw.text((490, 17), "Store ID: 9N69Q5W7BJLJ", fill="#34d399", font=font_small)
    draw.text((75, 38), "Archival Program • X: Network Folder: X:\\VaticanArchives\\MusicalNotes", fill="#9ca3af", font=font_small)
    draw.text((1050, 22), "Publisher: Kai Olaf Ketelhut", fill="#34d399", font=font_small)

    # 2. Left Column: Vatican Archive Engine Spec
    draw.rounded_rectangle([20, 85, 750, 380], radius=12, fill="#1e1b4b", outline="#312e81", width=1)
    draw.rectangle([20, 85, 750, 125], fill="#312e81")
    draw.ellipse([35, 102, 45, 112], fill="#818cf8")
    draw.text((55, 100), "Vatican Archive Repository & X: Network Storage", fill="#ffffff", font=font_medium)

    draw.rounded_rectangle([40, 145, 370, 240], radius=8, fill="#312e81", outline="#4338ca", width=1)
    draw.text((60, 160), "Archival Engine", fill="#9ca3af", font=font_small)
    draw.text((60, 190), "Python / Win32 FullTrust", fill="#38bdf8", font=font_medium)

    draw.rounded_rectangle([390, 145, 730, 240], radius=8, fill="#312e81", outline="#4338ca", width=1)
    draw.text((410, 160), "Network Storage Target", fill="#9ca3af", font=font_small)
    draw.text((410, 190), "X:\\VaticanArchives\\MusicalNotes", fill="#818cf8", font=font_medium)

    draw.text((40, 275), "Status: Initialized & Connected to Vatican Apostolic Archive Index", fill="#34d399", font=font_small)
    draw.text((40, 305), "Organize centuries of Gregorian chants, sacred polyphony, and musical manuscripts.", fill="#9ca3af", font=font_small)

    # Left Column: Console Output
    draw.rounded_rectangle([20, 400, 750, 748], radius=12, fill="#1e1b4b", outline="#312e81", width=1)
    draw.rectangle([20, 400, 750, 440], fill="#312e81")
    draw.ellipse([35, 417, 45, 427], fill="#38bdf8")
    draw.text((55, 415), "Notez X: Archive Engine Console", fill="#ffffff", font=font_medium)

    shell_text = """> notez_archive.bat
======================================================================
 Notez X: - Vatican Archive Musical Notes Organizer [X64]
 Store ID: 9N69Q5W7BJLJ | Publisher: Kai Olaf Ketelhut
======================================================================
[INFO] Scanning Vatican Archive Repository Index...
[LOADED] VAT-MUS-001: Misszale Gregoriana Codex I (Century XV)
[LOADED] VAT-MUS-002: Polyphonic Motets of Sistine Chapel (Century XVI)
[SYNC] Successfully synchronized with X:\\VaticanArchives\\MusicalNotes
[SUCCESS] Archival engine ready for musical note organization."""
    draw.multiline_text((35, 460), shell_text, fill="#818cf8", font=font_mono, spacing=6)

    # Right Column: Supported Formats & Metadata
    draw.rounded_rectangle([770, 85, 1346, 420], radius=12, fill="#1e1b4b", outline="#312e81", width=1)
    draw.rectangle([770, 85, 1346, 125], fill="#312e81")
    draw.ellipse([785, 102, 795, 112], fill="#38bdf8")
    draw.text((805, 100), "Supported Notez X: Document Formats", fill="#ffffff", font=font_medium)

    file_types = [
        (".notez",   "Notez X Archival Database Package"),
        (".mus",     "Musical Notation & Score Document"),
        (".vatican", "Vatican Apostolic Archive Record"),
        (".mei",     "Music Encoding Initiative XML Score"),
    ]
    y_ft = 145
    for ext, desc in file_types:
        draw.rounded_rectangle([795, y_ft, 1320, y_ft + 50], radius=6, fill="#312e81", outline="#4338ca", width=1)
        draw.text((815, y_ft + 16), ext, fill="#818cf8", font=font_mono)
        draw.text((950, y_ft + 16), desc, fill="#9ca3af", font=font_small)
        y_ft += 62

    # Save Image
    img.save(output_path, "PNG")
    print(f"[OK] Generated Notez X: store screenshot at {output_path}")

if __name__ == "__main__":
    create_screenshot()
