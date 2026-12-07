#!/usr/bin/env python3
"""make_oeneye_defrag_screenshot.py - Generate high-resolution PNG store screenshot for OENEYEdefrag."""
from PIL import Image, ImageDraw, ImageFont
import pathlib

def create_screenshot(output_path="oeneye_defrag_store_screenshot.png"):
    width, height = 1366, 768
    img = Image.new("RGB", (width, height), color="#0b0f19")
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
    draw.rectangle([0, 0, width, 65], fill="#111827", outline="#1f2937", width=1)
    draw.rounded_rectangle([20, 12, 60, 52], radius=10, fill="#1f2937", outline="#14b8a6", width=2)
    draw.text((28, 20), "9Px", fill="#ffffff", font=font_medium)

    draw.text((75, 14), "OENEYEdefrag", fill="#ffffff", font=font_large)
    draw.text((215, 17), "Full Trust Win32 Runtime", fill="#2dd4bf", font=font_small)
    draw.text((390, 17), "Store ID: 9PB13BMNJ52H", fill="#34d399", font=font_small)
    draw.text((75, 38), "Graphene Fixpoint & Quadruple Calculation Model Engine • 9Px Central Point Optimization", fill="#9ca3af", font=font_small)
    draw.text((1050, 22), "Publisher: Kai Olaf Ketelhut", fill="#34d399", font=font_small)

    # 2. Left Column: Graphene 9Px Fixpoint Iteration Table
    draw.rounded_rectangle([20, 85, 750, 420], radius=12, fill="#111827", outline="#1f2937", width=1)
    draw.rectangle([20, 85, 750, 125], fill="#1f2937")
    draw.ellipse([35, 102, 45, 112], fill="#14b8a6")
    draw.text((55, 100), "Graphene 9Px Quadruple Fixpoint Iteration Model", fill="#ffffff", font=font_medium)

    table_header = "Iteration       Fixpoint Value (x)      Delta (Δ)       Status"
    draw.text((35, 145), table_header, fill="#9ca3af", font=font_mono)
    draw.line([35, 168, 735, 168], fill="#374151", width=1)

    rows = [
        ("Iteration 1", "1.28234198", "2.82e-1", "ITERATING"),
        ("Iteration 2", "1.38541290", "1.03e-1", "ITERATING"),
        ("Iteration 3", "1.39120411", "5.79e-3", "CONVERGING"),
        ("Iteration 4", "1.39150244", "2.98e-4", "CONVERGING"),
        ("Iteration 5", "1.39151209", "9.65e-8", "CONVERGED (*)"),
    ]
    y_r = 185
    for it, val, delta, st in rows:
        draw.text((35, y_r), it, fill="#2dd4bf", font=font_mono)
        draw.text((195, y_r), val, fill="#ffffff", font=font_mono)
        draw.text((435, y_r), delta, fill="#34d399", font=font_mono)
        draw.text((595, y_r), st, fill="#fbbf24" if "ITER" in st else "#34d399", font=font_mono)
        y_r += 32

    # Left Column: Shell & MAIN.P7X verification
    draw.rounded_rectangle([20, 440, 750, 748], radius=12, fill="#111827", outline="#1f2937", width=1)
    draw.rectangle([20, 440, 750, 480], fill="#1f2937")
    draw.ellipse([35, 457, 45, 467], fill="#38bdf8")
    draw.text((55, 455), "OENEYEdefrag Engine Shell & MAIN.P7X Verification", fill="#ffffff", font=font_medium)

    shell_text = """> defrag_manager.bat model_9px.graphene
[INIT] Initializing Graphene lattice matrix (9x9 central node)...
[SUCCESS] Graphene 9Px Central Fixpoint converged at: x* = 1.39151209
[SIGNATURE] MAIN.P7X cryptographically verified (SHA-256 + PKCS#7)."""
    draw.multiline_text((35, 500), shell_text, fill="#2dd4bf", font=font_mono, spacing=6)

    # Right Column: Model Formats & Metadata
    draw.rounded_rectangle([770, 85, 1346, 420], radius=12, fill="#111827", outline="#1f2937", width=1)
    draw.rectangle([770, 85, 1346, 125], fill="#1f2937")
    draw.ellipse([785, 102, 795, 112], fill="#38bdf8")
    draw.text((805, 100), "Supported Model & Fixpoint File Types", fill="#ffffff", font=font_medium)

    file_types = [
        (".graphene", "Graphene Lattice"),
        (".9px",      "9Px Central Matrix"),
        (".fix",      "Fixpoint Descriptor"),
        (".defrag",   "Lattice Realignment"),
    ]
    y_ft = 145
    for ext, desc in file_types:
        draw.rounded_rectangle([795, y_ft, 1320, y_ft + 50], radius=6, fill="#1f2937", outline="#374151", width=1)
        draw.text((815, y_ft + 16), ext, fill="#2dd4bf", font=font_mono)
        draw.text((950, y_ft + 16), desc, fill="#9ca3af", font=font_small)
        y_ft += 62

    # Right Column: Metadata
    draw.rounded_rectangle([770, 440, 1346, 748], radius=12, fill="#111827", outline="#1f2937", width=1)
    draw.rectangle([770, 440, 1346, 480], fill="#1f2937")
    draw.ellipse([785, 457, 795, 467], fill="#f43f5e")
    draw.text((805, 455), "Package & Store Metadata", fill="#ffffff", font=font_medium)

    meta_lines = [
        ("Store ID:", "9PB13BMNJ52H"),
        ("Identity Name:", "KaiOlafKetelhut.OENEYEdefrag"),
        ("Display Name:", "OENEYEdefrag"),
        ("Package Family (PFN):", "KaiOlafKetelhut.OENEYEdefrag_qj63ffjeq4c9p"),
        ("Publisher SID:", "S-1-15-2-663899859-...-2808928255"),
    ]
    y_off = 505
    for label, val in meta_lines:
        draw.text((795, y_off), label, fill="#9ca3af", font=font_small)
        draw.text((980, y_off), val, fill="#ffffff", font=font_small)
        y_off += 28

    img.save(output_path, "PNG")
    print(f"[OK] Generated high-resolution store screenshot at {output_path}")

if __name__ == "__main__":
    create_screenshot()
