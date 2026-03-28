#!/usr/bin/env python3
"""Unicode inspector — codepoint info, search by name, categories."""
import sys, unicodedata

def inspect(char):
    cp = ord(char)
    try: name = unicodedata.name(char)
    except ValueError: name = "<unnamed>"
    cat = unicodedata.category(char)
    return {"char": char, "codepoint": f"U+{cp:04X}", "decimal": cp,
            "name": name, "category": cat, "utf8": char.encode("utf-8").hex(" ")}

def search(query, limit=20):
    query = query.upper(); results = []
    for cp in range(0x110000):
        try:
            c = chr(cp); name = unicodedata.name(c)
            if query in name: results.append((c, f"U+{cp:04X}", name))
            if len(results) >= limit: break
        except (ValueError, OverflowError): continue
    return results

def cli():
    if len(sys.argv) < 2:
        print("Usage: unicode_tool <inspect TEXT | search QUERY>"); sys.exit(1)
    cmd = sys.argv[1]
    if cmd == "inspect":
        text = " ".join(sys.argv[2:])
        for ch in text:
            info = inspect(ch)
            print(f"  {info['char']}  {info['codepoint']}  {info['name']}  [{info['category']}]  {info['utf8']}")
    elif cmd == "search":
        for ch, cp, name in search(" ".join(sys.argv[2:])): print(f"  {ch}  {cp}  {name}")

if __name__ == "__main__": cli()
