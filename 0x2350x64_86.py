#!/usr/bin/env python3
"""
0x2350x64_86.py - A program to put or find data/patterns with local storage and memory indexing.
Copyright © Kai Olaf Ketelhut & Gemini AI Assistant
Store ID: 9NWVXLGV8DVC
Publisher: Kai Olaf Ketelhut (CN=88544420-228E-4D31-8839-1D4CADF99C43)
PFN: KaiOlafKetelhut.0x2350x6486_qj63ffjeq4c9p
"""

import argparse
import json
import os
import sys
import pathlib

DB_FILE = "0x2350x64_86_store.json"
COPYRIGHT_NOTICE = "© Kai Olaf Ketelhut & Gemini AI Assistant"

def load_db():
    if os.path.exists(DB_FILE):
        try:
            return json.loads(pathlib.Path(DB_FILE).read_text(encoding="utf-8"))
        except Exception:
            return {}
    return {}

def save_db(db):
    pathlib.Path(DB_FILE).write_text(json.dumps(db, indent=2), encoding="utf-8")

def cmd_put(args):
    db = load_db()
    db[args.key] = {
        "value": args.value,
        "author": COPYRIGHT_NOTICE,
        "timestamp": os.path.getmtime(DB_FILE) if os.path.exists(DB_FILE) else 0
    }
    save_db(db)
    print(f"[SUCCESS] Stored key '{args.key}' -> '{args.value}' ({COPYRIGHT_NOTICE})")

def cmd_find(args):
    db = load_db()
    query = args.query.lower()
    results = {k: v for k, v in db.items() if query in k.lower() or query in str(v.get("value", "")).lower()}
    
    print(f"=== 0x2350x64_86 Search Results for '{args.query}' ({COPYRIGHT_NOTICE}) ===")
    if not results:
        print("No matching entries found.")
    else:
        for k, v in results.items():
            print(f"  Key: {k} | Value: {v['value']} | Author: {v['author']}")

def cmd_list(args):
    db = load_db()
    print(f"=== 0x2350x64_86 Stored Entries ({COPYRIGHT_NOTICE}) ===")
    if not db:
        print("Database is empty.")
    for k, v in db.items():
        print(f"  {k} : {v['value']}")

def main():
    parser = argparse.ArgumentParser(description=f"0x2350x64_86 - Put or Find Data Utility ({COPYRIGHT_NOTICE})")
    subparsers = parser.add_subparsers(dest="command", required=True)

    # put command
    p_put = subparsers.add_parser("put", help="Store a key-value entry")
    p_put.add_argument("key", help="Key name")
    p_put.add_argument("value", help="Value to store")
    p_put.set_defaults(func=cmd_put)

    # find command
    p_find = subparsers.add_parser("find", help="Find entries matching query")
    p_find.add_argument("query", help="Search query")
    p_find.set_defaults(func=cmd_find)

    # list command
    p_list = subparsers.add_parser("list", help="List all stored entries")
    p_list.set_defaults(func=cmd_list)

    args = parser.parse_args()
    args.func(args)

if __name__ == "__main__":
    main()
