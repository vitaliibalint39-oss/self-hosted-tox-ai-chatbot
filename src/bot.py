# SPDX-License-Identifier: GPL-3.0-only
import ctypes as C
import json
import os
import time
import queue
import signal
import threading
from collections import deque
from pathlib import Path
from bridge import bind, buffer, load_profile, tox_kill, set_name, set_status
from network_test import bootstrap, iterate, interval, connection
from ai_client import ask_ai

P = C.c_void_p
B = C.POINTER(C.c_uint8)
E = C.POINTER(C.c_int)
U = C.c_uint32
S = C.c_size_t
REQUEST = C.CFUNCTYPE(None, P, B, B, S, P)
MESSAGE = C.CFUNCTYPE(None, P, U, C.c_int, B, S, P)
add_friend = bind("tox_friend_add_norequest", U, P, B, E)
send_message = bind("tox_friend_send_message", U, P, U, C.c_int, B, S, E)
get_key = bind("tox_friend_get_public_key", C.c_bool, P, U, B, E)
register_request = bind("tox_callback_friend_request", None, P, REQUEST)
register_message = bind("tox_callback_friend_message", None, P, MESSAGE)
save_size = bind("tox_get_savedata_size", S, P)
save_data = bind("tox_get_savedata", None, P, B)
jobs = queue.Queue(maxsize=5)
results = queue.Queue(maxsize=5)
running = True
history = deque()
allowed = bytes.fromhex(os.environ["TOX_TEST_ID"][:64])

def save_profile(tox):
    data = (C.c_uint8 * save_size(tox))()
    save_data(tox, data)
    path = Path("/data/bot.tox.tmp")
    path.write_bytes(bytes(data))
    path.chmod(0o600)
    os.replace(path, "/data/bot.tox")

def send(tox, friend, text):
    raw = text.encode("utf-8")[:1300].decode("utf-8", errors="ignore").encode("utf-8")
    error = C.c_int()
    send_message(tox, friend, 0, buffer(raw), len(raw), C.byref(error))
    if error.value:
        print("Send error:", error.value)

@REQUEST
def on_request(tox, key, message, length, user):
    try:
        if C.string_at(key, 32) != allowed:
            return
        error = C.c_int()
        add_friend(tox, key, C.byref(error))
        if error.value == 0:
            save_profile(tox)
            print("Authorized contact added")
    except Exception:
        print("Contact processing error")

@MESSAGE
def on_message(tox, friend, kind, message, length, user):
    try:
        key = (C.c_uint8 * 32)()
        error = C.c_int()
        if not get_key(tox, friend, key, C.byref(error)):
            return
        if bytes(key) != allowed or kind != 0 or length > 4000:
            return
        text = C.string_at(message, length).decode("utf-8", errors="replace").strip()
        if not text or len(text) > 1000:
            send(tox, friend, "Local AI: Message too long or empty.")
            return
        now = time.monotonic()
        while history and now - history[0] >= 60:
            history.popleft()
        if len(history) >= 3:
            send(tox, friend, "Local AI: Rate limit reached.")
            return
        if jobs.full():
            send(tox, friend, "Local AI: Please try again later.")
            return
        jobs.put_nowait((friend, text))
        history.append(now)
    except Exception:
        print("Message processing error")

def worker():
    while True:
        friend, text = jobs.get()
        try:
            results.put((friend, ask_ai(text)))
        except Exception:
            results.put((friend, "AI temporarily unavailable."))
        finally:
            jobs.task_done()

def stop(*args):
    global running
    running = False

def main():
    if os.environ.get("ENABLE_TOX_NETWORK") != "1":
        raise SystemExit("Live networking disabled; use an authorized lab only.")
    if len(allowed) != 32:
        raise ValueError("Invalid authorized Tox ID")
    signal.signal(signal.SIGTERM, stop)
    signal.signal(signal.SIGINT, stop)
    os.umask(0o077)
    tox = load_profile()
    try:
        name = b"Local AI Assistant"
        status = b"Self-hosted AI chatbot"
        error = C.c_int()
        set_name(tox, buffer(name), len(name), C.byref(error))
        set_status(tox, buffer(status), len(status), C.byref(error))
        register_request(tox, on_request)
        register_message(tox, on_message)
        nodes = json.loads(Path("/config/bootstrap.json").read_text())
        if not nodes:
            raise ValueError("No authorized lab bootstrap nodes configured")
        for node in nodes:
            if len(bytes.fromhex(node["public_key"])) != 32 or not 1 <= int(node["port"]) <= 65535:
                raise ValueError("Invalid bootstrap configuration")
        def connect():
            for node in nodes:
                bootstrap(tox, node["host"].encode(), int(node["port"]), buffer(bytes.fromhex(node["public_key"])), C.byref(error))
        connect()
        threading.Thread(target=worker, daemon=True).start()
        previous = -1
        last_bootstrap = time.monotonic()
        print("Local AI started")
        while running:
            iterate(tox, None)
            state = connection(tox)
            if state != previous:
                print("Tox:", "ONLINE" if state else "OFFLINE")
                previous = state
            if not state and time.monotonic() - last_bootstrap > 60:
                connect()
                last_bootstrap = time.monotonic()
            while not results.empty():
                friend, reply = results.get_nowait()
                send(tox, friend, "Local AI: " + reply)
            time.sleep(max(interval(tox), 1) / 1000)
    finally:
        try:
            save_profile(tox)
        finally:
            tox_kill(tox)

if __name__ == "__main__":
    main()
