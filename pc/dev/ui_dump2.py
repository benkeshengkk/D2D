# -*- coding: utf-8 -*-
import re
import sys

p = sys.argv[1] if len(sys.argv) > 1 else r"C:\Users\YZJ\AppData\Local\Temp\opencode\d2.xml"
x = open(p, encoding="utf-8").read()
for m in re.finditer(r"<node[^>]*>", x):
    tag = m.group(0)
    t = re.search(r'text="([^"]*)"', tag)
    b = re.search(r'bounds="([^"]*)"', tag)
    c = re.search(r'class="([^"]*)"', tag)
    d = re.search(r'content-desc="([^"]*)"', tag)
    label = (t.group(1) if t else "").strip() or (d.group(1) if d else "").strip()
    if label:
        print("%-34s | %-12s | %s" % (label[:34], (c.group(1).split(".")[-1] if c else ""), b.group(1) if b else ""))
