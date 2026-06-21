#!/usr/bin/env python3
"""NotePad — Quick note taker. HamdenTwins Digital. MIT."""
import sys, os, argparse
from pathlib import Path
from datetime import datetime
V="1.0.0"
NOTES = Path.home() / ".notepad.txt"
def main():
    p = argparse.ArgumentParser(description=f"NotePad v{V}")
    s = p.add_subparsers(dest="cmd")
    s.add_parser("list")
    a = s.add_parser("add"); a.add_argument("text",nargs="+")
    a = p.parse_args()
    if a.cmd == "list":
        if NOTES.exists(): print(NOTES.read_text())
        else: print("No notes yet")
    elif a.cmd == "add":
        note = f"[{datetime.now().strftime('%Y-%m-%d %H:%M')}] {' '.join(a.text)}"
        with open(NOTES,"a") as f: f.write(note+"\n")
        print(f"  Saved: {note}")
    else: p.print_help()
if __name__=="__main__": main()
