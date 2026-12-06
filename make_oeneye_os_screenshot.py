#!/usr/bin/env python3
"""make_oeneye_os_screenshot.py - Generate high-resolution PNG store screenshot for oeneyeOS QEMU Clone."""
from PIL import Image, ImageDraw, ImageFont
import pathlib

def create_screenshot(output_path="oeneye_os_store_screenshot.png"):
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
    draw.rounded_rectangle([20, 12, 60, 52], radius=10, fill="#1f2937", outline="#06b6d4", width=2)
    draw.text((28, 20), "OS", fill="#ffffff", font=font_large)

    draw.text((75, 14), "oeneyeOS", fill="#ffffff", font=font_large)
    draw.text((170, 17), "Full Trust Win32 Runtime", fill="#22d3ee", font=font_small)
    draw.text((345, 17), "Store ID: 9P5RS550FW4L", fill="#34d399", font=font_small)
    draw.text((75, 38), "QEMU Clone & Virtualization Hypervisor • Microkernel Bootloader & Virtual Disk Management", fill="#9ca3af", font=font_small)
    draw.text((1050, 22), "Publisher: Kai Olaf Ketelhut", fill="#34d399", font=font_small)

    # 2. Left Column: Telemetry & Hypervisor Console
    draw.rounded_rectangle([20, 85, 750, 360], radius=12, fill="#111827", outline="#1f2937", width=1)
    draw.rectangle([20, 85, 750, 125], fill="#1f2937")
    draw.ellipse([35, 102, 45, 112], fill="#06b6d4")
    draw.text((55, 100), "Virtual CPU & Memory Telemetry", fill="#ffffff", font=font_medium)

    draw.rounded_rectangle([40, 145, 370, 240], radius=8, fill="#1f2937", outline="#374151", width=1)
    draw.text((60, 160), "Virtual vCPU", fill="#9ca3af", font=font_small)
    draw.text((60, 190), "oeneye-vCPU v2.4", fill="#ffffff", font=font_large)

    draw.rounded_rectangle([390, 145, 730, 240], radius=8, fill="#1f2937", outline="#374151", width=1)
    draw.text((410, 160), "Allocated RAM", fill="#9ca3af", font=font_small)
    draw.text((410, 190), "4096 MB (Ext4 Root)", fill="#22d3ee", font=font_large)

    draw.text((40, 270), "Hypervisor State: Running (Virtual NVMe Controller Active)", fill="#34d399", font=font_small)
    draw.text((40, 295), "Microkernel Bootloader: Verified (SHA-256)", fill="#9ca3af", font=font_small)

    # Left Column: Hypervisor Console Output
    draw.rounded_rectangle([20, 380, 750, 748], radius=12, fill="#111827", outline="#1f2937", width=1)
    draw.rectangle([20, 380, 750, 420], fill="#1f2937")
    draw.ellipse([35, 397, 45, 407], fill="#38bdf8")
    draw.text((55, 395), "oeneyeOS QEMU Hypervisor Console", fill="#ffffff", font=font_medium)

    shell_text = """> oeneos.bat ubuntu_vm.img
[INIT] Loading oeneyeOS microkernel image (kernel.bin)...
[BOOT] Initializing virtual CPU (oeneye-vCPU v2.4)...
[BOOT] Mounting root filesystem (ext4 over virtual NVMe)...
[READY] oeneyeOS virtual machine running successfully."""
    draw.multiline_text((35, 440), shell_text, fill="#22d3ee", font=font_mono, spacing=6)

    # Right Column: Disk Formats & Metadata
    draw.rounded_rectangle([770, 85, 1346, 420], radius=12, fill="#111827", outline="#1f2937", width=1)
    draw.rectangle([770, 85, 1346, 125], fill="#1f2937")
    draw.ellipse([785, 102, 795, 112], fill="#38bdf8")
    draw.text((805, 100), "Supported Virtual Disk & ISO Formats", fill="#ffffff", font=font_medium)

    file_types = [
        (".img",    "Raw Disk Image"),
        (".qcow2",  "QEMU Copy-on-Write"),
        (".iso",    "Optical Disc Image"),
        (".bin",    "Microkernel Binary"),
    ]
    y_ft = 145
    for ext, desc in file_types:
        draw.rounded_rectangle([795, y_ft, 1320, y_ft + 50], radius=6, fill="#1f2937", outline="#374151", width=1)
        draw.text((815, y_ft + 16), ext, fill="#22d3ee", font=font_mono)
        draw.text((930, y_ft + 16), desc, fill="#9ca3af", font=font_small)
        y_ft += 62

    # Right Column: Metadata
    draw.rounded_rectangle([770, 440, 1346, 748], radius=12, fill="#111827", outline="#1f2937", width=1)
    draw.rectangle([770, 440, 1346, 480], fill="#1f2937")
    draw.ellipse([785, 457, 795, 467], fill="#f43f5e")
    draw.text((805, 455), "Package & Store Metadata", fill="#ffffff", font=font_medium)

    meta_lines = [
        ("Store ID:", "9P5RS550FW4L"),
        ("Identity Name:", "KaiOlafKetelhut.oeneyeOS"),
        ("Display Name:", "oeneyeOS"),
        ("Package Family (PFN):", "KaiOlafKetelhut.oeneyeOS_qj63ffjeq4c9p"),
        ("Publisher SID:", "S-1-15-2-3362710819-...-1868891151"),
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
