#!/usr/bin/env python3
"""Markdown tools — TOC generator, stats, heading structure."""
import sys, re
def toc(text):
    headings = re.findall(r"^(#{1,6})\s+(.+)$", text, re.MULTILINE)
    for hashes, title in headings:
        level = len(hashes) - 1; slug = re.sub(r"[^a-z0-9-]", "", title.lower().replace(" ", "-"))
        print(f"{'  '*level}- [{title}](#{slug})")
def stats(text):
    words = len(re.findall(r"\b\w+\b", text)); lines = text.count("\n")+1
    headings = len(re.findall(r"^#+", text, re.MULTILINE))
    links = len(re.findall(r"\[.+?\]\(.+?\)", text))
    code_blocks = len(re.findall(r"```", text)) // 2
    print(f"  Words: {words}  Lines: {lines}  Headings: {headings}  Links: {links}  Code blocks: {code_blocks}")
def cli():
    if len(sys.argv) < 3: print("Usage: markdown_fmt <file> toc|stats|headings"); sys.exit(1)
    with open(sys.argv[1]) as f: text = f.read()
    cmd = sys.argv[2]
    if cmd == "toc": toc(text)
    elif cmd == "stats": stats(text)
    elif cmd == "headings":
        for m in re.finditer(r"^(#{1,6})\s+(.+)$", text, re.MULTILINE):
            print(f"{'  '*(len(m.group(1))-1)}{m.group(2)}")
if __name__ == "__main__": cli()
