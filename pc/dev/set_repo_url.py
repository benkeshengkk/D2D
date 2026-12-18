# -*- coding: utf-8 -*-
import re

REPO = 'https://github.com/benkeshengkk/D2D'
pairs = [
    (r'E:\D2D\app\src\main\res\values\strings.xml', 'D2D 源代码以 GPL-3.0 许可发布，开源仓库地址将在核验完成后公布。', 'D2D 源代码以 GPL-3.0 许可发布，开源仓库：%s' % REPO),
    (r'E:\D2D\app\src\main\res\values-en\strings.xml', 'D2D source code is released under GPL-3.0. The repository address will be published after verification.', 'D2D source code is released under GPL-3.0. Repository: %s' % REPO),
]
for path, old, new in pairs:
    t = open(path, encoding='utf-8').read()
    if old not in t:
        raise SystemExit('not found in ' + path)
    t = t.replace(old, new)
    open(path, 'w', encoding='utf-8', newline='').write(t)

docs = [
    (r'E:\D2D\PRIVACY.md', '开源仓库地址将在核验完成后公布，届时可通过仓库 Issue 联系。', '开源仓库：%s（可通过仓库 Issue 联系）。' % REPO),
    (r'E:\D2D\PRIVACY_EN.md', 'The open-source repository address will be published after verification. Issues can be filed there.', 'Open-source repository: %s (file issues there).' % REPO),
    (r'E:\D2D\README.md', '基于 [Easycontrol](https://github.com/mingzhixian/Easycontrol)（GPL-3.0）修改而来，本仓库同样以 **GPL-3.0** 许可发布。', '开源仓库：%s\n\n基于 [Easycontrol](https://github.com/mingzhixian/Easycontrol)（GPL-3.0）修改而来，本仓库同样以 **GPL-3.0** 许可发布。' % REPO),
    (r'E:\D2D\NOTICE-D2D.md', '- 界面去易控化：替换主页文案、关于页与隐私政策为 D2D 自己的内容（应用内弹窗 + 仓库内 `PRIVACY.md`/`PRIVACY_EN.md`），移除指向原项目 Gitee 的链接与捐赠/激活提示', '- 界面去易控化：替换主页文案、关于页与隐私政策为 D2D 自己的内容（应用内弹窗 + 仓库内 `PRIVACY.md`/`PRIVACY_EN.md`），移除指向原项目 Gitee 的链接与捐赠/激活提示\n  - 开源仓库地址：%s' % REPO),
]
for path, old, new in docs:
    t = open(path, encoding='utf-8').read()
    if old not in t:
        print('WARN not found in', path)
        continue
    t = t.replace(old, new)
    open(path, 'w', encoding='utf-8', newline='').write(t)
print('ok')
