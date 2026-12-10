#!/usr/bin/env python3
"""make_tooley_png_screenshot.py - Generate a professional 1366x768 PNG store screenshot for Tooley PNG."""
from PIL import Image, ImageDraw, ImageFont
import pathlib

def create_screenshot(output_path="tooley_png_store_screenshot.png"):
    width, height = 1366, 768
    img = Image.new("RGB", (width, height), color="#0b0f19")
    draw = ImageDraw.Draw(img)

    # Try loading a system TTF font, fallback to default if not found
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

    # 1. Top Window Header Bar (y: 0 to 65)
    draw.rectangle([0, 0, width, 65], fill="#111827", outline="#1f2937", width=1)
    # Icon box
    draw.rounded_rectangle([20, 12, 60, 52], radius=10, fill="#1f2937", outline="#9333ea", width=2)
    draw.text((28, 20), "🖼️", fill="#ffffff")

    # Title & Subtitle
    draw.text((75, 14), "Tooley PNG", fill="#ffffff", font=font_large)
    draw.text((185, 17), "Full Trust Win32 Runtime", fill="#c084fc", font=font_small)
    draw.text((360, 17), "Store ID: 9NC2L13L85ND", fill="#34d399", font=font_small)
    draw.text((75, 38), "Content-to-PNG Generator • Batch Rasterization • File Type Association (.png, .txt, .json, .html)", fill="#9ca3af", font=font_small)

    # Publisher badge on right
    draw.text((1050, 22), "Publisher: Kai Olaf Ketelhut", fill="#34d399", font=font_small)

    # 2. Main Content Area (y: 65 to 768)
    # Left Column: Presented Content & Live Preview (x: 20 to 760)
    # Left Card 1: Presented Content Source
    draw.rounded_rectangle([20, 85, 750, 390], radius=12, fill="#111827", outline="#1f2937", width=1)
    draw.rectangle([20, 85, 750, 125], fill="#1f2937")
    draw.ellipse([35, 102, 45, 112], fill="#c084fc")
    draw.text((55, 100), "Presented Content Source (input_content.json)", fill="#ffffff", font=font_medium)
    
    json_text = """{\n  "title": "Tooley PNG Presentation Render",\n  "theme": "modern-dark",\n  "dimensions": [1920, 1080],\n  "elements": [\n    {"type": "heading", "text": "Automated Content to PNG"},\n    {"type": "badge", "text": "Store ID: 9NC2L13L85ND"},\n    {"type": "paragraph", "text": "Rasterizing structured text and HTML into high-density PNG bitmaps."}\n  ]\n}"""
    draw.multiline_text((35, 138), json_text, fill="#e9d5ff", font=font_mono, spacing=4)

    # Left Card 2: Generated PNG Output Preview
    draw.rounded_rectangle([20, 410, 750, 748], radius=12, fill="#111827", outline="#1f2937", width=1)
    draw.rectangle([20, 410, 750, 450], fill="#1f2937")
    draw.ellipse([35, 427, 45, 437], fill="#34d399")
    draw.text((55, 425), "Generated PNG Output Preview (1920x1080px • 24-bit RGB)", fill="#ffffff", font=font_medium)
    
    # Inner preview box
    draw.rounded_rectangle([40, 465, 730, 728], radius=8, fill="#1e1b4b", outline="#312e81", width=1)
    draw.text((250, 530), "Tooley PNG Presentation Render", fill="#ffffff", font=font_large)
    draw.rounded_rectangle([520, 565, 846, 595], radius=6, fill="#581c87", outline="#9333ea", width=1)
    draw.text((535, 572), "Store ID: 9NC2L13L85ND", fill="#f3e8ff", font=font_small)
    draw.text((120, 620), "Rasterizing structured text and HTML into high-density PNG bitmaps.", fill="#cbd5e1", font=font_small)

    # Right Column: Conversion Console & Metadata (x: 770 to 1346)
    # Right Card 1: Console & Logs
    draw.rounded_rectangle([770, 85, 1346, 520], radius=12, fill="#111827", outline="#1f2937", width=1)
    draw.rectangle([770, 85, 1346, 125], fill="#1f2937")
    draw.ellipse([785, 102, 795, 112], fill="#38bdf8")
    draw.text((805, 100), "Conversion Console & Execution Logs", fill="#ffffff", font=font_medium)

    console_log = """> TooleyPNGManager.exe input.json --format png
[INFO] Loading content parser engine...
[INFO] Parsing JSON structural nodes & layout tree...
[INFO] Resolving typography, color profiles & padding...
[INFO] Rendering virtual canvas (1920x1080)...
[SUCCESS] Generated output_render.png (342 KB)
[INFO] File type association registered for .png, .txt, .json, .html
[INFO] Full trust win32 sandbox active. Ready for batch rasterization."""
    draw.multiline_text((785, 140), console_log, fill="#38bdf8", font=font_mono, spacing=6)

    # Right Card 2: Package Metadata
    draw.rounded_rectangle([770, 540, 1346, 748], radius=12, fill="#111827", outline="#1f2937", width=1)
    draw.rectangle([770, 540, 1346, 580], fill="#1f2937")
    draw.ellipse([785, 557, 795, 567], fill="#f43f5e")
    draw.text((805, 555), "Package & Store Metadata", fill="#ffffff", font=font_medium)

    meta_lines = [
        ("Store ID:", "9NC2L13L85ND"),
        ("Identity Name:", "KaiOlafKetelhut.TooleyPNG"),
        ("Display Name:", "Tooley PNG"),
        ("Package Family (PFN):", "KaiOlafKetelhut.TooleyPNG_qj63ffjeq4c9p"),
        ("Publisher SID:", "S-1-15-2-787557418-...-2988820248"),
    ]
    y_off = 600
    for label, val in meta_lines:
        draw.text((795, y_off), label, fill="#9ca3af", font=font_small)
        draw.text((980, y_off), val, fill="#ffffff", font=font_small)
        y_off += 25

    img.save(output_path, "PNG")
    print(f"[OK] Generated high-resolution store screenshot at {output_path}")

if __name__ == "__main__":
    create_screenshot()
