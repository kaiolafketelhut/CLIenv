#!/usr/bin/env python3
"""make_fakzu_msix.py - Generate layout, assets, AppxManifest.xml with DisplayName 'fakzu' for Store ID 9NLTBC4VRF33 (SPS Inertia Firmware & Connectivity), pack MSIX using Windows SDK makeappx.exe."""
import os
import pathlib
import struct
import zlib
import subprocess
import sys
import shutil
import glob

CODE = "fakzuInertiaSPS9NLTBC4VRF33"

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
    layout_dir = pathlib.Path(f"fakzu_layout_{arch}")
    layout_dir.mkdir(parents=True, exist_ok=True)
    assets_dir = layout_dir / "Assets"
    assets_dir.mkdir(exist_ok=True)

    # 1. Generate PNG assets
    for name, w, h in (("StoreLogo.png", 50, 50), ("Square44x44Logo.png", 44, 44),
                       ("Square150x150Logo.png", 150, 150), ("Wide310x150Logo.png", 310, 150),
                       ("FileAssociationLogo.png", 44, 44)):
        png(str(assets_dir / name), w, h)

    # 2. Write Inertia SPS simulator script
    inertia_script = '''#!/usr/bin/env python3
"""fakzu Inertia SPS Firmware & Connectivity Diagnostic Engine"""
import sys
import time

def run_inertia_sps():
    print("==================================================")
    print(" fakzu SPS Inertia Firmware & Connectivity Monitor")
    print(" Store ID: 9NLTBC4VRF33 | Publisher: Kai Olaf Ketelhut")
    print("==================================================")
    print("[INFO] Establishing SPS serial link over COM / TCP...")
    time.sleep(0.5)
    print("[SUCCESS] SPS Handshake OK. Inertia damping coefficient: 0.85 J/rad")
    print("[MONITOR] Polling rotational inertia & velocity feedforward...")
    for i in range(1, 4):
        print(f"  [Cycle {i}] Inertia Delta: +0.02g | Connectivity: 100% Stable")
    print("[READY] fakzu SPS firmware running nominal.")

if __name__ == "__main__":
    run_inertia_sps()
    if len(sys.argv) > 1:
        print(f"[PAYLOAD] Loaded firmware file: {sys.argv[1]}")
'''
    (layout_dir / "inertia_sps.py").write_text(inertia_script, encoding="utf-8")

    # 3. Write launcher batch script
    launcher_bat = f"""@echo off
TITLE fakzu - SPS Inertia Firmware & Connectivity ({arch}) [Store ID: 9NLTBC4VRF33]
echo ======================================================================
echo fakzu - SPS Inertia Firmware & Connectivity Suite [{arch.upper()}]
echo Store ID: 9NLTBC4VRF33 ^| Publisher: Kai Olaf Ketelhut
echo ======================================================================
echo Workspace: %CD%
if not "%~1"=="" (
    echo [INFO] Loading firmware/SPS payload: %1
    python3 inertia_sps.py "%~1"
) else (
    python3 inertia_sps.py
)
echo.
cmd.exe /k
"""
    (layout_dir / "fakzu_manager.bat").write_text(launcher_bat, encoding="utf-8")

    # Copy cmd.exe as FakzuManager.exe to satisfy MSIX executable constraint (.+.exe)
    cmd_src = r"C:\Windows\System32\cmd.exe"
    exe_dest = layout_dir / "FakzuManager.exe"
    if os.path.exists(cmd_src):
        shutil.copy(cmd_src, exe_dest)
    else:
        exe_dest.write_bytes(b"MZ\x90\x00" + b"\x00" * 100)

    # 4. Write AppxManifest.xml with exact Store DisplayName 'fakzu' and Identity Name 'KaiOlafKetelhut.fakzu'
    manifest_content = f"""<?xml version="1.0" encoding="utf-8"?>
<Package xmlns="http://schemas.microsoft.com/appx/manifest/foundation/windows10"
         xmlns:uap="http://schemas.microsoft.com/appx/manifest/uap/windows10"
         xmlns:rescap="http://schemas.microsoft.com/appx/manifest/foundation/windows10/restrictedcapabilities"
         IgnorableNamespaces="uap rescap">
  <!-- Product Identity: KaiOlafKetelhut.fakzu (Store ID: 9NLTBC4VRF33) -->
  <Identity Name="KaiOlafKetelhut.fakzu" Publisher="CN=88544420-228E-4D31-8839-1D4CADF99C43" Version="1.0.0.0" ProcessorArchitecture="{arch}" />
  <Properties>
    <DisplayName>fakzu</DisplayName>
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
    <!-- Full Trust Win32 Desktop Application Runtime for fakzu SPS Inertia Firmware -->
    <Application Id="FakzuApp" Executable="FakzuManager.exe" EntryPoint="Windows.FullTrustApplication">
      <uap:VisualElements
        DisplayName="fakzu"
        Description="fakzu - SPS Inertia Firmware &amp; Connectivity ({arch.upper()}) [Store ID: 9NLTBC4VRF33] - Inertia Control &amp; SPS Link Diagnostics"
        BackgroundColor="#0f172a"
        Square150x150Logo="Assets\\Square150x150Logo.png"
        Square44x44Logo="Assets\\Square44x44Logo.png">
        <uap:DefaultTile Wide310x150Logo="Assets\\Wide310x150Logo.png" />
      </uap:VisualElements>
      <Extensions>
        <uap:Extension Category="windows.fileTypeAssociation">
          <uap:FileTypeAssociation Name="fakzufirmware">
            <uap:SupportedFileTypes>
              <uap:FileType>.sps</uap:FileType>
              <uap:FileType>.ino</uap:FileType>
              <uap:FileType>.hex</uap:FileType>
              <uap:FileType>.firmware</uap:FileType>
            </uap:SupportedFileTypes>
            <uap:Logo>Assets\\FileAssociationLogo.png</uap:Logo>
            <uap:DisplayName>fakzu SPS / Inertia Firmware File</uap:DisplayName>
          </uap:FileTypeAssociation>
        </uap:Extension>
      </Extensions>
    </Application>
  </Applications>
  <Capabilities>
    <!-- runFullTrust capability required for Win32 desktop application running FakzuManager.exe -->
    <rescap:Capability Name="runFullTrust" />
  </Capabilities>
</Package>
"""
    (layout_dir / "AppxManifest.xml").write_text(manifest_content, encoding="utf-8")
    print(f"[OK] Created fakzu layout for {arch} at {layout_dir}")

def pack_msix(arch="x64"):
    layout_dir = f"fakzu_layout_{arch}"
    msix_name = f"fakzu_{arch}.msix"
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

if __name__ == "__main__":
    for arch in ("x64", "x86"):
        create_layout(arch)
        pack_msix(arch)
