# -*- coding: utf-8 -*-
"""D2D 去易控化：改写界面字符串，移除激活/捐赠文案，加入自己的隐私政策与关于页。"""
import io
import re

ZH = r'E:\D2D\app\src\main\res\values\strings.xml'
EN = r'E:\D2D\app\src\main\res\values-en\strings.xml'

zh_updates = {
    'main_poem': '设备直连，控屏传文件',
    'set_about_website': '关于 D2D',
    'set_about_privacy': '隐私政策',
    'set_about_version': '版本: ',
}

en_updates = {
    'main_poem': 'Direct device control and file transfer',
    'set_about_website': 'About D2D',
    'set_about_privacy': 'Privacy Policy',
    'set_about_version': 'Version: ',
}

zh_remove = ['set_about_active', 'active_url', 'active_key', 'active_button', 'active_hint']
en_remove = ['set_about_active', 'active_url', 'active_key', 'active_button', 'active_hint']

zh_add = {
    'about_text': (
        'D2D 是一个免费、无激活的设备远程控制工具，基于 Easycontrol（GPL-3.0）修改而来。\\n\\n'
        '功能：手机控制另一台手机（需 ADB 调试）；电脑通过 USB 连接手机后自动控屏，并可导出照片、截图、下载目录或发送文件到手机。\\n\\n'
        '本软件完全免费，没有任何付费、会员或激活限制。\\n\\n'
        'D2D 源代码以 GPL-3.0 许可发布，开源仓库地址将在核验完成后公布。'
    ),
    'privacy_policy_text': (
        'D2D 隐私政策\\n\\n'
        '1. 不收集个人数据：D2D 没有账号、没有激活验证、没有广告，也不含统计或分析 SDK，不会把任何信息上传到开发者服务器。\\n'
        '2. 仅保存在本机：设备列表、应用设置和 ADB 密钥对只保存在本机应用私有目录中，卸载应用即删除。\\n'
        '3. 设备直连：投屏、控制和文件传输只在你主动连接的两台设备之间进行，不经过任何中转服务器（D2D 没有服务器）。\\n'
        '4. 剪贴板与音频：开启剪贴板同步时，剪贴板内容只在已连接的设备之间传输；开启音频时，被控端声音只实时传到控制端。两者都不会被保存或上传。\\n'
        '5. 权限用途：网络用于设备间连接；悬浮窗用于显示控制小窗；USB 用于有线连接和被控端启动。\\n'
        '6. 安全提示：无线 ADB 与直连流量默认不加密，请只在可信网络中使用；跨公网连接请配合 VPN、Tailscale 等加密隧道。\\n'
        '7. 开源说明：D2D 基于 Easycontrol（GPL-3.0）修改，源代码以 GPL-3.0 发布，隐私政策如有变化随源码一并公开。'
    ),
}

en_add = {
    'about_text': (
        'D2D is a free device remote-control tool with no activation. It is based on Easycontrol (GPL-3.0).\\n\\n'
        'Features: control another phone from your phone (ADB debugging required); when a phone is connected to a PC via USB, a control window opens automatically, and you can export photos, screenshots and downloads or send files to the phone.\\n\\n'
        'D2D is completely free. There is no payment, subscription or activation limit.\\n\\n'
        'D2D source code is released under GPL-3.0. The repository address will be published after verification.'
    ),
    'privacy_policy_text': (
        'D2D Privacy Policy\\n\\n'
        '1. No personal data collection: D2D has no account, no activation check, no ads and no analytics SDK. It does not upload any information to a developer server.\\n'
        '2. Stored locally only: the device list, app settings and ADB key pair are kept only in the app private directory on this device and are removed when the app is uninstalled.\\n'
        '3. Direct device connection: screen mirroring, control and file transfer happen only between the two devices you connect. No relay server is used (D2D has no server).\\n'
        '4. Clipboard and audio: when clipboard sync is enabled, clipboard content is transferred only between connected devices; when audio is enabled, sound from the controlled device is streamed to the controller in real time. Neither is stored or uploaded.\\n'
        '5. Permissions: network is used to connect devices; overlay permission is used for the floating control window; USB is used for wired connection and starting the controlled side.\\n'
        '6. Security note: wireless ADB and direct connections are not encrypted by default. Use them only on trusted networks, and use an encrypted tunnel such as VPN or Tailscale over the public internet.\\n'
        '7. Open source: D2D is modified from Easycontrol (GPL-3.0) and released under GPL-3.0. Any privacy policy changes will be published with the source code.'
    ),
}


def xml_escape(s):
    return s.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')


def update(path, updates, removes, adds):
    t = open(path, encoding='utf-8').read()
    for k, v in updates.items():
        t, n = re.subn(r'(<string name="%s">).*?(</string>)' % re.escape(k),
                       lambda m, v=v: m.group(1) + v + m.group(2), t, flags=re.S)
        if n != 1:
            raise SystemExit('update %s in %s: %d matches' % (k, path, n))
    for k in removes:
        t, n = re.subn(r'[ \t]*<string name="%s">.*?</string>\r?\n?' % re.escape(k), '', t, flags=re.S)
        if n == 0:
            print('warn: remove %s not found in %s' % (k, path))
    block = '\n'.join('  <string name="%s">%s</string>' % (k, xml_escape(v)) for k, v in adds.items())
    t = t.replace('</resources>', block + '\n</resources>')
    open(path, 'w', encoding='utf-8', newline='').write(t)


update(ZH, zh_updates, zh_remove, zh_add)
update(EN, en_updates, en_remove, en_add)
print('done')
