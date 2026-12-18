# -*- coding: utf-8 -*-
import re

for f in [r'E:\D2D\app\src\main\res\values\strings.xml', r'E:\D2D\app\src\main\res\values-en\strings.xml']:
    t = open(f, encoding='utf-8').read()
    for key in ('app_name', 'app_name_simple', 'app_name_dev'):
        t = re.sub(r'(<string name="%s">)[^<]*(</string>)' % key, r'\1D2D\2', t)
    open(f, 'w', encoding='utf-8', newline='').write(t)
    print(f, re.findall(r'<string name="app_name[^>]*>[^<]*</string>', t))
