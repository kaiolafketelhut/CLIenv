#!/usr/bin/env python3
"""make_tasktooley_screenshot.py - Generate high-resolution PNG store screenshot for Task Tooley."""
from PIL import Image, ImageDraw, ImageFont
import pathlib

def create_screenshot(output_path="tasktooley_store_screenshot.png"):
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
    draw.rounded_rectangle([20, 12, 60, 52], radius=10, fill="#1f2937", outline="#f97316", width=2)
    draw.text((30, 20), "⚡", fill="#ffffff", font=font_small)

    draw.text((75, 14), "Task Tooley", fill="#ffffff", font=font_large)
    draw.text((185, 17), "Task manager like app with autoexec", fill="#fb923c", font=font_small)
    draw.text((470, 17), "Store ID: 9MX15H6V2NLH", fill="#34d399", font=font_small)
    draw.text((75, 38), "Active Task Manager & Autoexec Runtime • File Association: .task, .autoexec", fill="#9ca3af", font=font_small)
    draw.text((1050, 22), "Publisher: Kai Olaf Ketelhut", fill="#34d399", font=font_small)

    # 2. Left Column: Task Manager & Autoexec Console
    draw.rounded_rectangle([20, 85, 750, 380], radius=12, fill="#111827", outline="#1f2937", width=1)
    draw.rectangle([20, 85, 750, 125], fill="#1f2937")
    draw.ellipse([35, 102, 45, 112], fill="#f97316")
    draw.text((55, 100), "Task Manager & Autoexec Runtime Spec", fill="#ffffff", font=font_medium)

    draw.rounded_rectangle([40, 145, 370, 240], radius=8, fill="#1f2937", outline="#374151", width=1)
    draw.text((60, 160), "Runtime Engine", fill="#9ca3af", font=font_small)
    draw.text((60, 190), "Python / Win32 FullTrust", fill="#38bdf8", font=font_medium)

    draw.rounded_rectangle([390, 145, 730, 240], radius=8, fill="#1f2937", outline="#374151", width=1)
    draw.text((410, 160), "Startup Automation", fill="#9ca3af", font=font_small)
    draw.text((410, 190), "autoexec.bat integration", fill="#fb923c", font=font_medium)

    draw.text((40, 275), "Status: Initialized & Monitoring (Running Task Processes)", fill="#34d399", font=font_small)
    draw.text((40, 305), "Task manager interface with automated background routine execution.", fill="#9ca3af", font=font_small)

    # Left Column: Console Output
    draw.rounded_rectangle([20, 400, 750, 748], radius=12, fill="#111827", outline="#1f2937", width=1)
    draw.rectangle([20, 400, 750, 440], fill="#1f2937")
    draw.ellipse([35, 417, 45, 427], fill="#38bdf8")
    draw.text((55, 415), "Task Tooley Console & Autoexec Log", fill="#ffffff", font=font_medium)

    shell_text = """> tasktooley_manager.bat
==========================================================
 Task Tooley - Task Manager App with Autoexec
 Store ID: 9MX15H6V2NLH | Publisher: Kai Olaf Ketelhut
==========================================================
[AUTOEXEC] Executing autoexec.bat tasks...
[AUTOEXEC] Task Tooley background services and startup tasks initializing...
[SUCCESS] Startup routine completed successfully."""
    draw.multiline_text((35, 460), shell_text, fill="#fb923c", font=font_mono, spacing=6)

    # Right Column: Supported Formats & Metadata
    draw.rounded_rectangle([770, 85, 1346, 420], radius=12, fill="#111827", outline="#1f2937", width=1)
    draw.rectangle([770, 85, 1346, 125], fill="#1f2937")
    draw.ellipse([785, 102, 795, 112], fill="#38bdf8")
    draw.text((805, 100), "Supported Task & Job Formats", fill="#ffffff", font=font_medium)

    file_types = [
        (".task",     "Task Configuration Spec"),
        (".job",      "Background Job Definition"),
        (".autoexec", "Automated Startup Script"),
        (".log",      "Execution Log File"),
    ]
    y_ft = 145
    for ext, desc in file_types:
        draw.rounded_rectangle([795, y_ft, 1320, y_ft + 50], radius=6, fill="#1f2937", outline="#374151", width=1)
        draw.text((815, y_ft + 16), ext, fill="#fb923c", font=font_mono)
        draw.text((950, y_ft + 16), desc, fill="#9ca3af", font=font_small)
        y_ft += 62

    # Right Column: Metadata
    draw.rounded_rectangle([770, 440, 1346, 748], radius=12, fill="#111827", outline="#1f2937", width=1)
    draw.rectangle([770, 440, 1346, 480], fill="#1f2937")
    draw.ellipse([785, 457, 795, 467], fill="#f43f5e")
    draw.text((805, 455), "Package & Store Metadata", fill="#ffffff", font=font_medium)

    meta_lines = [
        ("Store ID:", "9MX15H6V2NLH"),
        ("Identity Name:", "KaiOlafKetelhut.TaskTooley"),
        ("Display Name:", "Task Tooley"),
        ("Package Family (PFN):", "KaiOlafKetelhut.TaskTooley_qj63ffjeq4c9p"),
        ("Package SID:", "S-1-15-2-3680821787-..."),
        ("Publisher:", "CN=88544420-228E..."),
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
