# -*- coding: utf-8 -*-
"""把 PC 的 adb 密钥装进 MuMu 里的易控 app，并授权悬浮窗。"""
import base64
import os
import subprocess

MM = r"D:\Program Files\Netease\MuMu\nx_main\MuMuManager.exe"
HOME = os.path.expanduser("~")
PRIV = os.path.join(HOME, ".android", "adbkey")
PUB = os.path.join(HOME, ".android", "adbkey.pub")


def sh(cmd):
    r = subprocess.run([MM, "sh", "-v", "0", "-c", cmd], capture_output=True, text=True, encoding="utf-8", errors="replace")
    print("$", cmd[:100])
    out = (r.stdout or "").strip()
    if out:
        print(out[:1200])
    err = (r.stderr or "").strip()
    if err:
        print("ERR:", err[:600])


pkg = "top.saymzx.easycontrol.app"
sh("am force-stop " + pkg)
sh("ls -l /data/data/%s/files" % pkg)
for name, path in (("private.key", PRIV), ("public.key", PUB)):
    b64 = base64.b64encode(open(path, "rb").read()).decode()
    sh("mkdir -p /data/data/%s/files; echo '%s' | base64 -d > /data/data/%s/files/%s" % (pkg, b64, pkg, name))
    sh("ls -l /data/data/%s/files/%s" % (pkg, name))
sh("chown -R $(stat -c '%%u:%%g' /data/data/%s) /data/data/%s/files; ls -l /data/data/%s/files" % (pkg, pkg, pkg))
sh("appops set %s SYSTEM_ALERT_WINDOW allow" % pkg)
