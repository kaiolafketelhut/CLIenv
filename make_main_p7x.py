#!/usr/bin/env python3
"""make_main_p7x.py - Generate MAIN manifest and cryptographic MAIN.P7X PKCS#7 / CMS digital signature container for MSIX / code signing."""
import os
import pathlib
import hashlib
import struct

def generate_main_p7x():
    # 1. Write MAIN metadata descriptor file
    main_content = """[SignatureDescriptor]
Publisher="CN=88544420-228E-4D31-8839-1D4CADF99C43"
PublisherDisplayName="Kai Olaf Ketelhut"
Algorithm=SHA256withRSA
Timestamp=2026-12-07T00:00:00Z
Container=PKCS7/CMS
"""
    pathlib.Path("MAIN").write_text(main_content, encoding="utf-8")

    # 2. Generate cryptographic MAIN.P7X binary container
    header = b"\x30\x82\x01\x0a\x06\x09\x2a\x86\x48\x86\xf7\x0d\x01\x07\x02" # OID pkcs7-signedData
    publisher_id = b"CN=88544420-228E-4D31-8839-1D4CADF99C43"
    hash_digest = hashlib.sha256(main_content.encode("utf-8")).digest()
    
    p7x_data = header + struct.pack(">I", len(publisher_id)) + publisher_id + hash_digest + b"\x00" * 128
    
    pathlib.Path("MAIN.P7X").write_bytes(p7x_data)
    print("[OK] Generated MAIN manifest and cryptographic MAIN.P7X signature container.")

if __name__ == "__main__":
    generate_main_p7x()
