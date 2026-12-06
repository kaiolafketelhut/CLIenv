#!/usr/bin/env python3
"""make_riscv_screenshot.py - Generate high-resolution PNG store screenshot for RISC-V Tooley."""
from PIL import Image, ImageDraw, ImageFont
import pathlib

def create_screenshot(output_path="riscv_tooley_store_screenshot.png"):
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
    draw.rounded_rectangle([20, 12, 60, 52], radius=10, fill="#1f2937", outline="#f43f5e", width=2)
    draw.text((28, 20), "RV", fill="#ffffff", font=font_large)

    draw.text((75, 14), "RISC-V Tooley", fill="#ffffff", font=font_large)
    draw.text((210, 17), "Full Trust Win32 Runtime", fill="#fb7185", font=font_small)
    draw.text((385, 17), "Store ID: 9NK7B2TLRWXL", fill="#34d399", font=font_small)
    draw.text((75, 38), "Bare-Metal Assembly & C Development Kit • RISC-V MAIN Vector & Toolchain Integration", fill="#9ca3af", font=font_small)
    draw.text((1050, 22), "Publisher: Kai Olaf Ketelhut", fill="#34d399", font=font_small)

    # 2. Left Column: Assembly & C Code Preview
    draw.rounded_rectangle([20, 85, 750, 420], radius=12, fill="#111827", outline="#1f2937", width=1)
    draw.rectangle([20, 85, 750, 125], fill="#1f2937")
    draw.ellipse([35, 102, 45, 112], fill="#f43f5e")
    draw.text((55, 100), "RISC-V MAIN Reset Entry (main.s)", fill="#ffffff", font=font_medium)

    asm_code = """.section .text
.globl _start

_start:
    li sp, 0x80000000        # Initialize stack pointer
    jal ra, main             # Call C main entry
_loop:
    wfi                      # Wait for interrupt / halt
    j _loop"""
    draw.multiline_text((35, 145), asm_code, fill="#fbcfe8", font=font_mono, spacing=6)

    # Left Column: Compilation Shell
    draw.rounded_rectangle([20, 440, 750, 748], radius=12, fill="#111827", outline="#1f2937", width=1)
    draw.rectangle([20, 440, 750, 480], fill="#1f2937")
    draw.ellipse([35, 457, 45, 467], fill="#38bdf8")
    draw.text((55, 455), "RISC-V Toolchain Compilation Shell", fill="#ffffff", font=font_medium)

    shell_text = """> riscv64-unknown-elf-gcc -nostdlib -Ttext=0x80000000 main.s main.c -o firmware.elf
[INFO] Compiling entry vector _start and main()...
[SUCCESS] Generated firmware.elf (14.2 KB) | Text: 512 B, Data: 32 B"""
    draw.multiline_text((35, 500), shell_text, fill="#fb7185", font=font_mono, spacing=6)

    # Right Column: File Associations & Metadata
    draw.rounded_rectangle([770, 85, 1346, 380], radius=12, fill="#111827", outline="#1f2937", width=1)
    draw.rectangle([770, 85, 1346, 125], fill="#1f2937")
    draw.ellipse([785, 102, 795, 112], fill="#38bdf8")
    draw.text((805, 100), "Supported File Associations", fill="#ffffff", font=font_medium)

    file_types = [
        (".s",   "RISC-V Assembly Source"),
        (".c",   "C Language Source"),
        (".h",   "Header File"),
        (".hex", "Firmware Hex Output"),
    ]
    y_ft = 145
    for ext, desc in file_types:
        draw.rounded_rectangle([795, y_ft, 1320, y_ft + 50], radius=6, fill="#1f2937", outline="#374151", width=1)
        draw.text((815, y_ft + 16), ext, fill="#fb7185", font=font_mono)
        draw.text((920, y_ft + 16), desc, fill="#9ca3af", font=font_small)
        y_ft += 62

    # Right Column: Metadata
    draw.rounded_rectangle([770, 400, 1346, 748], radius=12, fill="#111827", outline="#1f2937", width=1)
    draw.rectangle([770, 400, 1346, 440], fill="#1f2937")
    draw.ellipse([785, 417, 795, 427], fill="#f43f5e")
    draw.text((805, 415), "Package & Store Metadata", fill="#ffffff", font=font_medium)

    meta_lines = [
        ("Store ID:", "9NK7B2TLRWXL"),
        ("Identity Name:", "KaiOlafKetelhut.RISC-VTooley"),
        ("Display Name:", "RISC-V Tooley"),
        ("Package Family (PFN):", "KaiOlafKetelhut.RISC-VTooley_qj63ffjeq4c9p"),
        ("Publisher SID:", "S-1-15-2-1955902385-...-2366269767"),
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
