# D2D Privacy Policy

Last updated: 2026-12-18

D2D is a free device remote-control tool with no activation. This policy explains how D2D handles your information.

## 1. No personal data collection

- D2D has no account system, no activation check and no ads.
- The app contains no analytics or tracking SDK.
- D2D has no server and does not upload any information to the developer or any third party.

## 2. Data stored locally only

The following data is kept only in the app private directory on your device and is deleted when the app is uninstalled:

- Device list (name, address, ports, connection options)
- App settings (language, keys, UI options)
- ADB key pair (used to connect devices over ADB)

## 3. Direct device-to-device connection

- Screen mirroring, control and file transfer happen only between the two devices you connect.
- Data does not pass through any relay server (D2D has no server).
- The controlled device stores a temporary server jar under `/data/local/tmp`, started over ADB to capture the screen and inject control events.

## 4. Clipboard and audio

- When "Listen clipboard" is enabled, clipboard content is synced only between connected devices; it is never stored or uploaded.
- When "Audio" is enabled, sound from the controlled device is streamed to the controller in real time; it is never stored or uploaded.

## 5. Permissions

| Permission | Purpose |
|---|---|
| Network / Wi-Fi state | Connect devices |
| Overlay | Show the floating remote-control window |
| USB | Wired connection and USB device launch |
| Audio (controlled side, when enabled) | Capture sound and stream it to the controller |

## 6. Security note

Wireless ADB and direct connections are **not encrypted** by default. Use them only on trusted local networks. For connections over the public internet, use an encrypted tunnel such as VPN or Tailscale, and do not expose ADB ports directly to the internet.

## 7. Open source and third party

- D2D is modified from [Easycontrol](https://github.com/mingzhixian/Easycontrol) (GPL-3.0) and is released under **GPL-3.0**, retaining the original author's copyright notices (see `LICENSE`, `NOTICE-D2D.md`).
- The server implementation references [scrcpy](https://github.com/Genymobile/scrcpy).
- Any change to this policy will be published together with the source code.

## 8. Contact

Open-source repository: https://github.com/benkeshengkk/D2D (file issues there).
