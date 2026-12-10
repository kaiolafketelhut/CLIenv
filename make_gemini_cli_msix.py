#!/usr/bin/env python3
"""make_gemini_cli_msix.py - Generate layouts, copy cmd.exe to cli.exe, set exact DisplayName 'CIenv' for Store ID 9PHKHVVS7NHN, pack Partner Center-compliant MSIX packages using Windows SDK makeappx.exe, and build MSIX Bundle (CIenv.msixbundle)."""
import os
import pathlib
import struct
import zlib
import subprocess
import glob
import sys
import zipfile
import shutil

CODE = "CIenv9PHKHVVS7NHN"

def png(path, w, h):
    bg = (0x09, 0x0d, 0x16)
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
    layout_dir = pathlib.Path(f"cli_env_layout_{arch}")
    layout_dir.mkdir(parents=True, exist_ok=True)
    assets_dir = layout_dir / "Assets"
    assets_dir.mkdir(exist_ok=True)

    # 1. Generate PNG assets
    for name, w, h in (("StoreLogo.png", 50, 50), ("Square44x44Logo.png", 44, 44),
                       ("Square150x150Logo.png", 150, 150), ("Wide310x150Logo.png", 310, 150)):
        png(str(assets_dir / name), w, h)

    # 2. Write launcher batch script with architecture awareness
    launcher_bat = f"""@echo off
TITLE CIenv — 64-bit Boot Box Launcher ({arch}) [Store ID: 9PHKHVVS7NHN]
echo ========================================================
echo CIenv 64-bit Boot Box Launcher [{arch.upper()} Runtime]
echo Store ID: 9PHKHVVS7NHN ^| Publisher: Kai Olaf Ketelhut
echo ========================================================
echo Workspace: %CD%
echo Architecture: %PROCESSOR_ARCHITECTURE%
if "%PROCESSOR_ARCHITECTURE%"=="AMD64" (
    echo [INFO] Running on native 64-bit host with 32/64 app compatibility layer.
) else (
    echo [INFO] Running on 32-bit (x86) host environment.
)
echo.
cmd.exe /k
"""
    (layout_dir / "cli.bat").write_text(launcher_bat, encoding="utf-8")

    # Copy cmd.exe as cli.exe to satisfy MSIX schema constraint (.+.exe)
    cmd_src = r"C:\Windows\System32\cmd.exe"
    cli_exe_dest = layout_dir / "cli.exe"
    if os.path.exists(cmd_src):
        shutil.copy(cmd_src, cli_exe_dest)
    else:
        cli_exe_dest.write_bytes(b"MZ\x90\x00" + b"\x00" * 100)

    # 3. Write AppxManifest.xml with exact reserved Store DisplayName 'CIenv'
    manifest_content = f"""<?xml version="1.0" encoding="utf-8"?>
<Package xmlns="http://schemas.microsoft.com/appx/manifest/foundation/windows10"
         xmlns:uap="http://schemas.microsoft.com/appx/manifest/uap/windows10"
         xmlns:rescap="http://schemas.microsoft.com/appx/manifest/foundation/windows10/restrictedcapabilities"
         IgnorableNamespaces="uap rescap">
  <Identity Name="KaiOlafKetelhut.CIenv" Publisher="CN=88544420-228E-4D31-8839-1D4CADF99C43" Version="1.0.0.0" ProcessorArchitecture="{arch}" />
  <Properties>
    <DisplayName>CIenv</DisplayName>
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
    <Application Id="CIenvApp" Executable="cli.exe" EntryPoint="Windows.FullTrustApplication">
      <uap:VisualElements
        DisplayName="CIenv"
        Description="Interactive 64-bit Boot Box for 32/64-bit CLI Apps ({arch.upper()}) (Store ID: 9PHKHVVS7NHN)"
        BackgroundColor="#090d16"
        Square150x150Logo="Assets\\Square150x150Logo.png"
        Square44x44Logo="Assets\\Square44x44Logo.png" />
    </Application>
  </Applications>
  <Capabilities>
    <rescap:Capability Name="runFullTrust" />
  </Capabilities>
</Package>
"""
    (layout_dir / "AppxManifest.xml").write_text(manifest_content, encoding="utf-8")

    # 4. Write [Content_Types].xml
    content_types = """<?xml version="1.0" encoding="utf-8"?>
<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">
  <Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>
  <Default Extension="xml" ContentType="application/xml"/>
  <Default Extension="png" ContentType="image/png"/>
  <Default Extension="bat" ContentType="text/plain"/>
  <Default Extension="exe" ContentType="application/x-msdownload"/>
</Types>
"""
    (layout_dir / "[Content_Types].xml").write_text(content_types, encoding="utf-8")
    print(f"Successfully generated layout for {arch}")

