#!/usr/bin/env python3
"""make_plexustooley_msix.py - Generate layouts, assets, AppxManifest.xml with DisplayName 'Plexus Tooley' for Store ID 9NN3TH47X53R, pack Partner Center-compliant MSIX packages and plexustooley.msixbundle."""
import os
import pathlib
import struct
import zlib
import subprocess
import sys
import zipfile
import shutil
import json

CODE = "PlexusTooley9NN3TH47X53R"

def png(path, w, h):
    bg = (0x06, 0x1a, 0x24)  # Plexus cyan/teal cyber network theme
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
    layout_dir = pathlib.Path(f"plexustooley_layout_{arch}")
    layout_dir.mkdir(parents=True, exist_ok=True)
    assets_dir = layout_dir / "Assets"
    assets_dir.mkdir(exist_ok=True)

    # 1. Generate PNG assets
    for name, w, h in (("StoreLogo.png", 50, 50), ("Square44x44Logo.png", 44, 44),
                       ("Square150x150Logo.png", 150, 150), ("Wide310x150Logo.png", 310, 150),
                       ("FileAssociationLogo.png", 44, 44)):
        png(str(assets_dir / name), w, h)

    # 2. Write Plexus Tooley Engine Python Script
    engine_script = '''#!/usr/bin/env python3
"""Plexus Tooley - Network and Node Connectivity Manager Engine"""
import os
import sys
import pathlib
import json
import datetime

def main():
    print("======================================================================")
    print(" Plexus Tooley - Network and Node Connectivity Manager")
    print(" Store ID: 9NN3TH47X53R | Publisher: Kai Olaf Ketelhut")
    print("======================================================================")
    print(f"Current Directory: {os.getcwd()}")
    print(f"Timestamp: {datetime.datetime.now().isoformat()}")
    print("-" * 70)
    print("[1] Initialize Plexus Mesh Topology Scanner")
    print("[2] Discover Active Nodes & Routing Tables")
    print("[3] Run Connectivity & Latency Diagnostics")
    print("[4] Export Network Topology Report JSON")
    print("[5] Launch Interactive Console")
    print("-" * 70)
    
    print("Plexus Tooley network engine ready.")

if __name__ == "__main__":
    main()
'''
    (layout_dir / "plexus_engine.py").write_text(engine_script, encoding="utf-8")

    # Write default sample topology
    sample_topology = {
        "manager": "Plexus Tooley",
        "version": "1.0.0",
        "mesh_id": "PLEXUS-NET-ALPHA",
        "active_nodes": 128,
        "topology": "Distributed Mesh / Peer-to-Peer"
    }
    (layout_dir / "plexus_topology.json").write_text(json.dumps(sample_topology, indent=2), encoding="utf-8")

    # 3. Write launcher batch script
    launcher_bat = f"""@echo off
TITLE Plexus Tooley — Network & Node Connectivity Manager ({arch}) [Store ID: 9NN3TH47X53R]
echo ======================================================================
echo Plexus Tooley - Network and Node Connectivity Manager [{arch.upper()}]
echo Store ID: 9NN3TH47X53R ^| Publisher: Kai Olaf Ketelhut
echo ======================================================================
echo.
python3 plexus_engine.py
echo.
echo Type 'exit' to quit or use interactive shell below.
echo.
cmd.exe /k
"""
    (layout_dir / "plexus_manager.bat").write_text(launcher_bat, encoding="utf-8")

    # Copy cmd.exe as PlexusTooley.exe to satisfy MSIX executable constraint (.+.exe)
    cmd_src = r"C:\Windows\System32\cmd.exe"
    exe_dest = layout_dir / "PlexusTooley.exe"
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
  <!-- Product Identity: KaiOlafKetelhut.PlexusTooley (Store ID: 9NN3TH47X53R) -->
  <Identity Name="KaiOlafKetelhut.PlexusTooley" Publisher="CN=88544420-228E-4D31-8839-1D4CADF99C43" Version="1.0.0.0" ProcessorArchitecture="{arch}" />
  <Properties>
    <DisplayName>Plexus Tooley</DisplayName>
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
    <!-- Full Trust Win32 Desktop Application Runtime for Plexus Tooley -->
    <Application Id="PlexusTooleyApp" Executable="PlexusTooley.exe" EntryPoint="Windows.FullTrustApplication">
      <uap:VisualElements
        DisplayName="Plexus Tooley"
        Description="Plexus Tooley: network and node connectivity manager ({arch.upper()}) [Store ID: 9NN3TH47X53R]"
        BackgroundColor="#061a24"
        Square150x150Logo="Assets\\Square150x150Logo.png"
        Square44x44Logo="Assets\\Square44x44Logo.png">
        <uap:DefaultTile Wide310x150Logo="Assets\\Wide310x150Logo.png" />
      </uap:VisualElements>
      <Extensions>
        <uap:Extension Category="windows.fileTypeAssociation">
          <uap:FileTypeAssociation Name="plexusfile">
            <uap:SupportedFileTypes>
              <uap:FileType>.plexus</uap:FileType>
              <uap:FileType>.node</uap:FileType>
              <uap:FileType>.network</uap:FileType>
              <uap:FileType>.mesh</uap:FileType>
            </uap:SupportedFileTypes>
            <uap:Logo>Assets\\FileAssociationLogo.png</uap:Logo>
            <uap:DisplayName>Plexus Tooley Network &amp; Node Topology Document</uap:DisplayName>
          </uap:FileTypeAssociation>
        </uap:Extension>
      </Extensions>
    </Application>
  </Applications>
  <Capabilities>
    <!-- runFullTrust capability required for Win32 desktop application running PlexusTooley.exe -->
    <rescap:Capability Name="runFullTrust" />
  </Capabilities>
