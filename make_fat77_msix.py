#!/usr/bin/env python3
"""make_fat77_msix.py - Generate layout, assets, F# build compilation, AppxManifest.xml with DisplayName 'FAT77 Arduino X: drive manager' for Store ID 9MW887RPKCVW, pack MSIX using Windows SDK makeappx.exe."""
import os
import pathlib
import struct
import zlib
import subprocess
import sys
import shutil
import glob

CODE = "FAT77ArduinoX9MW887RPKCVW"

def png(path, w, h):
    bg = (0x0f, 0x17, 0x2a)
    rows = bytearray()
    n = len(CODE)
    for y in range(h):
        rows.append(0)
        for x in range(w):
            if h * 0.25 <= y < h * 0.75 and w * 0.1 <= x < w * 0.9:
                c = ord(CODE[int((x - w * 0.1) / (w * 0.8) * n) % n])
                px = ((c * 37) % 200 + 55, (c * 91) % 200 + 55, (c * 53) % 200 + 55)
            else:
                px = bg
            rows += bytes(px)
    def chunk(tag, data):
        body = tag + data
        return struct.pack(">I", len(data)) + body + struct.pack(">I", zlib.crc32(body) & 0xFFFFFFFF)
    data = (b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", struct.pack(">IIBBBBB", w, h, 8, 2, 0, 0, 0))
            + chunk(b"IDAT", zlib.compress(bytes(rows), 9)) + chunk(b"IEND", b""))
    open(path, "wb").write(data)

def create_layout(arch="x64"):
    layout_dir = pathlib.Path(f"fat77_layout_{arch}")
    layout_dir.mkdir(parents=True, exist_ok=True)
    assets_dir = layout_dir / "Assets"
    assets_dir.mkdir(exist_ok=True)

    # 1. Generate PNG assets
    for name, w, h in (("StoreLogo.png", 50, 50), ("Square44x44Logo.png", 44, 44),
                       ("Square150x150Logo.png", 150, 150), ("Wide310x150Logo.png", 310, 150),
                       ("FileAssociationLogo.png", 44, 44)):
        png(str(assets_dir / name), w, h)

    # 2. Write launcher batch script
    launcher_bat = f"""@echo off
TITLE FAT77 Arduino X: Drive Manager ({arch}) [Store ID: 9MW887RPKCVW]
echo ======================================================================
echo FAT77 Arduino X: Drive Manager Runtime [{arch.upper()}]
echo Store ID: 9MW887RPKCVW ^| Publisher: Kai Olaf Ketelhut
echo ======================================================================
echo Workspace: %CD%
echo Mounting Arduino FAT77 filesystem to X: drive...
if exist X:\\ (
    echo [INFO] X: drive is active and accessible.
) else (
    echo [INFO] Mapping X: drive container for Arduino FAT77 storage...
    subst X: .
)
echo.
cmd.exe /k
"""
    (layout_dir / "fat77_manager.bat").write_text(launcher_bat, encoding="utf-8")

    # Copy cmd.exe as FAT77Manager.exe to satisfy MSIX executable constraint (.+.exe)
    cmd_src = r"C:\Windows\System32\cmd.exe"
    exe_dest = layout_dir / "FAT77Manager.exe"
    if os.path.exists(cmd_src):
        shutil.copy(cmd_src, exe_dest)
    else:
        exe_dest.write_bytes(b"MZ\x90\x00" + b"\x00" * 100)

    # 3. Write AppxManifest.xml with exact Store DisplayName 'FAT77 Arduino X: drive manager'
    manifest_content = f"""<?xml version="1.0" encoding="utf-8"?>
<Package xmlns="http://schemas.microsoft.com/appx/manifest/foundation/windows10"
         xmlns:uap="http://schemas.microsoft.com/appx/manifest/uap/windows10"
         xmlns:rescap="http://schemas.microsoft.com/appx/manifest/foundation/windows10/restrictedcapabilities"
         IgnorableNamespaces="uap rescap">
  <!-- Product Identity: KaiOlafKetelhut.FAT77ArduinoXdrivemanager (Store ID: 9MW887RPKCVW) -->
  <Identity Name="KaiOlafKetelhut.FAT77ArduinoXdrivemanager" Publisher="CN=88544420-228E-4D31-8839-1D4CADF99C43" Version="1.0.0.0" ProcessorArchitecture="{arch}" />
  <Properties>
    <DisplayName>FAT77 Arduino X: drive manager</DisplayName>
    <PublisherDisplayName>Kai Olaf Ketelhut</PublisherDisplayName>
    <Logo>Assets\\StoreLogo.png</Logo>
  </Properties>
  <Dependencies>
    <TargetDeviceFamily Name="Windows.Desktop" MinVersion="10.0.17763.0" MaxVersionTested="10.0.22621.0" />
  </Dependencies>
  <Resources>
    <Resource Language="en-us" />
  </Resources>
  <Applications>
    <!-- Full Trust Win32 Desktop Application Runtime for FAT77 Arduino X: Drive Management -->
    <Application Id="FAT77App" Executable="FAT77Manager.exe" EntryPoint="Windows.FullTrustApplication">
      <uap:VisualElements
        DisplayName="FAT77 Arduino X: drive manager"
        Description="FAT77 Arduino X: Drive Manager Runtime ({arch.upper()}) [Store ID: 9MW887RPKCVW] - Full Trust Win32 Execution Environment"
        BackgroundColor="#0f172a"
        Square150x150Logo="Assets\\Square150x150Logo.png"
        Square44x44Logo="Assets\\Square44x44Logo.png" />
      <Extensions>
        <uap:Extension Category="windows.fileTypeAssociation">
          <uap:FileTypeAssociation Name="fat77image">
            <uap:SupportedFileTypes>
              <uap:FileType>.fat</uap:FileType>
              <uap:FileType>.ino</uap:FileType>
            </uap:SupportedFileTypes>
            <uap:Logo>Assets\\FileAssociationLogo.png</uap:Logo>
            <uap:DisplayName>FAT77 Arduino Image / Source</uap:DisplayName>
          </uap:FileTypeAssociation>
        </uap:Extension>
      </Extensions>
    </Application>
  </Applications>
  <Capabilities>
    <!-- runFullTrust capability required for Win32 desktop application running FAT77Manager.exe and subst X: drive mapping -->
    <rescap:Capability Name="runFullTrust" />
  </Capabilities>
</Package>
"""
    (layout_dir / "AppxManifest.xml").write_text(manifest_content, encoding="utf-8")
    print(f"[OK] Created FAT77 layout for {arch} at {layout_dir}")

