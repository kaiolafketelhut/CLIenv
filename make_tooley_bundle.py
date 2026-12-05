#!/usr/bin/env python3
"""make_tooley_bundle.py - Bundle tooley_x64.msix and tooley_x86.msix into tooley.msixbundle for Partner Center."""
import os
import zipfile
import xml.etree.ElementTree as ET

def create_msixbundle():
    bundle_name = "tooley.msixbundle"
    packages = [
        ("tooley_x64.msix", "x64"),
        ("tooley_x86.msix", "x86")
    ]
    
    # Verify packages exist
    for pkg, arch in packages:
        if not os.path.exists(pkg):
            print(f"[ERROR] Package {pkg} not found!")
            return

    # Create bundle XML manifest (AppxBundleManifest.xml)
    manifest_root = ET.Element("Bundle", xmlns="http://schemas.microsoft.com/appx/2013/bundle")
    identity = ET.SubElement(manifest_root, "Identity", Name="KaiOlafKetelhut.Tooley", Publisher="CN=88544420-228E-4D31-8839-1D4CADF99C43", Version="1.0.0.0")
    packages_elem = ET.SubElement(manifest_root, "Packages")

    for pkg, arch in packages:
        ET.SubElement(packages_elem, "Package", Type="application", Version="1.0.0.0", Architecture=arch, FileName=pkg)

    manifest_tree = ET.ElementTree(manifest_root)
    manifest_xml = "AppxBundleManifest.xml"
    manifest_tree.write(manifest_xml, encoding="utf-8", xml_declaration=True)

    # Pack into .msixbundle (ZIP archive)
    if os.path.exists(bundle_name):
        os.remove(bundle_name)

    with zipfile.ZipFile(bundle_name, 'w', zipfile.ZIP_DEFLATED) as bundle_zip:
        bundle_zip.write(manifest_xml, "AppxBundleManifest.xml")
        for pkg, arch in packages:
            bundle_zip.write(pkg, pkg)

    print(f"[OK] Successfully generated {bundle_name} containing x64 and x86 packages.")

if __name__ == "__main__":
    create_msixbundle()