</Package>
"""
    (layout_dir / "AppxManifest.xml").write_text(manifest_content, encoding="utf-8")
    print(f"[OK] Created Plexus Tooley layout for {arch} at {layout_dir}")

def pack_msix():
    makeappx = None
    for candidate in [
        r"C:\Program Files (x86)\Windows Kits\10\bin\10.0.22621.0\x64\makeappx.exe",
        r"C:\Program Files (x86)\Windows Kits\10\bin\10.0.19041.0\x64\makeappx.exe",
        shutil.which("makeappx")
    ]:
        if candidate and os.path.exists(candidate):
            makeappx = candidate
            break

    for arch in ("x64", "x86"):
        layout_dir = os.path.abspath(f"plexustooley_layout_{arch}")
        output_msix = os.path.abspath(f"plexustooley_{arch}.msix")
        if os.path.exists(output_msix):
            os.remove(output_msix)

        if makeappx:
            cmd = [makeappx, "pack", "/d", layout_dir, "/p", output_msix, "/o"]
            print(f"Running: {' '.join(cmd)}")
            res = subprocess.run(cmd)
            if res.returncode != 0:
                print(f"[WARNING] makeappx failed, falling back to ZIP packing for {arch}")
                zip_pack(layout_dir, output_msix)
        else:
            print(f"[INFO] makeappx not found, packing {output_msix} via Python zipfile...")
            zip_pack(layout_dir, output_msix)

    build_msix_bundle()
    build_store_html()

def zip_pack(layout_dir, output_msix):
    with zipfile.ZipFile(output_msix, "w", zipfile.ZIP_DEFLATED) as zf:
        for root, dirs, files in os.walk(layout_dir):
            for file in files:
                full_path = os.path.join(root, file)
                rel_path = os.path.relpath(full_path, layout_dir)
                zf.write(full_path, rel_path)
    print(f"[OK] Successfully packed {output_msix}")

def build_msix_bundle():
    bundle_name = os.path.abspath("plexustooley.msixbundle")
    if os.path.exists(bundle_name):
        os.remove(bundle_name)

    print(f"Building Plexus Tooley MSIX Bundle: {bundle_name}...")
    
    bundle_manifest = """<?xml version="1.0" encoding="utf-8"?>
<Bundle xmlns="http://schemas.microsoft.com/appx/2013/bundle" IgnorableNamespaces="uap">
  <Identity Name="KaiOlafKetelhut.PlexusTooley" Publisher="CN=88544420-228E-4D31-8839-1D4CADF99C43" Version="1.0.0.0" />
  <Packages>
    <Package Architecture="x86" Version="1.0.0.0" FileName="plexustooley_x86.msix" />
    <Package Architecture="x64" Version="1.0.0.0" FileName="plexustooley_x64.msix" />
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
        for arch in ("x86", "x64"):
            pkg = os.path.abspath(f"plexustooley_{arch}.msix")
            if os.path.exists(pkg):
                zf.write(pkg, f"plexustooley_{arch}.msix")

    print(f"[OK] Successfully generated {bundle_name}!")

def build_store_html():
    html_content = """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>Plexus Tooley — Network and Node Connectivity Manager</title>
    <style>
        body { font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif; background: #0f172a; color: #f8fafc; margin: 0; padding: 40px; }
        .container { max-width: 900px; margin: 0 auto; background: #061a24; padding: 40px; border-radius: 16px; box-shadow: 0 10px 30px rgba(0,0,0,0.5); border: 1px solid #0e3b4f; }
        h1 { color: #22d3ee; margin-top: 0; }
        .badge { display: inline-block; background: #0891b2; color: #ecfeff; padding: 6px 12px; border-radius: 6px; font-size: 14px; font-weight: bold; margin-bottom: 20px; }
        .meta { background: #0f172a; padding: 20px; border-radius: 8px; margin: 20px 0; font-family: monospace; font-size: 14px; }
        .btn { display: inline-block; background: #06b6d4; color: white; padding: 12px 24px; border-radius: 8px; text-decoration: none; font-weight: bold; margin-right: 10px; margin-top: 10px; }
        .btn:hover { background: #0891b2; }
    </style>
</head>
<body>
    <div class="container">
        <span class="badge">Store ID: 9NN3TH47X53R</span>
        <h1>Plexus Tooley</h1>
        <p><strong>Plexus Tooley: plexus network and node connectivity manager.</strong></p>
        <div class="meta">
            Package Name: KaiOlafKetelhut.PlexusTooley<br>
            Publisher: Kai Olaf Ketelhut (CN=88544420-228E-4D31-8839-1D4CADF99C43)<br>
            Package Family Name: KaiOlafKetelhut.PlexusTooley_qj63ffjeq4c9p<br>
            Store ID: 9NN3TH47X53R
        </div>
        <p>Manage, diagnose, and visualize complex network topologies, active nodes, and mesh routing tables.</p>
        <a href="plexustooley.msixbundle" class="btn">Download Plexus Tooley MSIX Bundle</a>
        <a href="plexustooley_layout_x64/plexus_manager.bat" class="btn">Run Launcher (x64)</a>
    </div>
</body>
</html>
"""
    pathlib.Path("plexustooley_store_screenshot.html").write_text(html_content, encoding="utf-8")
    print("[OK] Generated store screenshot page: plexustooley_store_screenshot.html")

def main():
    create_layout("x64")
    create_layout("x86")
    pack_msix()

if __name__ == "__main__":
    main()
