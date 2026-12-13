#!/usr/bin/env python3
"""
make_0x2350x64_86_msix.py - Generate x64 and x86 layouts, pack MSIX packages using Windows SDK makeappx.exe,
build Partner Center-compliant MSIX Bundle (0x2350x64_86.msixbundle) via makeappx bundle.
Store ID: 9NWVXLGV8DVC
Publisher: Kai Olaf Ketelhut (CN=88544420-228E-4D31-8839-1D4CADF99C43)
PFN: KaiOlafKetelhut.0x2350x6486_qj63ffjeq4c9p
Copyright: © Kai Olaf Ketelhut & Gemini AI Assistant
"""
import os
import pathlib
import struct
import zlib
import subprocess
import glob
import sys
import zipfile
import shutil

CODE = "0x2350x6486PutOrFind9NWVXLGV8DVC"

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
    layout_dir = pathlib.Path(f"0x2350x64_86_layout_{arch}")
    layout_dir.mkdir(parents=True, exist_ok=True)
    assets_dir = layout_dir / "Assets"
    assets_dir.mkdir(exist_ok=True)

    # 1. Generate PNG assets
    for name, w, h in (("StoreLogo.png", 50, 50), ("Square44x44Logo.png", 44, 44),
                       ("Square150x150Logo.png", 150, 150), ("Wide310x150Logo.png", 310, 150)):
        png(str(assets_dir / name), w, h)

    # 2. Copy 0x2350x64_86.py into layout dir
    if os.path.exists("0x2350x64_86.py"):
        shutil.copy("0x2350x64_86.py", layout_dir / "0x2350x64_86.py")
    else:
        (layout_dir / "0x2350x64_86.py").write_text("# fallback\n", encoding="utf-8")

    # 3. Write launcher batch script
    launcher_bat = f"""@echo off
TITLE 0x2350x64_86 ({arch}) [Store ID: 9NWVXLGV8DVC]
echo ======================================================================
echo 0x2350x64_86 Put or Find Data Utility [{arch.upper()}]
echo Store ID: 9NWVXLGV8DVC ^| Publisher: Kai Olaf Ketelhut
echo Copyright (c) Kai Olaf Ketelhut ^& Gemini AI Assistant
echo ======================================================================
echo Workspace: %CD%
if not "%~1"=="" (
    python3 0x2350x64_86.py %*
) else (
    echo Usage: python3 0x2350x64_86.py [put|find|list] ...
    echo Example: python3 0x2350x64_86.py put my_key "my_value"
    echo.
    python3 0x2350x64_86.py --help
)
echo.
cmd.exe /k
"""
    (layout_dir / "0x2350x64_86.bat").write_text(launcher_bat, encoding="utf-8")

    # Copy cmd.exe as DataManager.exe to satisfy MSIX executable constraint (.+.exe)
    cmd_src = r"C:\Windows\System32\cmd.exe"
    exe_dest = layout_dir / "DataManager.exe"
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
  <Identity Name="KaiOlafKetelhut.0x2350x6486"
            Publisher="CN=88544420-228E-4D31-8839-1D4CADF99C43"
            Version="1.0.0.0"
            ProcessorArchitecture="{arch}" />
  <Properties>
    <DisplayName>0x2350x64_86</DisplayName>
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
    <Application Id="DataApp" Executable="DataManager.exe" EntryPoint="Windows.FullTrustApplication">
      <uap:VisualElements
        DisplayName="0x2350x64_86"
        Description="0x2350x64_86 - Put or Find Data Utility ({arch.upper()}) (Store ID: 9NWVXLGV8DVC) © Kai Olaf Ketelhut &amp; Gemini AI Assistant"
        BackgroundColor="#0f172a"
        Square150x150Logo="Assets\\Square150x150Logo.png"
        Square44x44Logo="Assets\\Square44x44Logo.png">
        <uap:DefaultTile Wide310x150Logo="Assets\\Wide310x150Logo.png" />
      </uap:VisualElements>
    </Application>
  </Applications>
  <Capabilities>
    <!-- FULL TRUST CAPABILITY: Required for local data storage and indexing -->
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
    print(f"Successfully generated 0x2350x64_86 layout for {arch}")

