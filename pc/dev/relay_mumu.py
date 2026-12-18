# -*- coding: utf-8 -*-
"""MuMu(192.168.137.x) -> 真机(192.168.1.x) 的 TCP 跳板。
监听 192.168.137.1:5555  -> 192.168.1.100:5555   (ADB)
监听 192.168.137.1:25166 -> 192.168.1.100:25166  (易控 server)
"""
import socket
import threading
import sys

TARGET = "192.168.1.100"
MAP = [(5555, 5555), (25166, 25166)]


def pipe(a, b):
    try:
        while True:
            data = a.recv(65536)
            if not data:
                break
            b.sendall(data)
    except Exception:
        pass
    finally:
        for s in (a, b):
            try:
                s.close()
            except Exception:
                pass


def handle(client, local_port, remote_port):
    try:
        remote = socket.create_connection((TARGET, remote_port), timeout=5)
    except Exception as e:
        print("CONNECT FAIL %s:%s %s" % (TARGET, remote_port, e), flush=True)
        client.close()
        return
    print("CONNECT local:%d -> %s:%d from %s" % (local_port, TARGET, remote_port, client.getpeername()), flush=True)
    threading.Thread(target=pipe, args=(client, remote), daemon=True).start()
    threading.Thread(target=pipe, args=(remote, client), daemon=True).start()


def serve(local_port, remote_port):
    srv = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    srv.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    srv.bind(("0.0.0.0", local_port))
    srv.listen(16)
    print("LISTEN :%d -> %s:%d" % (local_port, TARGET, remote_port), flush=True)
    while True:
        client, _ = srv.accept()
        threading.Thread(target=handle, args=(client, local_port, remote_port), daemon=True).start()


if __name__ == "__main__":
    if len(sys.argv) > 1:
        TARGET = sys.argv[1]
    for lp, rp in MAP:
        threading.Thread(target=serve, args=(lp, rp), daemon=True).start()
    threading.Event().wait()
