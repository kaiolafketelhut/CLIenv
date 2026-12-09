#!/usr/bin/env python3
"""make_soundtooley_screenshot.py - Generate high-resolution PNG store screenshot for Sound Tooley."""
from PIL import Image, ImageDraw, ImageFont
import pathlib

def create_screenshot(output_path="soundtooley_store_screenshot.png"):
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
    draw.rectangle([0, 0, width, 65], fill="#181124", outline="#3b2857", width=1)
    draw.rounded_rectangle([20, 12, 60, 52], radius=10, fill="#3b2857", outline="#c084fc", width=2)
    draw.text((32, 20), "🎧", fill="#ffffff", font=font_small)

    draw.text((75, 14), "Sound Tooley", fill="#ffffff", font=font_large)
    draw.text((195, 17), "Sound Engine, Get Funky", fill="#c084fc", font=font_small)
    draw.text((450, 17), "Store ID: 9N53ZV49D95S", fill="#34d399", font=font_small)
    draw.text((75, 38), "Audio Synthesizer Engine & Real-Time DSP Pipeline", fill="#9ca3af", font=font_small)
    draw.text((1050, 22), "Publisher: Kai Olaf Ketelhut", fill="#34d399", font=font_small)

    # 2. Left Column: Engine Spec
    draw.rounded_rectangle([20, 85, 750, 380], radius=12, fill="#181124", outline="#3b2857", width=1)
    draw.rectangle([20, 85, 750, 125], fill="#3b2857")
    draw.ellipse([35, 102, 45, 112], fill="#c084fc")
    draw.text((55, 100), "Funky Audio Synthesizer & DSP Core", fill="#ffffff", font=font_medium)

    draw.rounded_rectangle([40, 145, 370, 240], radius=8, fill="#3b2857", outline="#4c1d95", width=1)
    draw.text((60, 160), "Architecture", fill="#9ca3af", font=font_small)
    draw.text((60, 190), "Python / Win32 FullTrust", fill="#38bdf8", font=font_medium)

    draw.rounded_rectangle([390, 145, 730, 240], radius=8, fill="#3b2857", outline="#4c1d95", width=1)
    draw.text((410, 160), "Audio Pipeline", fill="#9ca3af", font=font_small)
    draw.text((410, 190), "Real-time Basslines & Grooves", fill="#c084fc", font=font_medium)

    draw.text((40, 275), "Status: Initialized & Active (Synthesizer Ready to Get Funky)", fill="#34d399", font=font_small)
    draw.text((40, 305), "Unleash powerful audio synthesis, funky basslines, and DSP effects.", fill="#9ca3af", font=font_small)

    # Left Column: Console Output
    draw.rounded_rectangle([20, 400, 750, 748], radius=12, fill="#181124", outline="#3b2857", width=1)
    draw.rectangle([20, 400, 750, 440], fill="#3b2857")
    draw.ellipse([35, 417, 45, 427], fill="#38bdf8")
    draw.text((55, 415), "Sound Tooley Audio Engine Console", fill="#ffffff", font=font_medium)

    shell_text = """> sound_manager.bat
======================================================================
 Sound Tooley - Sound Engine (Get Funky) [X64]
 Store ID: 9N53ZV49D95S | Publisher: Kai Olaf Ketelhut
======================================================================
[INFO] Initializing Funky Audio Synthesizer Core...
[LOADED] Preset: Funky Moog / Slap Bass / Electric Clavinet
[DSP] Real-time audio DSP pipeline active at 44.1kHz
[SUCCESS] Sound Tooley audio engine ready. Let's get funky!"""
    draw.multiline_text((35, 460), shell_text, fill="#c084fc", font=font_mono, spacing=6)

    # Right Column: Supported Formats & Metadata
    draw.rounded_rectangle([770, 85, 1346, 420], radius=12, fill="#181124", outline="#3b2857", width=1)
    draw.rectangle([770, 85, 1346, 125], fill="#3b2857")
    draw.ellipse([785, 102, 795, 112], fill="#38bdf8")
    draw.text((805, 100), "Supported Sound Tooley Formats", fill="#ffffff", font=font_medium)

    file_types = [
        (".sound",   "Sound Tooley Project & Workspace"),
        (".audio",   "Audio Synthesizer Data Stream"),
        (".wav",     "High-Fidelity Audio Sample"),
        (".funky",   "Funky Groove & Bassline Preset"),
    ]
    y_ft = 145
    for ext, desc in file_types:
        draw.rounded_rectangle([795, y_ft, 1320, y_ft + 50], radius=6, fill="#3b2857", outline="#4c1d95", width=1)
        draw.text((815, y_ft + 16), ext, fill="#c084fc", font=font_mono)
        draw.text((950, y_ft + 16), desc, fill="#9ca3af", font=font_small)
        y_ft += 62

    # Save Image
    img.save(output_path, "PNG")
    print(f"[OK] Generated Sound Tooley store screenshot at {output_path}")

if __name__ == "__main__":
    create_screenshot()
