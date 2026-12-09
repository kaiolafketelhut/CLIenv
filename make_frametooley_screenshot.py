#!/usr/bin/env python3
"""make_frametooley_screenshot.py - Generate high-resolution PNG store screenshot for Frame Tooley."""
from PIL import Image, ImageDraw, ImageFont
import pathlib

def create_screenshot(output_path="frametooley_store_screenshot.png"):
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
    draw.rectangle([0, 0, width, 65], fill="#172554", outline="#1e40af", width=1)
    draw.rounded_rectangle([20, 12, 60, 52], radius=10, fill="#1e40af", outline="#60a5fa", width=2)
    draw.text((32, 20), "🎞️", fill="#ffffff", font=font_small)

    draw.text((75, 14), "Frame Tooley", fill="#ffffff", font=font_large)
    draw.text((200, 17), "Video Frame & Image Sequence Manager", fill="#60a5fa", font=font_small)
    draw.text((530, 17), "Store ID: 9N1T742QBWZX", fill="#34d399", font=font_small)
    draw.text((75, 38), "High-Resolution Frame Buffers, Indexing & Batch Processing", fill="#9ca3af", font=font_small)
    draw.text((1050, 22), "Publisher: Kai Olaf Ketelhut", fill="#34d399", font=font_small)

    # 2. Left Column: Engine Spec
    draw.rounded_rectangle([20, 85, 750, 380], radius=12, fill="#172554", outline="#1e40af", width=1)
    draw.rectangle([20, 85, 750, 125], fill="#1e40af")
    draw.ellipse([35, 102, 45, 112], fill="#60a5fa")
    draw.text((55, 100), "Video Frame & Sequence Core", fill="#ffffff", font=font_medium)

    draw.rounded_rectangle([40, 145, 370, 240], radius=8, fill="#1e40af", outline="#1d4ed8", width=1)
    draw.text((60, 160), "Architecture", fill="#9ca3af", font=font_small)
    draw.text((60, 190), "Python / Win32 FullTrust", fill="#38bdf8", font=font_medium)

    draw.rounded_rectangle([390, 145, 730, 240], radius=8, fill="#1e40af", outline="#1d4ed8", width=1)
    draw.text((410, 160), "Render Buffers", fill="#9ca3af", font=font_small)
    draw.text((410, 190), "3840x2160 @ 24fps Active", fill="#60a5fa", font=font_medium)

    draw.text((40, 275), "Status: Initialized & Active (RenderSequence_v1 Loaded)", fill="#34d399", font=font_small)
    draw.text((40, 305), "Manage, index, preview, and process high-resolution video frames.", fill="#9ca3af", font=font_small)

    # Left Column: Console Output
    draw.rounded_rectangle([20, 400, 750, 748], radius=12, fill="#172554", outline="#1e40af", width=1)
    draw.rectangle([20, 400, 750, 440], fill="#1e40af")
    draw.ellipse([35, 417, 45, 427], fill="#38bdf8")
    draw.text((55, 415), "Frame Tooley Console", fill="#ffffff", font=font_medium)

    shell_text = """> frame_manager.bat
======================================================================
 Frame Tooley - Video Frame and Image Sequence Manager [X64]
 Store ID: 9N1T742QBWZX | Publisher: Kai Olaf Ketelhut
======================================================================
[INFO] Initializing Frame Sequence Indexer...
[SCAN] RenderSequence_v1 (3840x2160, 24.0 fps)
[BUFFER] Frame buffers allocated and mapped successfully
[SUCCESS] Frame Tooley frame manager engine ready."""
    draw.multiline_text((35, 460), shell_text, fill="#60a5fa", font=font_mono, spacing=6)

    # Right Column: Supported Formats & Metadata
    draw.rounded_rectangle([770, 85, 1346, 420], radius=12, fill="#172554", outline="#1e40af", width=1)
    draw.rectangle([770, 85, 1346, 125], fill="#1e40af")
    draw.ellipse([785, 102, 795, 112], fill="#38bdf8")
    draw.text((805, 100), "Supported Frame Formats", fill="#ffffff", font=font_medium)

    file_types = [
        (".frame",   "Frame Tooley Sequence Workspace"),
        (".seq",     "Image Sequence Definition"),
        (".seqs",    "Multi-Sequence Bundle"),
        (".anim",    "Animation Timeline Config"),
    ]
    y_ft = 145
    for ext, desc in file_types:
        draw.rounded_rectangle([795, y_ft, 1320, y_ft + 50], radius=6, fill="#1e40af", outline="#1d4ed8", width=1)
        draw.text((815, y_ft + 16), ext, fill="#60a5fa", font=font_mono)
        draw.text((950, y_ft + 16), desc, fill="#9ca3af", font=font_small)
        y_ft += 62

    # Save Image
    img.save(output_path, "PNG")
    print(f"[OK] Generated Frame Tooley store screenshot at {output_path}")

if __name__ == "__main__":
    create_screenshot()
