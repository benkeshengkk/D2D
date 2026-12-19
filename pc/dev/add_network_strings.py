# -*- coding: utf-8 -*-
"""补齐 2026-12-19 三条跨网模式所需的字符串资源。"""
import re

ZH = r'E:\D2D\app\src\main\res\values\strings.xml'
EN = r'E:\D2D\app\src\main\res\values-en\strings.xml'

zh_update = {
    'set_other_ip': '本机IP / 网络助手',
}

en_update = {
    'set_other_ip': 'IP / Network helper',
}

zh_add = '''  <!-- 跨网络连接 -->
  <string name="device_connect_mode">连接方式</string>
  <string name="device_connect_mode_detail">同一局域网用「自动」；跨网络用 IPv6 直连或 Tailscale/ZeroTier。UDP 打洞仍在开发中。</string>
  <string-array name="device_connect_mode_list">
    <item>自动 / 局域网直连</item>
    <item>IPv6 公网直连</item>
    <item>Tailscale / ZeroTier</item>
    <item>UDP 打洞（开发中）</item>
  </string-array>
  <string name="toast_mode_punch_soon">UDP 打洞模式还在开发中，这次没有连接。请先把连接方式改成「IPv6 公网直连」或「Tailscale / ZeroTier」。</string>
  <string name="toast_mode_ipv6_address">IPv6 直连模式需要填对方的 IPv6 地址（形如 [2408:...]），可以在对方手机的「本机IP / 网络助手」页复制。</string>
  <string name="toast_mode_ipv6_fail">IPv6 直连失败：%1$s。请检查：① 地址是对方「本机IP」页里的公网 IPv6；② 对方已开启 ADB 5555 和无线调试；③ 两边运营商/路由器没有封禁入站 IPv6。</string>
  <string name="toast_mode_tailscale_fail">Tailscale/ZeroTier 直连失败：%1$s。请检查：① 两台设备都装了 Tailscale/ZeroTier 并登录同一账号；② 对方在虚拟局域网里在线；③ 地址填的是 100.x 虚拟 IP，且对方已开启 ADB 5555。</string>
  <string name="toast_mode_auto_fail">连接失败：%1$s。请检查地址、ADB 端口和对方是否已开启无线调试；跨网络请改用 IPv6 或 Tailscale 模式。</string>
  <string name="ip_tailscale_none">Tailscale / ZeroTier：未发现 100.x 地址（安装并登录后才会出现）</string>
  <string name="ip_tailscale_found">Tailscale / ZeroTier 地址：%1$s（可在设备页作为普通 IP 使用）</string>
  <string name="ip_detect_public_ipv6">检测本机公网 IPv6</string>
  <string name="ip_public_ipv6_not_detected">尚未检测</string>
  <string name="ip_detecting">正在检测…</string>
  <string name="ip_public_ipv6_result">公网 IPv6：%1$s（点击复制）</string>
  <string name="ip_public_ipv6_fail">没有检测到公网 IPv6：当前网络可能只有 IPv4，或运营商没有分配 IPv6。IPv6 直连需要两台设备都有公网 IPv6。</string>
  <string name="ip_public_ipv6">公网 IPv6</string>
  <string name="ip_public_ipv6_detail">检测会访问 api6.ipify.org / v6.ident.me，只查询你的公网 IP，不发送其他数据。</string>
  <string name="ip_mode_hint">跨网络连接三种方式：\\n1. IPv6 直连：两台设备都有公网 IPv6 时，在设备页选「IPv6 公网直连」，地址填对方的公网 IPv6。\\n2. Tailscale / ZeroTier：两台设备装同一账号，用 100.x 地址当普通局域网 IP 连接，最稳。\\n3. UDP 打洞：还在开发中，暂时不可用。\\n\\n被控端需要开启 ADB 调试（无线调试或 adb tcpip 5555），并允许本机的 ADB 公钥。无线 ADB 默认不加密，公网使用请配合 VPN/Tailscale。</string>
'''

