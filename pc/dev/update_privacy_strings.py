# -*- coding: utf-8 -*-
import re

ZH = r'E:\D2D\app\src\main\res\values\strings.xml'
EN = r'E:\D2D\app\src\main\res\values-en\strings.xml'

zh_file = open(ZH, encoding='utf-8').read()
en_file = open(EN, encoding='utf-8').read()

zh_old_add = '6. 安全提示：'
zh_new = ('6. 公网 IPv6 检测：「本机IP / 网络助手」页的检测按钮会访问 api6.ipify.org / v6.ident.me 查询你的公网 IPv6，'
          '请求只含查询所需常规信息，不含设备标识或其他数据，结果只显示在本机、不上传。IP 页只列当前活动网络的地址。\\n'
          '7. 安全提示：')
assert zh_old_add in zh_file
zh_file = zh_file.replace(zh_old_add, zh_new, 1)
zh_file = zh_file.replace('7. 开源说明：', '8. 开源说明：', 1)

en_old_add = '6. Security note:'
en_new = ('6. Public IPv6 detection: the detect button on the IP / Network helper page contacts api6.ipify.org / v6.ident.me '
          'to look up your public IPv6. The request contains only regular network information, no device identifiers or other data; '
          'the result is shown only on this device and is not uploaded. The IP page lists only the currently active network.\\n'
          '7. Security note:')
assert en_old_add in en_file
en_file = en_file.replace(en_old_add, en_new, 1)
en_file = en_file.replace('7. Open source:', '8. Open source:', 1)

open(ZH, 'w', encoding='utf-8', newline='').write(zh_file)
open(EN, 'w', encoding='utf-8', newline='').write(en_file)
print('ok')
