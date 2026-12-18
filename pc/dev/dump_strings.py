# -*- coding: utf-8 -*-
import re, sys

for p in sys.argv[1:]:
    t = open(p, encoding='utf-8').read()
    print('=====', p)
    for m in re.finditer(r'<string name="([^"]+)">(.*?)</string>', t, re.S):
        v = ' '.join(m.group(2).split())
        print(m.group(1), '=', v[:200])
