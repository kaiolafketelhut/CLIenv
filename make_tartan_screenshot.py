#!/usr/bin/env python3
"""make_tartan_screenshot.py - Generate a professional 1366x768 PNG store screenshot for Tartan Sett Maker 1.0.1.0."""
from PIL import Image, ImageDraw, ImageFont
import pathlib

def create_screenshot(output_path="tartan_store_screenshot.png"):
    width, height = 1366, 768
    img = Image.new("RGB", (width, height), color="#1b2124") # Dark theme tartan background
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
    draw.rectangle([0, 0, width, 65], fill="#111827", outline="#3b4549", width=1)
    draw.rounded_rectangle([20, 12, 60, 52], radius=10, fill="#262d31", outline="#6fc196", width=2)
    draw.text((28, 20), "🏴󠁧󠁢󠁳󠁣󠁴󠁿", fill="#ffffff", font=font_large)

    draw.text((75, 14), "Tartan Sett Maker v1.0.1.0", fill="#ffffff", font=font_large)
    draw.text((270, 17), "STA WebView2 Win32 Host", fill="#6fc196", font=font_small)
    draw.text((460, 17), "Publisher: Kai Olaf Ketelhut", fill="#9aa5a8", font=font_small)
    draw.text((75, 38), "Interactive Tartan Weave Generator • 2/2 Twill Canvas • Privacy Policy Integrated", fill="#9aa5a8", font=font_small)

    # 2. Left Column: Sett Controls & Color Palette
    draw.rounded_rectangle([20, 85, 520, 748], radius=12, fill="#262d31", outline="#3b4549", width=1)
    draw.rectangle([20, 85, 520, 125], fill="#1f2a2e")
    draw.ellipse([35, 102, 45, 112], fill="#6fc196")
    draw.text((55, 100), "Sett Controls & Color Swatches", fill="#e6e3dd", font=font_medium)

    controls_text = """Example setts:
  [ Blue and green check v ]

Thread count:
  B24 K4 G24 K4 R4

[x] Mirror at pivots (symmetrical sett)

Thread size: 3 px
  [------------------o------]

Colors (letter = color):
  [K] #14171a   [B] #1e3f78
  [G] #1f5a3a   [R] #b3202a
  [W] #ece8df   [Y] #e0b61e

[ Randomize ]         [ Save PNG ]"""
    draw.multiline_text((35, 145), controls_text, fill="#e6e3dd", font=font_mono, spacing=6)

    # 3. Right Column: Twill Weave Preview & Privacy Link
    draw.rounded_rectangle([540, 85, 1346, 748], radius=12, fill="#262d31", outline="#3b4549", width=1)
    draw.rectangle([540, 85, 1346, 125], fill="#1f2a2e")
    draw.ellipse([555, 102, 565, 112], fill="#6fc196")
    draw.text((575, 100), "Tartan Twill Preview Canvas & Privacy Policy", fill="#e6e3dd", font=font_medium)

    # Draw simulated tartan weave pattern grid in preview area
    grid_x, grid_y = 570, 145
    cell_size = 14
    for ry in range(24):
        for rx in range(48):
            color = "#1e3f78" if (rx + ry) % 4 < 2 else "#1f5a3a"
            if (rx * ry) % 7 == 0:
                color = "#b3202a"
            elif (rx + ry) % 9 == 0:
                color = "#14171a"
            draw.rectangle([grid_x + rx * cell_size, grid_y + ry * cell_size, grid_x + (rx+1) * cell_size - 1, grid_y + (ry+1) * cell_size - 1], fill=color)

    # Canvas info & Privacy Policy link box
    draw.text((570, 500), "24 threads per repeat, 2/2 twill. Sett repeats every 72 px.", fill="#9aa5a8", font=font_small)
    
    draw.rounded_rectangle([570, 560, 1316, 620], radius=8, fill="#1f2a2e", outline="#3b4549", width=1)
    draw.text((600, 580), "🔗 Privacy Policy: privacy.html (All data stays on device, no tracking)", fill="#6fc196", font=font_medium)

    img.save(output_path, "PNG")
    print(f"[OK] Generated Tartan 1.0.1.0 store screenshot at {output_path}")

if __name__ == "__main__":
    create_screenshot()
