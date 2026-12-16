#!/usr/bin/env python3
"""
make_oeneye_defrag_v2_screenshot.py - Generate high-res 1920x1080 store screenshot for OENEYEdefrag v2.0.0.1 GUI Dashboard.
Copyright © Kai Olaf Ketelhut & Gemini AI Assistant
Store ID: 9PB13BMNJ52H
"""
from PIL import Image, ImageDraw, ImageFont
import pathlib

def create_screenshot(output_path="oeneye_defrag_v2_store_screenshot.png"):
    width, height = 1920, 1080
    img = Image.new("RGB", (width, height), color="#0b0f19")
    draw = ImageDraw.Draw(img)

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
    draw.rounded_rectangle([30, 18, 80, 72], radius=12, fill="#1f2937", outline="#3b82f6", width=2)
    draw.text((45, 28), "💽", fill="#ffffff")

    draw.text((105, 20), "OENEYEdefrag v2.0.0.1", fill="#ffffff", font=font_large)
    draw.text((340, 24), "GUI Dashboard Edition", fill="#34d399", font=font_medium)
    draw.text((610, 24), "Store ID: 9PB13BMNJ52H", fill="#60a5fa", font=font_medium)
    draw.text((105, 55), "Error 0x2350 Resolved • Interactive GUI Dashboard • Graphene 9Px Fixpoint Engine", fill="#9ca3af", font=font_small)

    draw.text((1500, 32), "Publisher: Kai Olaf Ketelhut", fill="#34d399", font=font_medium)

    # 2. Main Content Area (y: 90 to 1080)
    # Left Column: Telemetry & Cluster Map (x: 30 to 1080)
    draw.rounded_rectangle([30, 115, 1080, 500], radius=16, fill="#111827", outline="#1f2937", width=2)
    draw.rectangle([30, 115, 1080, 175], fill="#1f2937")
    draw.ellipse([50, 137, 66, 153], fill="#3b82f6")
    draw.text((80, 133), "DOS Defrag Cluster Map & GUI Status", fill="#ffffff", font=font_medium)
    
    draw.rounded_rectangle([60, 200, 540, 340], radius=12, fill="#1f2937", outline="#374151", width=1)
    draw.text((90, 225), "Defrag Optimization Status", fill="#9ca3af", font=font_small)
    draw.text((90, 265), "Optimized (100%)", fill="#34d399", font=font_large)

    draw.rounded_rectangle([570, 200, 1050, 340], radius=12, fill="#1f2937", outline="#374151", width=1)
    draw.text((600, 225), "Certification Policy 10.1.2.10", fill="#9ca3af", font=font_small)
    draw.text((600, 265), "Fully Compliant (GUI Active)", fill="#34d399", font=font_medium)

    draw.text((60, 375), "Runtime: FullTrust Win32 App (OeneyeDefragManager.exe -> defrag_gui.py)", fill="#60a5fa", font=font_small)
    draw.text((60, 415), "Error 0x2350 Message File Warning: Permanently Eliminated via Web UI", fill="#34d399", font=font_small)

    # Diagnostic Shell Output
    draw.rounded_rectangle([30, 530, 1080, 1050], radius=16, fill="#111827", outline="#1f2937", width=2)
    draw.rectangle([30, 530, 1080, 590], fill="#1f2937")
    draw.ellipse([50, 552, 66, 568], fill="#38bdf8")
    draw.text((80, 548), "OENEYEdefrag v2.0.0.1 Live Console Log", fill="#ffffff", font=font_medium)

    shell_text = """>[INIT] OENEYEdefrag v2.0.0.1 GUI Initialized successfully (Store ID: 9PB13BMNJ52H).
[READY] Waiting for Graphene fixpoint execution...
[DEFRAG] Starting Graphene 9Px lattice sector reallocation...
  - Sector block [0x00 - 0x7F]: Defragmented and aligned.
  - Sector block [0x80 - 0xFF]: Optimized.
[SUCCESS] Drive defragmentation complete. All sectors aligned. Error 0x2350 eliminated.
[SOLVER] Executing Graphene quadruple fixpoint iteration...
[SUCCESS] Fixpoint converged: x* = 1.48275910 (Delta < 1e-7)"""
    draw.multiline_text((60, 620), shell_text, fill="#60a5fa", font=font_mono, spacing=10)

    # Right Column: Architecture & Metadata (x: 1110 to 1890)
    draw.rounded_rectangle([1110, 115, 1890, 590], radius=16, fill="#111827", outline="#1f2937", width=2)
    draw.rectangle([1110, 115, 1890, 175], fill="#1f2937")
    draw.ellipse([1130, 137, 1146, 153], fill="#38bdf8")
    draw.text((1160, 133), "v2.0.0.1 Architecture Features", fill="#ffffff", font=font_medium)

    features = [
        ("GUI Dashboard", "Modern Tailwind/HTML interface hosted locally"),
        ("Error 0x2350 Fix", "Replaced raw batch prompt with interactive app"),
        ("Graphene 9Px", "Quadruple fixpoint calculation engine"),
        ("DOS Defrag Map", "Interactive block cluster visualizer"),
        ("Copyright", "© Kai Olaf Ketelhut & Gemini AI Assistant"),
    ]

    for idx, (k, v) in enumerate(features):
        y_pos = 205 + (idx * 72)
        draw.rounded_rectangle([1135, y_pos, 1865, y_pos + 60], radius=8, fill="#1f2937", outline="#374151", width=1)
        draw.text((1160, y_pos + 18), k, fill="#34d399", font=font_small)
        draw.text((1380, y_pos + 18), v, fill="#ffffff", font=font_small)

    # Right Card 2: Store Specification
    draw.rounded_rectangle([1110, 615, 1890, 1050], radius=16, fill="#111827", outline="#1f2937", width=2)
    draw.rectangle([1110, 615, 1890, 675], fill="#1f2937")
    draw.ellipse([1130, 637, 1146, 653], fill="#34d399")
    draw.text((1160, 633), "Partner Center Specification", fill="#ffffff", font=font_medium)

    store_specs = [
        ("Product ID", "9PB13BMNJ52H"),
        ("Package Name", "KaiOlafKetelhut.OENEYEdefrag"),
        ("Version", "2.0.0.1"),
        ("Execution", "FullTrust Win32 (runFullTrust)"),
        ("Publisher", "Kai Olaf Ketelhut"),
    ]

    for idx, (k, v) in enumerate(store_specs):
        y_pos = 705 + (idx * 62)
        draw.text((1160, y_pos), k, fill="#9ca3af", font=font_small)
        draw.text((1380, y_pos), v, fill="#ffffff", font=font_small)

    img.save(output_path, "PNG")
    print(f"Successfully generated {output_path} (1920x1080)")

if __name__ == "__main__":
    create_screenshot()
