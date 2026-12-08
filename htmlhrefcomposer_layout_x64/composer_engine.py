#!/usr/bin/env python3
"""HTML Href Composer Engine (atzek@mishua)"""
import os
import sys
import pathlib

def compose_href(target_path):
    print("==========================================================")
    print(" HTML Href Composer - Link & Anchor Composition Engine")
    print(" Store ID: 9NWDNXL8SBVG | Author: atzek@mishua")
    print("==========================================================")
    p = pathlib.Path(target_path) if target_path else pathlib.Path(".")
    print(f"[INFO] Composing HTML href payload for: {p.absolute()}")
    if p.exists() and p.is_file():
        content = p.read_text(errors="ignore")
        links = [line for line in content.splitlines() if "http://" in line or "https://" in line or "href=" in line]
        print(f"[COMPOSE] Extracted {len(links)} reference links from {p.name}")
    else:
        print("[COMPOSE] Active workspace link composition initialized.")

if __name__ == "__main__":
    t = sys.argv[1] if len(sys.argv) > 1 else "."
    compose_href(t)