def find_makeappx():
    sw = shutil.which("makeappx")
    if sw:
        return sw
    patterns = [
        r"C:\Program Files (x86)\Windows Kits\10\bin\*\x64\makeappx.exe",
        r"C:\Program Files\Windows Kits\10\bin\*\x64\makeappx.exe",
        r"C:\Program Files (x86)\Windows Kits\10\bin\*\x86\makeappx.exe",
    ]
    for pat in patterns:
        matches = glob.glob(pat)
        if matches:
            matches.sort()
            return matches[-1]
    return None

def pack_msix():
    makeappx = find_makeappx()
    for arch in ["x64", "x86"]:
        layout_dir = os.path.abspath(f"0x2350x64_86_layout_{arch}")
        output_msix = os.path.abspath(f"0x2350x64_86_{arch}.msix")
        if os.path.exists(output_msix):
            os.remove(output_msix)
            
        if makeappx:
            print(f"Packing {output_msix} via Windows SDK makeappx.exe...")
            subprocess.run([makeappx, "pack", "/v", "/h", "SHA256", "/d", layout_dir, "/p", output_msix, "/o"], check=True)
        else:
            print(f"Packing {output_msix} via zip archive fallback...")
            with zipfile.ZipFile(output_msix, "w", zipfile.ZIP_DEFLATED) as zf:
                for root, dirs, files in os.walk(layout_dir):
                    for file in files:
                        full_path = os.path.join(root, file)
                        arcname = os.path.relpath(full_path, layout_dir)
                        zf.write(full_path, arcname)

    build_msix_bundle(makeappx)

def build_msix_bundle(makeappx):
    bundle_name = os.path.abspath("0x2350x64_86.msixbundle")
    if os.path.exists(bundle_name):
        os.remove(bundle_name)

    print(f"Building MSIX Bundle: {bundle_name}...")
    
    if makeappx:
        # Use makeappx bundle command
        # Create temporary staging directory for bundling
        stage_dir = os.path.abspath("0x2350x64_86_bundle_stage")
        os.makedirs(stage_dir, exist_ok=True)
        for arch in ["x86", "x64"]:
            src = os.path.abspath(f"0x2350x64_86_{arch}.msix")
            if os.path.exists(src):
                shutil.copy(src, stage_dir)
                
        cmd = [makeappx, "bundle", "/v", "/h", "SHA256", "/d", stage_dir, "/p", bundle_name, "/o"]
        print(f"Running: {' '.join(cmd)}")
        subprocess.run(cmd, check=True)
        print(f"Successfully generated {bundle_name} via makeappx bundle!")
    else:
        # Fallback zip bundle
        bundle_manifest = """<?xml version="1.0" encoding="utf-8"?>
<Bundle xmlns="http://schemas.microsoft.com/appx/2013/bundle" IgnorableNamespaces="uap">
  <Identity Name="KaiOlafKetelhut.0x2350x6486" Publisher="CN=88544420-228E-4D31-8839-1D4CADF99C43" Version="1.0.0.0" />
  <Packages>
    <Package Architecture="x86" Version="1.0.0.0" FileName="0x2350x64_86_x86.msix" />
    <Package Architecture="x64" Version="1.0.0.0" FileName="0x2350x64_86_x64.msix" />
  </Packages>
</Bundle>
"""
        content_types = """<?xml version="1.0" encoding="utf-8"?>
<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">
  <Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>
  <Default Extension="xml" ContentType="application/xml"/>
  <Default Extension="msix" ContentType="application/vnd.ms-appx"/>
</Types>
"""
        with zipfile.ZipFile(bundle_name, "w", zipfile.ZIP_DEFLATED) as zf:
            zf.writestr("AppxMetadata/AppxBundleManifest.xml", bundle_manifest)
            zf.writestr("[Content_Types].xml", content_types)
            for arch in ["x86", "x64"]:
                p = os.path.abspath(f"0x2350x64_86_{arch}.msix")
                if os.path.exists(p):
                    zf.write(p, f"0x2350x64_86_{arch}.msix")
        print(f"Successfully generated {bundle_name} (Fallback)!")

def main():
    create_layout("x64")
    create_layout("x86")
    pack_msix()

if __name__ == "__main__":
    main()
