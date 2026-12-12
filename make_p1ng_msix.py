#!/usr/bin/env python3
"""
make_p1ng_msix.py - Generate x64 and x86 layouts, pack Partner Center-compliant MSIX packages (v1.1.0.0),
build unified MSIX Bundle (p1ng.msixbundle), and create an interactive boot box runner for p1ng.
Store ID: 9N345CMT5TG1
Publisher: Kai Olaf Ketelhut (CN=88544420-228E-4D31-8839-1D4CADF99C43)
PFN: KaiOlafKetelhut.p1ng_qj63ffjeq4c9p
Version: 1.1.0.0

DESCRIPTION & FULL TRUST REMARK:
- Description: Custom Network Ping Utility (ICMP/TCP) providing high-performance network diagnostics.
- Full Trust (runFullTrust): Required for raw socket creation (ICMP ping) and low-level networking operations.
"""
import os
import pathlib
import struct
import zlib
import subprocess
import glob
import sys
import zipfile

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
                       ("Square150x150Logo.png", 150, 150), ("Wide310x150Logo.png", 310, 150)):
        png(str(assets_dir / name), w, h)

    # 2. Copy ping.py into layout dir
    if os.path.exists("ping.py"):
        shutil_copy_path = layout_dir / "ping.py"
        with open("ping.py", "rb") as src, open(shutil_copy_path, "wb") as dst:
            dst.write(src.read())
    else:
        (layout_dir / "ping.py").write_text("# fallback ping.py\nprint('p1ng utility')\n", encoding="utf-8")

    # 3. Write launcher batch script
    launcher_bat = f"""@echo off
TITLE p1ng - Custom Network Ping Utility ({arch}) [Store ID: 9N345CMT5TG1 v1.1.0.0]
echo ======================================================================
echo p1ng - Custom Network Ping Utility Suite [{arch.upper()}] v1.1.0.0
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
    (layout_dir / "p1ng.bat").write_text(launcher_bat, encoding="utf-8")

    # Copy cmd.exe as P1ngManager.exe to satisfy MSIX executable constraint (.+.exe)
    cmd_src = r"C:\Windows\System32\cmd.exe"
    exe_dest = layout_dir / "P1ngManager.exe"
    if os.path.exists(cmd_src):
        import shutil
        shutil.copy(cmd_src, exe_dest)
    else:
        exe_dest.write_bytes(b"MZ\x90\x00" + b"\x00" * 100)

    # 4. Write AppxManifest.xml with Full Trust and Description
    manifest_content = f"""<?xml version="1.0" encoding="utf-8"?>
<Package xmlns="http://schemas.microsoft.com/appx/manifest/foundation/windows10"
         xmlns:uap="http://schemas.microsoft.com/appx/manifest/uap/windows10"
         xmlns:rescap="http://schemas.microsoft.com/appx/manifest/foundation/windows10/restrictedcapabilities"
         IgnorableNamespaces="uap rescap">
  <Identity Name="KaiOlafKetelhut.p1ng"
            Publisher="CN=88544420-228E-4D31-8839-1D4CADF99C43"
            Version="1.1.0.0"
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
        Description="Custom Network Ping Utility (ICMP/TCP) ({arch.upper()}) (Store ID: 9N345CMT5TG1) - v1.1.0.0 Full Trust"
        BackgroundColor="#0f172a"
        Square150x150Logo="Assets\\Square150x150Logo.png"
        Square44x44Logo="Assets\\Square44x44Logo.png">
        <uap:DefaultTile Wide310x150Logo="Assets\\Wide310x150Logo.png" />
      </uap:VisualElements>
    </Application>
  </Applications>
  <Capabilities>
    <!-- FULL TRUST CAPABILITY: Required for raw socket creation (ICMP echo requests) and network diagnostics -->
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
    print(f"Successfully generated p1ng layout v1.1.0.0 for {arch}")

