#!/usr/bin/env python3
"""make_fakzu_screenshot.py - Generate a professional 1366x768 PNG store screenshot for fakzu SPS Inertia Firmware & Connectivity."""
from PIL import Image, ImageDraw, ImageFont
import pathlib

def create_screenshot(output_path="fakzu_store_screenshot.png"):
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
    draw.rounded_rectangle([20, 12, 60, 52], radius=10, fill="#1f2937", outline="#f59e0b", width=2)
    draw.text((28, 20), "⚡", fill="#ffffff")

    # Title & Subtitle
    draw.text((75, 14), "fakzu", fill="#ffffff", font=font_large)
    draw.text((140, 17), "Full Trust Win32 Runtime", fill="#fbbf24", font=font_small)
    draw.text((315, 17), "Store ID: 9NLTBC4VRF33", fill="#34d399", font=font_small)
    draw.text((75, 38), "SPS Inertia Firmware & Connectivity Suite • Rotational Inertia Damping & SPS Link Diagnostics", fill="#9ca3af", font=font_small)

    # Publisher badge on right
    draw.text((1050, 22), "Publisher: Kai Olaf Ketelhut", fill="#34d399", font=font_small)

    # 2. Main Content Area (y: 65 to 768)
    # Left Column: Telemetry & Diagnostic Shell (x: 20 to 760)
    # Left Card 1: Telemetry Grid
    draw.rounded_rectangle([20, 85, 750, 360], radius=12, fill="#111827", outline="#1f2937", width=1)
    draw.rectangle([20, 85, 750, 125], fill="#1f2937")
    draw.ellipse([35, 102, 45, 112], fill="#f59e0b")
    draw.text((55, 100), "SPS Inertia Damping & Connectivity Telemetry", fill="#ffffff", font=font_medium)
    
    # Metric cards inside left card
    draw.rounded_rectangle([40, 145, 370, 240], radius=8, fill="#1f2937", outline="#374151", width=1)
    draw.text((60, 160), "Rotational Inertia Damping", fill="#9ca3af", font=font_small)
    draw.text((60, 190), "0.85 J/rad", fill="#ffffff", font=font_large)

    draw.rounded_rectangle([390, 145, 730, 240], radius=8, fill="#1f2937", outline="#374151", width=1)
    draw.text((410, 160), "SPS Protocol Latency", fill="#9ca3af", font=font_small)
    draw.text((410, 190), "1.2 ms (100% Stable)", fill="#34d399", font=font_large)

    draw.text((40, 265), "Plug & Play (PnP) Active Device: SPS Controller v4 over COM3", fill="#fbbf24", font=font_small)
    draw.text((40, 290), "Firmware Integrity Check: SHA-256 Verified (0xFA74...92)", fill="#9ca3af", font=font_small)

    # Left Card 2: Diagnostic Shell Output
    draw.rounded_rectangle([20, 380, 750, 748], radius=12, fill="#111827", outline="#1f2937", width=1)
    draw.rectangle([20, 380, 750, 420], fill="#1f2937")
    draw.ellipse([35, 397, 45, 407], fill="#38bdf8")
    draw.text((55, 395), "fakzu SPS Firmware Diagnostic Shell", fill="#ffffff", font=font_medium)

    shell_text = """> fakzu_manager.bat controller_v4.sps
[INFO] PnP device detected: SPS Controller v4 (COM3)
[INFO] Establishing SPS serial link over COM / TCP...
[SUCCESS] SPS Handshake OK. Inertia damping coefficient: 0.85 J/rad
[CYCLE 1] Inertia Delta: +0.02g | Connectivity: 100% Stable
[CYCLE 2] Inertia Delta: +0.01g | Connectivity: 100% Stable
[READY] fakzu SPS firmware running nominal."""
    draw.multiline_text((35, 440), shell_text, fill="#fbbf24", font=font_mono, spacing=6)

    # Right Column: Supported File Formats & Metadata (x: 770 to 1346)
    # Right Card 1: File Formats
    draw.rounded_rectangle([770, 85, 1346, 420], radius=12, fill="#111827", outline="#1f2937", width=1)
    draw.rectangle([770, 85, 1346, 125], fill="#1f2937")
    draw.ellipse([785, 102, 795, 112], fill="#38bdf8")
    draw.text((805, 100), "Supported Firmware & SPS File Formats", fill="#ffffff", font=font_medium)

    file_types = [
        (".sps",      "SPS Controller Config"),
        (".ino",      "Arduino Sketch"),
        (".hex",      "Binary Firmware"),
        (".firmware", "Inertia Profile"),
    ]
    y_ft = 145
    for ext, desc in file_types:
        draw.rounded_rectangle([795, y_ft, 1320, y_ft + 50], radius=6, fill="#1f2937", outline="#374151", width=1)
        draw.text((815, y_ft + 16), ext, fill="#fbbf24", font=font_mono)
        draw.text((930, y_ft + 16), desc, fill="#9ca3af", font=font_small)
        y_ft += 62

    # Right Card 2: Package Metadata
    draw.rounded_rectangle([770, 440, 1346, 748], radius=12, fill="#111827", outline="#1f2937", width=1)
    draw.rectangle([770, 440, 1346, 480], fill="#1f2937")
    draw.ellipse([785, 457, 795, 467], fill="#f43f5e")
    draw.text((805, 455), "Package & Store Metadata", fill="#ffffff", font=font_medium)

    meta_lines = [
        ("Store ID:", "9NLTBC4VRF33"),
        ("Identity Name:", "KaiOlafKetelhut.fakzu"),
        ("Display Name:", "fakzu"),
        ("Package Family (PFN):", "KaiOlafKetelhut.fakzu_qj63ffjeq4c9p"),
        ("Publisher SID:", "S-1-15-2-3900927537-...-1096787284"),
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
