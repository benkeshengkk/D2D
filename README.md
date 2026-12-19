# D2D

D2D 是一个**免费、无激活、无服务器**的设备远程控制工具：手机控手机，电脑通过 USB 控屏并传文件。

开源仓库：https://github.com/benkeshengkk/D2D

电脑端工具独立仓库：https://github.com/benkeshengkk/D2D-PC

基于 [Easycontrol](https://github.com/mingzhixian/Easycontrol)（GPL-3.0）修改而来，本仓库同样以 **GPL-3.0** 许可发布。

## 功能

- **手机控手机**：通过 ADB（无线调试 / 局域网 / 端口映射 / VPN）连接另一台手机，H.264 实时画面、触摸控制、剪贴板同步、音频（Android 12+ 被控端）。
- **电脑控屏 + 传文件**（`pc/` 目录）：
  - 手机用 USB 连上电脑且已授权 USB 调试后，自动弹出 scrcpy 控屏窗口；
  - 一键导出照片（`/sdcard/DCIM`）、截图（`/sdcard/Pictures/Screenshots`）、下载（`/sdcard/Download`）；
  - 发送文件到手机 `Download` 目录；
  - 锁屏自动解锁（可选）：设置纯数字锁屏密码后，手机锁屏变黑时自动输入密码解锁，密码用 Windows DPAPI 加密保存、不存明文；
  - `D2D-PC.bat` 双击启动，可放到「启动」文件夹实现开机常驻。
- **完全免费**：没有激活码、没有付费限制、没有广告、没有统计 SDK；应用内隐私政策与关于页均为 D2D 自己的内容。

## 跨网络连接（三种方式）

设备详情页的「连接方式」可以按设备选择：

1. **自动 / 局域网直连**：同一 Wi-Fi 下直接填对方的局域网 IP。
2. **IPv6 公网直连**（零成本）：两台设备都有公网 IPv6 时，在设备页选「IPv6 公网直连」，地址填对方的公网 IPv6（形如 `[2408:...]`，可在对方「本机IP / 网络助手」页复制）。被控端需开启 ADB 无线调试或端口 5555，且运营商/路由器允许入站 IPv6。
3. **Tailscale / ZeroTier**（最稳）：两台设备安装并登录同一账号，用 `100.x` 虚拟地址当普通 IP 连接。本机IP页会自动识别 `100.64.0.0/10` 地址。
4. **UDP 打洞**：目前仅保留模式入口，仍**在开发中**；选中后会明确提示未实现，不会静默失败。

「本机IP / 网络助手」页只显示当前活动网络（Wi-Fi / 蜂窝 / VPN）的地址；点「检测本机公网 IPv6」会访问 `api6.ipify.org` / `v6.ident.me`（仅查询公网 IP）。

## 使用前提

- 被控端 / 连接端需要开启 **ADB 调试**，并已授权控制端的 ADB 公钥。
- App 首次连接新设备时，需要目标机确认 RSA 授权弹窗。
- 公网直连默认不加密，请使用 VPN / Tailscale 等加密隧道，不要把 ADB 端口直接暴露到公网。

## 目录结构

```
app/            Android App（包名 com.d2d.app，应用名 D2D）
server/         被控端 server（scrcpy 风格，打包进 app 的 res/raw）
pc/             电脑端工具
  D2D-PC.bat    双击启动 D2D 电脑助手
  D2D-PC.pyw    自动控屏 + 导出/发送文件
  scrcpy/       （需自行下载）scrcpy 5.1 win64 解压到这里，见下方「电脑端准备」
  Relay.java    MuMu 等模拟器测试用的 TCP 简单跳板（可选）
PRIVACY.md      中文隐私政策
PRIVACY_EN.md   英文隐私政策
NOTICE-D2D.md   修改说明与来源声明
LICENSE         GPL-3.0
```

## 电脑端准备

从 [scrcpy v5.1 release](https://github.com/Genymobile/scrcpy/releases/tag/v5.1) 下载 `scrcpy-win64-v5.1.zip`，解压后把里面的文件放到 `pc/scrcpy/`（需要其中的 `scrcpy.exe`、`adb.exe` 和 dll）。仓库不收录这些第三方二进制文件。

## 构建

环境：JDK 17、Android SDK（platform 34、build-tools 34.0.0）。

```bash
# 1. 先编被控端 server，会复制到 app/src/main/res/raw/easycontrol_server.jar
./gradlew :server:copyRelease

# 2. 再编 App
./gradlew :app:assembleDebug
```

产物：`app/build/outputs/apk/debug/app-debug.apk`。

## 许可

- GPL-3.0，见 `LICENSE`。
- 修改说明与归属见 `NOTICE-D2D.md`。
- 隐私政策见 `PRIVACY.md` / `PRIVACY_EN.md`。
