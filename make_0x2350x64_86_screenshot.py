#!/usr/bin/env python3
"""
make_0x2350x64_86_screenshot.py - Generate a high-res 1920x1080 promotional PNG store screenshot for 0x2350x64_86.
Copyright © Kai Olaf Ketelhut & Gemini AI Assistant
Store ID: 9NWVXLGV8DVC
"""
from PIL import Image, ImageDraw, ImageFont
import pathlib

def create_screenshot(output_path="0x2350x64_86_store_screenshot.png"):
    width, height = 1920, 1080
    img = Image.new("RGB", (width, height), color="#0b0f19")
    draw = ImageDraw.Draw(img)

    # Try loading a system TTF font with larger sizes for 1920x1080
    font_large = font_medium = font_small = font_mono = None
    font_paths = [
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
        "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf",
        "/usr/share/fonts/truetype/freefont/FreeSansBold.ttf"
    ]
    mono_paths = [
        "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf",
        "/usr/share/fonts/truetype/liberation/LiberationMono-Regular.ttf"
    ]

    for p in font_paths:
        if pathlib.Path(p).exists():
            font_large = ImageFont.truetype(p, 24)
            font_medium = ImageFont.truetype(p, 18)
            font_small = ImageFont.truetype(p, 14)
            break
    for p in mono_paths:
        if pathlib.Path(p).exists():
            font_mono = ImageFont.truetype(p, 16)
            break

    if not font_large:
        font_large = ImageFont.load_default()
        font_medium = font_large
        font_small = font_large
        font_mono = font_large

    # 1. Top Window Header Bar (y: 0 to 90)
    draw.rectangle([0, 0, width, 90], fill="#111827", outline="#1f2937", width=2)
    # Icon box
    draw.rounded_rectangle([30, 18, 80, 72], radius=12, fill="#1f2937", outline="#3b82f6", width=2)
    draw.text((45, 28), "🔍", fill="#ffffff")

    # Title & Subtitle
    draw.text((105, 20), "0x2350x64_86", fill="#ffffff", font=font_large)
    draw.text((280, 24), "0x2350 Issues Helper Utility", fill="#34d399", font=font_medium)
    draw.text((610, 24), "Store ID: 9NWVXLGV8DVC", fill="#60a5fa", font=font_medium)
    draw.text((105, 55), "Put & Find Data Management Tool • © Kai Olaf Ketelhut & Gemini AI Assistant • Full Trust Win32", fill="#9ca3af", font=font_small)

    # Publisher badge on right
    draw.text((1500, 32), "Publisher: Kai Olaf Ketelhut", fill="#34d399", font=font_medium)

    # 2. Main Content Area (y: 90 to 1080)
    # Left Column: Telemetry & Diagnostic Shell (x: 30 to 1080)
    # Left Card 1: Telemetry Grid
    draw.rounded_rectangle([30, 115, 1080, 500], radius=16, fill="#111827", outline="#1f2937", width=2)
    draw.rectangle([30, 115, 1080, 175], fill="#1f2937")
    draw.ellipse([50, 137, 66, 153], fill="#3b82f6")
    draw.text((80, 133), "Data Index & Pattern Lookup Telemetry", fill="#ffffff", font=font_medium)
    
    # Metric cards inside left card
    draw.rounded_rectangle([60, 200, 540, 340], radius=12, fill="#1f2937", outline="#374151", width=1)
    draw.text((90, 225), "Stored Key-Value Records", fill="#9ca3af", font=font_small)
    draw.text((90, 265), "1,284 Indexed", fill="#ffffff", font=font_large)

    draw.rounded_rectangle([570, 200, 1050, 340], radius=12, fill="#1f2937", outline="#374151", width=1)
    draw.text((600, 225), "0x2350 Issue Helper Status", fill="#9ca3af", font=font_small)
    draw.text((600, 265), "Active & Synchronized", fill="#34d399", font=font_medium)

    draw.text((60, 375), "Storage Backend: Local JSON Store (0x2350x64_86_store.json)", fill="#60a5fa", font=font_small)
    draw.text((60, 415), "Copyright: © Kai Olaf Ketelhut & Gemini AI Assistant", fill="#34d399", font=font_small)

    # Left Card 2: Diagnostic Shell Output
    draw.rounded_rectangle([30, 530, 1080, 1050], radius=16, fill="#111827", outline="#1f2937", width=2)
    draw.rectangle([30, 530, 1080, 590], fill="#1f2937")
    draw.ellipse([50, 552, 66, 568], fill="#38bdf8")
    draw.text((80, 548), "0x2350x64_86 Interactive Shell", fill="#ffffff", font=font_medium)

    shell_text = """> python3 0x2350x64_86.py put issue_2350 "Memory allocation boundary check on 0x2350"
[SUCCESS] Stored key 'issue_2350' -> 'Memory allocation boundary check on 0x2350' (© Kai Olaf Ketelhut & Gemini AI Assistant)

> python3 0x2350x64_86.py find 2350
=== 0x2350x64_86 Search Results for '2350' (© Kai Olaf Ketelhut & Gemini AI Assistant) ===
  Key: issue_2350 | Value: Memory allocation boundary check on 0x2350 | Author: © Kai Olaf Ketelhut & Gemini AI Assistant"""
    draw.multiline_text((60, 620), shell_text, fill="#60a5fa", font=font_mono, spacing=10)

    # Right Column: Supported Modes & Metadata (x: 1110 to 1890)
    # Right Card 1: Supported Commands
    draw.rounded_rectangle([1110, 115, 1890, 590], radius=16, fill="#111827", outline="#1f2937", width=2)
    draw.rectangle([1110, 115, 1890, 175], fill="#1f2937")
    draw.ellipse([1130, 137, 1146, 153], fill="#38bdf8")
    draw.text((1160, 133), "Core Commands & Capabilities", fill="#ffffff", font=font_medium)

    commands = [
        ("put [key] [val]", "Store key-value record locally with attribution"),
        ("find [query]", "Search indexed records by substring/pattern"),
        ("list", "Display all records in local store database"),
        ("Store ID", "9NWVXLGV8DVC"),
        ("Execution", "FullTrust Win32 (runFullTrust)"),
    ]

    for idx, (k, v) in enumerate(commands):
        y_pos = 205 + (idx * 72)
        draw.rounded_rectangle([1135, y_pos, 1865, y_pos + 60], radius=8, fill="#1f2937", outline="#374151", width=1)
        draw.text((1160, y_pos + 18), k, fill="#34d399", font=font_small)
        draw.text((1380, y_pos + 18), v, fill="#ffffff", font=font_small)

    # Right Card 2: MSIX & Store Integration
    draw.rounded_rectangle([1110, 615, 1890, 1050], radius=16, fill="#111827", outline="#1f2937", width=2)
    draw.rectangle([1110, 615, 1890, 675], fill="#1f2937")
    draw.ellipse([1130, 637, 1146, 653], fill="#34d399")
    draw.text((1160, 633), "Package & Identity Specification", fill="#ffffff", font=font_medium)

    store_specs = [
        ("Package Name", "KaiOlafKetelhut.0x2350x6486"),
        ("Publisher", "CN=88544420-228E-4D31-8839-1D4CADF99C43"),
        ("Package Family", "KaiOlafKetelhut.0x2350x6486_qj63ffjeq4c9p"),
        ("Package SID", "S-1-15-2-735769199-4293917132..."),
        ("Architectures", "Universal MSIX Bundle (x64 & x86)"),
    ]

    for idx, (k, v) in enumerate(store_specs):
        y_pos = 705 + (idx * 62)
        draw.text((1160, y_pos), k, fill="#9ca3af", font=font_small)
        draw.text((1380, y_pos), v, fill="#ffffff", font=font_small)

    img.save(output_path, "PNG")
    print(f"Successfully generated {output_path} (1920x1080)")

if __name__ == "__main__":
    create_screenshot()