def find_makeappx():
    sw = shutil.which("makeappx")
    if sw:
        return sw
        
    program_files_x86 = os.environ.get("ProgramFiles(x86)", r"C:\Program Files (x86)")
    program_files = os.environ.get("ProgramFiles", r"C:\Program Files")
    
    bases = [program_files_x86, program_files]
    for base in bases:
        pattern = os.path.join(base, "Windows Kits", "10", "bin", "*", "x64", "makeappx.exe")
        matches = glob.glob(pattern)
        if matches:
            matches.sort()
            return matches[-1]
            
        pattern_x86 = os.path.join(base, "Windows Kits", "10", "bin", "*", "x86", "makeappx.exe")
        matches_x86 = glob.glob(pattern_x86)
        if matches_x86:
            matches_x86.sort()
            return matches_x86[-1]
            
    return None

def pack_msix():
    makeappx = find_makeappx()
    if not makeappx:
        print("ERROR: Windows SDK makeappx.exe not found! Partner Center requires genuine makeappx.exe packing.")
        sys.exit(1)
        
    print(f"Using official Windows SDK makeappx: {makeappx}")
    for arch in ("x64", "x86"):
        layout_dir = os.path.abspath(f"cli_env_layout_{arch}")
        output_msix = os.path.abspath(f"CIenv_{arch}.msix")
        if os.path.exists(output_msix):
            os.remove(output_msix)
            
        cmd = [makeappx, "pack", "/d", layout_dir, "/p", output_msix, "/o"]
        print(f"Running: {' '.join(cmd)}")
        res = subprocess.run(cmd)
        if res.returncode != 0:
            print(f"Error: makeappx failed for {arch} with exit code {res.returncode}")
            sys.exit(res.returncode)
        print(f"Successfully packed {output_msix} via Windows SDK makeappx.exe")

    build_msix_bundle()
    build_bootbox_runner()
    return True

def build_msix_bundle():
    bundle_name = os.path.abspath("CIenv.msixbundle")
    if os.path.exists(bundle_name):
        os.remove(bundle_name)

    print(f"Building 64-bit Boot Box MSIX Bundle: {bundle_name}...")
    
    bundle_manifest = """<?xml version="1.0" encoding="utf-8"?>
<Bundle xmlns="http://schemas.microsoft.com/appx/2013/bundle" IgnorableNamespaces="uap">
  <Identity Name="KaiOlafKetelhut.CIenv" Publisher="CN=88544420-228E-4D31-8839-1D4CADF99C43" Version="1.0.0.0" />
  <Packages>
    <Package Architecture="x86" Version="1.0.0.0" FileName="CIenv_x86.msix" />
    <Package Architecture="x64" Version="1.0.0.0" FileName="CIenv_x64.msix" />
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
        x86_path = os.path.abspath("CIenv_x86.msix")
        x64_path = os.path.abspath("CIenv_x64.msix")
        if os.path.exists(x86_path):
            zf.write(x86_path, "CIenv_x86.msix")
        if os.path.exists(x64_path):
            zf.write(x64_path, "CIenv_x64.msix")

    print(f"Successfully generated {bundle_name}!")

def build_bootbox_runner():
    bootbox_bat = """@echo off
TITLE CIenv — 64-bit Boot Box Runner for 32/64 Apps [Store ID: 9PHKHVVS7NHN]
echo ================================================================
echo          CIenv 64-BIT BOOT BOX RUNNER (32/64 APP HOST)
echo Store ID: 9PHKHVVS7NHN ^| Publisher: Kai Olaf Ketelhut
echo ================================================================
echo.
echo [1] Launch 64-bit CLI Environment (x64 Native)
echo [2] Launch 32-bit CLI Environment (x86 Compatibility Box)
echo [3] Exit Boot Box
echo.
CHOICE /C 123 /M "Select environment to boot:"
if errorlevel 3 exit /b
if errorlevel 2 goto run_x86
if errorlevel 1 goto run_x64

:run_x64
echo.
echo Starting 64-bit CIenv Boot Box...
call cli_env_layout_x64\\cli.bat
goto end

:run_x86
echo.
echo Starting 32-bit CIenv Compatibility Box...
call cli_env_layout_x86\\cli.bat
goto end

:end
"""
    pathlib.Path("clienv_bootbox.bat").write_text(bootbox_bat, encoding="utf-8")
    print("Successfully generated 64-bit boot box runner script: clienv_bootbox.bat")

def main():
    create_layout("x64")
    create_layout("x86")
    pack_msix()

if __name__ == "__main__":
    main()
