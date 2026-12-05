#!/usr/bin/env python3
"""make_tooley_screenshot.py - Generate a professional 1366x768 PNG store screenshot for Tooley Oeneye & HOAI Software."""
from PIL import Image, ImageDraw, ImageFont
import pathlib

def create_screenshot(output_path="tooley_store_screenshot.png"):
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
    draw.rounded_rectangle([20, 12, 60, 52], radius=10, fill="#1f2937", outline="#10b981", width=2)
    draw.text((28, 20), "⚖️", fill="#ffffff")

    # Title & Subtitle
    draw.text((75, 14), "Tooley", fill="#ffffff", font=font_large)
    draw.text((140, 17), "Full Trust Win32 Runtime", fill="#34d399", font=font_small)
    draw.text((315, 17), "Store ID: 9N61PL3D2QP5", fill="#38bdf8", font=font_small)
    draw.text((75, 38), "Oeneye CLI & HOAI Architectural Services Software • Fee Calculator & Project Management", fill="#9ca3af", font=font_small)

    # Publisher badge on right
    draw.text((1050, 22), "Publisher: Kai Olaf Ketelhut", fill="#34d399", font=font_small)

    # 2. Main Content Area (y: 65 to 768)
    # Left Column: HOAI Fee Calculation Table & Console (x: 20 to 760)
    # Left Card 1: HOAI Fee Table
    draw.rounded_rectangle([20, 85, 750, 480], radius=12, fill="#111827", outline="#1f2937", width=1)
    draw.rectangle([20, 85, 750, 125], fill="#1f2937")
    draw.ellipse([35, 102, 45, 112], fill="#10b981")
    draw.text((55, 100), "HOAI Architectural Services Fee Calculator (Honorartabelle V. 2021)", fill="#ffffff", font=font_medium)
    
    table_headers = "Service Phase (LP)     Description                Weight     Fee (EUR)"
    draw.text((35, 145), table_headers, fill="#9ca3af", font=font_mono)
    draw.line([35, 168, 735, 168], fill="#374151", width=1)

    rows = [
        ("LP 1-3", "Grundlagenermittlung & Entwurf   26.0%", "14,300.00 €"),
        ("LP 4",   "Genehmigungsplanung            7.0%",  "3,850.00 €"),
        ("LP 5",   "Ausführungsplanung             25.0%", "13,750.00 €"),
        ("LP 6-8", "Vergabe, Objektüberwachung     39.0%", "21,450.00 €"),
        ("LP 9",   "Objektbetreuung                3.0%",  "1,650.00 €"),
    ]
    y_r = 185
    for lp, desc, fee in rows:
        draw.text((35, y_r), lp, fill="#34d399", font=font_mono)
        draw.text((160, y_r), desc, fill="#e5e7eb", font=font_mono)
        draw.text((580, y_r), fee, fill="#ffffff", font=font_mono)
        y_r += 32

    # Left Card 2: CLI Console Shell
    draw.rounded_rectangle([20, 500, 750, 748], radius=12, fill="#111827", outline="#1f2937", width=1)
    draw.rectangle([20, 500, 750, 540], fill="#1f2937")
    draw.ellipse([35, 517, 45, 527], fill="#38bdf8")
    draw.text((55, 515), "Oeneye CLI Execution & Project Shell", fill="#ffffff", font=font_medium)
    
    cli_out = """> tooley.bat project_alpha.hoai
[INFO] Initializing Oeneye HOAI fee calculation engine...
[INFO] Anrechenbare Kosten: 550,000.00 EUR (Honorartone III)
[RESULT] Total Honorar: 55,000.00 EUR (Netto)"""
    draw.multiline_text((35, 560), cli_out, fill="#34d399", font=font_mono, spacing=6)

    # Right Column: File Associations & Metadata (x: 770 to 1346)
    # Right Card 1: Supported File Types
    draw.rounded_rectangle([770, 85, 1346, 380], radius=12, fill="#111827", outline="#1f2937", width=1)
    draw.rectangle([770, 85, 1346, 125], fill="#1f2937")
    draw.ellipse([785, 102, 795, 112], fill="#38bdf8")
    draw.text((805, 100), "Supported File Associations & Standards", fill="#ffffff", font=font_medium)

    file_types = [
        (".hoai", "HOAI Project Config"),
        (".oen",  "Oeneye CLI Script"),
        (".json", "Structured Data"),
        (".txt",  "Report & Logs"),
    ]
    y_ft = 145
    for ext, desc in file_types:
        draw.rounded_rectangle([795, y_ft, 1320, y_ft + 45], radius=6, fill="#111827", outline="#374151", width=1)
        draw.text((815, y_ft + 14), ext, fill="#34d399", font=font_mono)
        draw.text((920, y_ft + 14), desc, fill="#9ca3af", font=font_small)
        y_ft += 55

    # Right Card 2: Package Metadata
    draw.rounded_rectangle([770, 400, 1346, 748], radius=12, fill="#111827", outline="#1f2937", width=1)
    draw.rectangle([770, 400, 1346, 440], fill="#1f2937")
    draw.ellipse([785, 417, 795, 427], fill="#f43f5e")
    draw.text((805, 415), "Package & Store Metadata", fill="#ffffff", font=font_medium)

    meta_lines = [
        ("Store ID:", "9N61PL3D2QP5"),
        ("Identity Name:", "KaiOlafKetelhut.Tooley"),
        ("Display Name:", "Tooley"),
        ("Package Family (PFN):", "KaiOlafKetelhut.Tooley_qj63ffjeq4c9p"),
        ("Publisher SID:", "S-1-15-2-3166590105-...-3168213349"),
    ]
    y_off = 465
    for label, val in meta_lines:
        draw.text((795, y_off), label, fill="#9ca3af", font=font_small)
        draw.text((980, y_off), val, fill="#ffffff", font=font_small)
        y_off += 28

    img.save(output_path, "PNG")
    print(f"[OK] Generated high-resolution store screenshot at {output_path}")

if __name__ == "__main__":
    create_screenshot()
