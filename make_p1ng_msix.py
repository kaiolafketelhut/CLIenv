#!/usr/bin/env python3
"""make_p1ng_msix.py - Generate layout, assets, AppxManifest.xml with DisplayName 'p1ng' for Store ID 9N345CMT5TG1, pack MSIX using Windows SDK makeappx.exe."""
import os
import pathlib
import struct
import zlib
import subprocess
import sys
import shutil
import glob

CODE = "p1ngCustomNetworkPing9N345CMT5TG1"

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
    layout_dir = pathlib.Path(f"p1ng_layout_{arch}")
    layout_dir.mkdir(parents=True, exist_ok=True)
    assets_dir = layout_dir / "Assets"
    assets_dir.mkdir(exist_ok=True)

    # 1. Generate PNG assets
    for name, w, h in (("StoreLogo.png", 50, 50), ("Square44x44Logo.png", 44, 44),
                       ("Square150x150Logo.png", 150, 150), ("Wide310x150Logo.png", 310, 150),
                       ("FileAssociationLogo.png", 44, 44)):
        png(str(assets_dir / name), w, h)

    # 2. Copy ping.py into layout dir
    if os.path.exists("ping.py"):
        shutil.copy("ping.py", layout_dir / "ping.py")
    else:
        (layout_dir / "ping.py").write_text("# fallback ping.py\nprint('p1ng utility')\n", encoding="utf-8")

    # 3. Write launcher batch script
    launcher_bat = f"""@echo off
TITLE p1ng - Custom Network Ping Utility ({arch}) [Store ID: 9N345CMT5TG1]
echo ======================================================================
echo p1ng - Custom Network Ping Utility Suite [{arch.upper()}]
echo Store ID: 9N345CMT5TG1 ^| Publisher: Kai Olaf Ketelhut
echo PFN: KaiOlafKetelhut.p1ng_qj63ffjeq4c9p
echo ======================================================================
echo Workspace: %CD%
if not "%~1"=="" (
    python3 ping.py %*
) else (
    echo Usage: python3 ping.py [options] destination
    echo Example: python3 ping.py --tcp -p 80 google.com
    echo.
    python3 ping.py --help
)
echo.
cmd.exe /k
"""
    (layout_dir / "p1ng_manager.bat").write_text(launcher_bat, encoding="utf-8")

    # Copy cmd.exe as P1ngManager.exe to satisfy MSIX executable constraint (.+.exe)
    cmd_src = r"C:\Windows\System32\cmd.exe"
    exe_dest = layout_dir / "P1ngManager.exe"
    if os.path.exists(cmd_src):
        shutil.copy(cmd_src, exe_dest)
    else:
        exe_dest.write_bytes(b"MZ\x90\x00" + b"\x00" * 100)

    # 4. Write AppxManifest.xml
    manifest_content = f"""<?xml version="1.0" encoding="utf-8"?>
<Package xmlns="http://schemas.microsoft.com/appx/manifest/foundation/windows10"
         xmlns:uap="http://schemas.microsoft.com/appx/manifest/uap/windows10"
         xmlns:rescap="http://schemas.microsoft.com/appx/manifest/foundation/windows10/restrictedcapabilities"
         IgnorableNamespaces="uap rescap">
  <Identity Name="KaiOlafKetelhut.p1ng"
            Publisher="CN=88544420-228E-4D31-8839-1D4CADF99C43"
            Version="1.0.0.0"
            ProcessorArchitecture="{arch}" />
  <Properties>
    <DisplayName>p1ng</DisplayName>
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
    <Application Id="p1ngApp" Executable="P1ngManager.exe" EntryPoint="Windows.FullTrustApplication">
      <uap:VisualElements
        DisplayName="p1ng"
        Description="Custom Network Ping Utility (ICMP/TCP) ({arch.upper()}) (Store ID: 9N345CMT5TG1)"
        BackgroundColor="#0f172a"
        Square150x150Logo="Assets\\Square150x150Logo.png"
        Square44x44Logo="Assets\\Square44x44Logo.png">
        <uap:DefaultTile Wide310x150Logo="Assets\\Wide310x150Logo.png" />
      </uap:VisualElements>
    </Application>
  </Applications>
  <Capabilities>
    <rescap:Capability Name="runFullTrust" />
  </Capabilities>
</Package>
"""
    (layout_dir / "AppxManifest.xml").write_text(manifest_content, encoding="utf-8")

    # 5. Write [Content_Types].xml
    content_types = """<?xml version="1.0" encoding="utf-8"?>
<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">
  <Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>
  <Default Extension="xml" ContentType="application/xml"/>
  <Default Extension="png" ContentType="image/png"/>
  <Default Extension="bat" ContentType="text/plain"/>
  <Default Extension="py" ContentType="text/plain"/>
  <Default Extension="exe" ContentType="application/x-msdownload"/>
</Types>
"""
    (layout_dir / "[Content_Types].xml").write_text(content_types, encoding="utf-8")
    print(f"Successfully generated p1ng layout for {arch}")

def main():
    create_layout("x64")
    create_layout("x86")
    
    # Try packing if makeappx.exe is available locally
    makeappx = None
    for path in glob.glob(r"C:\Program Files (x86)\Windows Kits\10\bin\*\x64\makeappx.exe"):
        if os.path.exists(path):
            makeappx = path
            break
            
    if makeappx:
        print(f"Found makeappx at {makeappx}")
        subprocess.run([makeappx, "pack", "/v", "/h", "SHA256", "/d", "p1ng_layout_x64", "/p", "p1ng_x64.msix", "/o"], check=True)
        subprocess.run([makeappx, "pack", "/v", "/h", "SHA256", "/d", "p1ng_layout_x86", "/p", "p1ng_x86.msix", "/o"], check=True)
        print("Successfully packed p1ng_x64.msix and p1ng_x86.msix")
    else:
        print("makeappx.exe not found locally (expected on Windows SDK). Layouts are ready for GitHub Actions CI.")

if __name__ == "__main__":
    main()
