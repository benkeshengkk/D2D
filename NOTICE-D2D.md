# D2D（易控架构版）

本目录是 D2D 的重写版本：从「MediaProjection + 无障碍 + JPEG over TCP」改为「ADB + scrcpy 式 H.264 流」架构。

## 来源与许可

- 基于 **Easycontrol（易控）** 源码改造：https://github.com/mingzhixian/Easycontrol
  - 原作者：mingzhixian，许可证 **GPL-3.0**（见 `LICENSE`）
  - 本目录的修改同样以 GPL-3.0 发布
- 修改内容（相对上游）：
  - 完全移除激活/捐赠功能与界面（删除 `ActiveActivity`、`ActiveHelper`、激活布局和文案；`MainActivity`/`UsbActivity`/`Setting` 不再检查激活），所有设备免费使用
  - 去掉不存在的 `:cloud` 子模块
  - 本地构建配置（SDK 路径、Gradle 镜像）
  - 应用名改为 D2D，applicationId/namespace 改为 `com.d2d.app`，app 模块 Java 包名同步迁移为 `com.d2d.app.*`（server 模块仍在 `top.saymzx.easycontrol.server`，仅作内部 jar）
  - 界面去易控化：替换主页文案、关于页与隐私政策为 D2D 自己的内容（应用内弹窗 + 仓库内 `PRIVACY.md`/`PRIVACY_EN.md`），移除指向原项目 Gitee 的链接与捐赠/激活提示
  - 开源仓库地址：https://github.com/benkeshengkk/D2D
  - 推送文件的目标目录由 `/sdcard/Download/Easycontrol/` 改为 `/sdcard/Download/D2D/`
  - 新增电脑端工具 `pc/D2D-PC.pyw`（scrcpy 自动控屏 + 文件导出/发送）与 `README.md`
  - 后续 D2D 化改造记在 `README.md`

## 旧版

旧的 D2D（MediaProjection + 无障碍 JPEG 版本）留在 `E:\D2D-old`，没有删除。