en_add = '''  <!-- Cross-network connection -->
  <string name="device_connect_mode">Connection mode</string>
  <string name="device_connect_mode_detail">Use Auto on the same LAN; use IPv6 or Tailscale/ZeroTier across networks. UDP hole punching is still in development.</string>
  <string-array name="device_connect_mode_list">
    <item>Auto / LAN direct</item>
    <item>IPv6 direct</item>
    <item>Tailscale / ZeroTier</item>
    <item>UDP hole punching (in development)</item>
  </string-array>
  <string name="toast_mode_punch_soon">UDP hole punching is still in development, so nothing was connected. Please switch the connection mode to "IPv6 direct" or "Tailscale / ZeroTier".</string>
  <string name="toast_mode_ipv6_address">IPv6 direct mode needs the other device\'s IPv6 address (like [2408:...]). Copy it from the other phone\'s "IP / Network helper" page.</string>
  <string name="toast_mode_ipv6_fail">IPv6 direct connection failed: %1$s. Check: (1) the address is the public IPv6 shown on the other phone; (2) ADB 5555 and wireless debugging are enabled there; (3) neither carrier nor router blocks inbound IPv6.</string>
  <string name="toast_mode_tailscale_fail">Tailscale/ZeroTier connection failed: %1$s. Check: (1) both devices run Tailscale/ZeroTier with the same account; (2) the other device is online in the virtual network; (3) the address is its 100.x IP and ADB 5555 is enabled there.</string>
  <string name="toast_mode_auto_fail">Connection failed: %1$s. Check the address, ADB port and whether wireless debugging is enabled on the other device. Across networks, switch to IPv6 or Tailscale mode.</string>
  <string name="ip_tailscale_none">Tailscale / ZeroTier: no 100.x address found (it appears after installing and signing in)</string>
  <string name="ip_tailscale_found">Tailscale / ZeroTier address: %1$s (usable as a normal IP in device settings)</string>
  <string name="ip_detect_public_ipv6">Detect public IPv6</string>
  <string name="ip_public_ipv6_not_detected">Not detected yet</string>
  <string name="ip_detecting">Detecting…</string>
  <string name="ip_public_ipv6_result">Public IPv6: %1$s (tap to copy)</string>
  <string name="ip_public_ipv6_fail">No public IPv6 detected: this network may only have IPv4, or the carrier did not assign IPv6. IPv6 direct connection requires public IPv6 on both devices.</string>
  <string name="ip_public_ipv6">Public IPv6</string>
  <string name="ip_public_ipv6_detail">Detection contacts api6.ipify.org / v6.ident.me to look up your public IP only; no other data is sent.</string>
  <string name="ip_mode_hint">Three ways to connect across networks:\\n1. IPv6 direct: when both devices have public IPv6, choose "IPv6 direct" in device settings and enter the other device\'s public IPv6.\\n2. Tailscale / ZeroTier: install on both devices with the same account, then use the 100.x address as a normal LAN IP. Most reliable.\\n3. UDP hole punching: still in development.\\n\\nThe controlled device must enable ADB debugging (wireless debugging or adb tcpip 5555) and authorize this device\'s ADB key. Wireless ADB is not encrypted by default; use a VPN/Tailscale over the public internet.</string>
'''


def xml_escape_value(s):
    return s.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')


def apply(path, update, add):
    t = open(path, encoding='utf-8').read()
    for k, v in update.items():
        t, n = re.subn(r'(<string name="%s">).*?(</string>)' % re.escape(k),
                       lambda m, v=v: m.group(1) + v + m.group(2), t, flags=re.S)
        if n != 1:
            raise SystemExit('update %s in %s: %d matches' % (k, path, n))
    # Android 字符串资源里的单引号必须写成 \'
    add = add.replace("'", "\\'")
    t = t.replace('</resources>', add + '</resources>')
    open(path, 'w', encoding='utf-8', newline='').write(t)


apply(ZH, zh_update, zh_add)
apply(EN, en_update, en_add)
print('ok')
