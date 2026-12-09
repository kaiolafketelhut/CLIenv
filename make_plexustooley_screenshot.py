#!/usr/bin/env python3
"""make_plexustooley_screenshot.py - Generate high-resolution PNG store screenshot for Plexus Tooley."""
from PIL import Image, ImageDraw, ImageFont
import pathlib

def create_screenshot(output_path="plexustooley_store_screenshot.png"):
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
    draw.rectangle([0, 0, width, 65], fill="#061a24", outline="#0e3b4f", width=1)
    draw.rounded_rectangle([20, 12, 60, 52], radius=10, fill="#0e3b4f", outline="#22d3ee", width=2)
    draw.text((32, 20), "🌐", fill="#ffffff", font=font_small)

    draw.text((75, 14), "Plexus Tooley", fill="#ffffff", font=font_large)
    draw.text((205, 17), "Network and Node Connectivity Manager", fill="#22d3ee", font=font_small)
    draw.text((540, 17), "Store ID: 9NN3TH47X53R", fill="#34d399", font=font_small)
    draw.text((75, 38), "Mesh Topology Diagnostics, Active Nodes & Routing Tables", fill="#9ca3af", font=font_small)
    draw.text((1050, 22), "Publisher: Kai Olaf Ketelhut", fill="#34d399", font=font_small)

    # 2. Left Column: Engine Spec
    draw.rounded_rectangle([20, 85, 750, 380], radius=12, fill="#061a24", outline="#0e3b4f", width=1)
    draw.rectangle([20, 85, 750, 125], fill="#0e3b4f")
    draw.ellipse([35, 102, 45, 112], fill="#22d3ee")
    draw.text((55, 100), "Mesh Topology & Connectivity Core", fill="#ffffff", font=font_medium)

    draw.rounded_rectangle([40, 145, 370, 240], radius=8, fill="#0e3b4f", outline="#155e75", width=1)
    draw.text((60, 160), "Architecture", fill="#9ca3af", font=font_small)
    draw.text((60, 190), "Python / Win32 FullTrust", fill="#38bdf8", font=font_medium)

    draw.rounded_rectangle([390, 145, 730, 240], radius=8, fill="#0e3b4f", outline="#155e75", width=1)
    draw.text((410, 160), "Network Diagnostics", fill="#9ca3af", font=font_small)
    draw.text((410, 190), "128 Active Mesh Nodes", fill="#22d3ee", font=font_medium)

    draw.text((40, 275), "Status: Initialized & Connected to PLEXUS-NET-ALPHA", fill="#34d399", font=font_small)
    draw.text((40, 305), "Manage, diagnose, and visualize complex network topologies and active nodes.", fill="#9ca3af", font=font_small)

    # Left Column: Console Output
    draw.rounded_rectangle([20, 400, 750, 748], radius=12, fill="#061a24", outline="#0e3b4f", width=1)
    draw.rectangle([20, 400, 750, 440], fill="#0e3b4f")
    draw.ellipse([35, 417, 45, 427], fill="#38bdf8")
    draw.text((55, 415), "Plexus Tooley Network Console", fill="#ffffff", font=font_medium)

    shell_text = """> plexus_manager.bat
======================================================================
 Plexus Tooley - Network and Node Connectivity Manager [X64]
 Store ID: 9NN3TH47X53R | Publisher: Kai Olaf Ketelhut
======================================================================
[INFO] Initializing Plexus Mesh Topology Scanner...
[DISCOVERED] 128 Active Nodes in PLEXUS-NET-ALPHA
[DIAGNOSTICS] Latency nominal (1.4ms average route hop)
[SUCCESS] Plexus Tooley network engine ready."""
    draw.multiline_text((35, 460), shell_text, fill="#22d3ee", font=font_mono, spacing=6)

    # Right Column: Supported Formats & Metadata
    draw.rounded_rectangle([770, 85, 1346, 420], radius=12, fill="#061a24", outline="#0e3b4f", width=1)
    draw.rectangle([770, 85, 1346, 125], fill="#0e3b4f")
    draw.ellipse([785, 102, 795, 112], fill="#38bdf8")
    draw.text((805, 100), "Supported Plexus Formats", fill="#ffffff", font=font_medium)

    file_types = [
        (".plexus",  "Plexus Topology Workspace"),
        (".node",    "Active Node Configuration"),
        (".network", "Network Routing Table"),
        (".mesh",    "Distributed Mesh Profile"),
    ]
    y_ft = 145
    for ext, desc in file_types:
        draw.rounded_rectangle([795, y_ft, 1320, y_ft + 50], radius=6, fill="#0e3b4f", outline="#155e75", width=1)
        draw.text((815, y_ft + 16), ext, fill="#22d3ee", font=font_mono)
        draw.text((950, y_ft + 16), desc, fill="#9ca3af", font=font_small)
        y_ft += 62

    # Save Image
    img.save(output_path, "PNG")
    print(f"[OK] Generated Plexus Tooley store screenshot at {output_path}")

if __name__ == "__main__":
    create_screenshot()