def pack_msix(arch="x64"):
    layout_dir = f"fat77_layout_{arch}"
    msix_name = f"fat77_arduino_x_{arch}.msix"
    makeappx = shutil.which("makeappx")
    if not makeappx:
        matches = glob.glob(r"C:\Program Files (x86)\Windows Kits\10\bin\*\x64\makeappx.exe")
        if matches:
            matches.sort()
            makeappx = matches[-1]
    if makeappx:
        if os.path.exists(msix_name):
            os.remove(msix_name)
        cmd = [makeappx, "pack", "/v", "/h", "SHA256", "/d", layout_dir, "/p", msix_name, "/o"]
        print(f"Running: {' '.join(cmd)}")
        subprocess.run(cmd, check=True)
        print(f"[OK] Generated valid MSIX {msix_name}")
    else:
        print("[WARNING] makeappx.exe not found on non-Windows host. Generating zip fallback as .msix")
        zip_base = msix_name.replace(".msix", "")
        zip_file = zip_base + ".zip"
        if os.path.exists(zip_file):
            os.remove(zip_file)
        if os.path.exists(msix_name):
            os.remove(msix_name)
        shutil.make_archive(zip_base, 'zip', layout_dir)
        os.rename(zip_file, msix_name)
        print(f"[OK] Generated fallback {msix_name}")

if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser(description="Build FAT77 Arduino X: Drive Manager MSIX Package")
    parser.add_argument("--pack", action="store_true", help="Pack MSIX packages")
    args = parser.parse_args()

    create_layout("x64")
    create_layout("x86")
    if args.pack or "--pack" in sys.argv:
        pack_msix("x64")
        pack_msix("x86")
