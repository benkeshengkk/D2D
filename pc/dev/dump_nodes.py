# -*- coding: utf-8 -*-
import re
import sys

x = open(sys.argv[1], encoding="utf-8").read()
for m in re.finditer(r"<node[^>]*>", x):
    tag = m.group(0)
    if 'clickable="true"' in tag or 'ImageView' in tag or 'ScrollView' in tag:
        def g(k):
            r = re.search(k + r'="([^"]*)"', tag)
            return r.group(1) if r else ""
        print("%-14s click=%-5s id=%-18s desc=%-12s %s" % (
            g("class").split(".")[-1], g("clickable"), g("resource-id").split("/")[-1], g("content-desc"), g("bounds")))
