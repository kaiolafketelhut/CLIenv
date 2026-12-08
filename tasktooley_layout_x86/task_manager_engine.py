#!/usr/bin/env python3
"""Task Tooley Task Manager Engine with Autoexec"""
import os
import sys
import pathlib
import subprocess

def run_autoexec():
    print("==========================================================")
    print(" Task Tooley - Task Manager & Autoexec Runtime")
    print(" Store ID: 9MX15H6V2NLH | Publisher: Kai Olaf Ketelhut")
    print("==========================================================")
    autoexec_path = pathlib.Path("autoexec.bat")
    if autoexec_path.exists():
        print("[AUTOEXEC] Executing autoexec.bat tasks...")
        subprocess.run(["cmd.exe", "/c", str(autoexec_path)], shell=False)
    else:
        print("[AUTOEXEC] No autoexec.bat found. Initializing active task monitoring.")

if __name__ == "__main__":
    run_autoexec()
