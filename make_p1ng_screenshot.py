#!/usr/bin/env python3
"""make_p1ng_screenshot.py - Generate a professional 1366x768 PNG store screenshot for p1ng with Xbox Live Creators Program integration."""
from PIL import Image, ImageDraw, ImageFont
import pathlib

def create_screenshot(output_path="p1ng_store_screenshot.png"):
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
    draw.rounded_rectangle([20, 12, 60, 52], radius=10, fill="#1f2937", outline="#3b82f6", width=2)
    draw.text((28, 20), "🏓", fill="#ffffff")

    # Title & Subtitle
    draw.text((75, 14), "p1ng", fill="#ffffff", font=font_large)
    draw.text((130, 17), "Xbox Live Creators Program", fill="#34d399", font=font_small)
    draw.text((330, 17), "Store ID: 9N345CMT5TG1", fill="#60a5fa", font=font_small)
    draw.text((75, 38), "Custom Network Ping Utility (ICMP/TCP) • Xbox Live Title ID: 1619089434 • Sandbox: TVSFZH.58", fill="#9ca3af", font=font_small)

    # Publisher badge on right
    draw.text((1030, 22), "Publisher: Kai Olaf Ketelhut", fill="#34d399", font=font_small)

    # 2. Main Content Area (y: 65 to 768)
    # Left Column: Telemetry & Diagnostic Shell (x: 20 to 760)
    # Left Card 1: Telemetry Grid
    draw.rounded_rectangle([20, 85, 750, 360], radius=12, fill="#111827", outline="#1f2937", width=1)
    draw.rectangle([20, 85, 750, 125], fill="#1f2937")
    draw.ellipse([35, 102, 45, 112], fill="#3b82f6")
    draw.text((55, 100), "Network Ping Latency & Xbox Live Telemetry", fill="#ffffff", font=font_medium)
    
    # Metric cards inside left card
    draw.rounded_rectangle([40, 145, 370, 240], radius=8, fill="#1f2937", outline="#374151", width=1)
    draw.text((60, 160), "Round Trip Time (RTT Avg)", fill="#9ca3af", font=font_small)
    draw.text((60, 190), "14.2 ms (Stable)", fill="#ffffff", font=font_large)

    draw.rounded_rectangle([390, 145, 730, 240], radius=8, fill="#1f2937", outline="#374151", width=1)
    draw.text((410, 160), "Xbox Live Connection", fill="#9ca3af", font=font_small)
    draw.text((410, 190), "Connected (Sandbox TVSFZH.58)", fill="#34d399", font=font_small)

    draw.text((40, 265), "Target Host: google.com (142.250.190.46) | Size: 56 bytes", fill="#60a5fa", font=font_small)
    draw.text((40, 290), "Raw Socket ICMP Mode: Enabled (runFullTrust Capability Active)", fill="#34d399", font=font_small)

    # Left Card 2: Diagnostic Shell Output
    draw.rounded_rectangle([20, 380, 750, 748], radius=12, fill="#111827", outline="#1f2937", width=1)
    draw.rectangle([20, 380, 750, 420], fill="#1f2937")
    draw.ellipse([35, 397, 45, 407], fill="#38bdf8")
    draw.text((55, 395), "p1ng Interactive Diagnostic Shell", fill="#ffffff", font=font_medium)

    shell_text = """> python3 ping.py -c 4 google.com
PING google.com (142.250.190.46) 56(84) bytes of data.
64 bytes from 142.250.190.46: icmp_seq=1 ttl=117 time=13.8 ms
64 bytes from 142.250.190.46: icmp_seq=2 ttl=117 time=14.2 ms
64 bytes from 142.250.190.46: icmp_seq=3 ttl=117 time=14.8 ms
64 bytes from 142.250.190.46: icmp_seq=4 ttl=117 time=14.0 ms

--- google.com ping statistics ---
4 packets transmitted, 4 received, 0.0% packet loss
rtt min/avg/max/mdev = 13.800/14.200/14.800/0.400 ms"""
    draw.multiline_text((35, 440), shell_text, fill="#60a5fa", font=font_mono, spacing=6)

    # Right Column: Supported Modes & Metadata (x: 770 to 1346)
    # Right Card 1: Supported Modes
    draw.rounded_rectangle([770, 85, 1346, 420], radius=12, fill="#111827", outline="#1f2937", width=1)
    draw.rectangle([770, 85, 1346, 125], fill="#1f2937")
    draw.ellipse([785, 102, 795, 112], fill="#38bdf8")
    draw.text((805, 100), "Xbox Live Creators Program Configuration", fill="#ffffff", font=font_medium)

    xbox_specs = [
        ("Title ID (decimal)", "1619089434"),
        ("SCID", "00000000-0000-0000-0000-00006081581a"),
        ("Sandbox ID", "TVSFZH.58"),
        ("Store ID", "9N345CMT5TG1"),
        ("Execution", "FullTrust Win32 (runFullTrust)"),
    ]

    for idx, (k, v) in enumerate(xbox_specs):
        y_pos = 145 + (idx * 58)
        draw.rounded_rectangle([790, y_pos, 1326, y_pos + 46], radius=6, fill="#1f2937", outline="#374151", width=1)
        draw.text((810, y_pos + 14), k, fill="#34d399", font=font_small)
        draw.text((950, y_pos + 14), v, fill="#ffffff", font=font_small)

    # Right Card 2: MSIX & Store Integration
    draw.rounded_rectangle([770, 440, 1346, 748], radius=12, fill="#111827", outline="#1f2937", width=1)
    draw.rectangle([770, 440, 1346, 480], fill="#1f2937")
    draw.ellipse([785, 457, 795, 467], fill="#34d399")
    draw.text((805, 455), "Package & Identity Specification", fill="#ffffff", font=font_medium)

    store_specs = [
        ("Package Name", "KaiOlafKetelhut.p1ng"),
        ("Publisher", "CN=88544420-228E-4D31-8839-1D4CADF99C43"),
        ("Package Family", "KaiOlafKetelhut.p1ng_qj63ffjeq4c9p"),
        ("Package SID", "S-1-15-2-1928329770-3864825232..."),
        ("Architectures", "Universal MSIX Bundle (x64 & x86)"),
    ]

    for idx, (k, v) in enumerate(store_specs):
        y_pos = 505 + (idx * 42)
        draw.text((805, y_pos), k, fill="#9ca3af", font=font_small)
        draw.text((980, y_pos), v, fill="#ffffff", font=font_small)

    img.save(output_path, "PNG")
    print(f"Successfully generated {output_path}")

if __name__ == "__main__":
    create_screenshot()
