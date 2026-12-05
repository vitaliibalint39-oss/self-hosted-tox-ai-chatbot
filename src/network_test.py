# SPDX-License-Identifier: GPL-3.0-only
import ctypes as C
from bridge import bind
P = C.c_void_p
E = C.POINTER(C.c_int)
B = C.POINTER(C.c_uint8)
bootstrap = bind("tox_bootstrap", C.c_bool, P, C.c_char_p, C.c_uint16, B, E)
iterate = bind("tox_iterate", None, P, P)
interval = bind("tox_iteration_interval", C.c_uint32, P)
connection = bind("tox_self_get_connection_status", C.c_int, P)
# Native bindings only; standalone live network test omitted.
