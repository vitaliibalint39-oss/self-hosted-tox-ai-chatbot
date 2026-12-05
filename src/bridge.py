# SPDX-License-Identifier: GPL-3.0-only
import ctypes as C
from pathlib import Path
lib = C.CDLL("libtoxcore.so.2")
def bind(name, result, *args):
    fn = getattr(lib, name)
    fn.restype = result
    fn.argtypes = args
    return fn
P = C.c_void_p
E = C.POINTER(C.c_int)
B = C.POINTER(C.c_uint8)
S = C.c_size_t
options_new = bind("tox_options_new", P, E)
options_free = bind("tox_options_free", None, P)
savedata_type = bind("tox_options_set_savedata_type", None, P, C.c_int)
savedata_data = bind("tox_options_set_savedata_data", None, P, B, S)
tox_new = bind("tox_new", P, P, E)
tox_kill = bind("tox_kill", None, P)
get_address = bind("tox_self_get_address", None, P, B)
set_name = bind("tox_self_set_name", C.c_bool, P, B, S, E)
set_status = bind("tox_self_set_status_message", C.c_bool, P, B, S, E)
def buffer(data):
    return (C.c_uint8 * len(data)).from_buffer_copy(data)
def load_profile():
    data = Path("/data/bot.tox").read_bytes()
    raw = buffer(data)
    error = C.c_int()
    opts = options_new(C.byref(error))
    if not opts or error.value:
        raise RuntimeError("Cannot create Tox options")
    try:
        savedata_type(opts, 1)
        savedata_data(opts, raw, len(data))
        tox = tox_new(opts, C.byref(error))
    finally:
        options_free(opts)
    if not tox or error.value:
        if tox:
            tox_kill(tox)
        raise RuntimeError(f"Tox load error: {error.value}")
    return tox