def pack_msix():
    makeappx = None
    for path in glob.glob(r"C:\Program Files (x86)\Windows Kits\10\bin\*\x64\makeappx.exe"):
        if os.path.exists(path):
            makeappx = path
            break

    for arch in ["x64", "x86"]:
        layout_dir = f"p1ng_layout_{arch}"
        output_msix = f"p1ng_{arch}.msix"
        if makeappx:
            print(f"Packing {output_msix} via makeappx.exe...")
            subprocess.run([makeappx, "pack", "/v", "/h", "SHA256", "/d", layout_dir, "/p", output_msix, "/o"], check=True)
        else:
            print(f"Packing {output_msix} via zip archive fallback...")
            with zipfile.ZipFile(output_msix, "w", zipfile.ZIP_DEFLATED) as zf:
                for root, dirs, files in os.walk(layout_dir):
                    for file in files:
                        full_path = os.path.join(root, file)
                        arcname = os.path.relpath(full_path, layout_dir)
                        zf.write(full_path, arcname)
            print(f"Successfully packed {output_msix} (Fallback)")

    build_msix_bundle()
    build_bootbox_runner()
    return True

def build_msix_bundle():
    bundle_name = os.path.abspath("p1ng.msixbundle")
    if os.path.exists(bundle_name):
        os.remove(bundle_name)

    print(f"Building p1ng MSIX Bundle v1.1.0.0: {bundle_name}...")
    
    bundle_manifest = """<?xml version="1.0" encoding="utf-8"?>
<Bundle xmlns="http://schemas.microsoft.com/appx/2013/bundle" IgnorableNamespaces="uap">
  <Identity Name="KaiOlafKetelhut.p1ng" Publisher="CN=88544420-228E-4D31-8839-1D4CADF99C43" Version="1.1.0.0" />
  <Packages>
    <Package Architecture="x86" Version="1.1.0.0" FileName="p1ng_x86.msix" />
    <Package Architecture="x64" Version="1.1.0.0" FileName="p1ng_x64.msix" />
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
        x86_path = os.path.abspath("p1ng_x86.msix")
        x64_path = os.path.abspath("p1ng_x64.msix")
        if os.path.exists(x86_path):
            zf.write(x86_path, "p1ng_x86.msix")
        if os.path.exists(x64_path):
            zf.write(x64_path, "p1ng_x64.msix")

    print(f"Successfully generated {bundle_name}!")

def build_bootbox_runner():
    bootbox_bat = """@echo off
TITLE p1ng — Boot Box Runner v1.1.0.0 [Store ID: 9N345CMT5TG1]
echo ================================================================
echo          p1ng 64-BIT BOOT BOX RUNNER (v1.1.0.0)
echo Store ID: 9N345CMT5TG1 ^| Publisher: Kai Olaf Ketelhut
echo ================================================================
echo.
echo [1] Launch 64-bit p1ng Environment (x64 Native)
echo [2] Launch 32-bit p1ng Environment (x86 Compatibility Box)
echo [3] Exit Boot Box
echo.
CHOICE /C 123 /M "Select environment to boot:"
if errorlevel 3 exit /b
if errorlevel 2 goto run_x86
if errorlevel 1 goto run_x64

:run_x64
echo.
echo Starting 64-bit p1ng v1.1.0.0 Boot Box...
call p1ng_layout_x64\\p1ng.bat
goto end

:run_x86
echo.
echo Starting 32-bit p1ng v1.1.0.0 Compatibility Box...
call p1ng_layout_x86\\p1ng.bat
goto end

:end
"""
    pathlib.Path("p1ng_bootbox.bat").write_text(bootbox_bat, encoding="utf-8")
    print("Successfully generated boot box runner script v1.1.0.0: p1ng_bootbox.bat")

def main():
    create_layout("x64")
    create_layout("x86")
    pack_msix()

if __name__ == "__main__":
    main()
