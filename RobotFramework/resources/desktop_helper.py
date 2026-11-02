"""
ElectreeFi Windows Interactive Desktop Attachment Helper
Ensures that all child processes (Python, Robot Framework, ChromeDriver, Chrome)
are explicitly spawned onto the user's interactive desktop: WinSta0\\Default
instead of an isolated background session/desktop (e.g. exebox-...).
"""

import ctypes
from ctypes import wintypes
import subprocess
import os
import sys

class STARTUPINFOW(ctypes.Structure):
    _fields_ = [
        ('cb', wintypes.DWORD),
        ('lpReserved', wintypes.LPWSTR),
        ('lpDesktop', wintypes.LPWSTR),
        ('lpTitle', wintypes.LPWSTR),
        ('dwX', wintypes.DWORD),
        ('dwY', wintypes.DWORD),
        ('dwXSize', wintypes.DWORD),
        ('dwYSize', wintypes.DWORD),
        ('dwXCountChars', wintypes.DWORD),
        ('dwYCountChars', wintypes.DWORD),
        ('dwFillAttribute', wintypes.DWORD),
        ('dwFlags', wintypes.DWORD),
        ('wShowWindow', wintypes.WORD),
        ('cbReserved2', wintypes.WORD),
        ('lpReserved2', ctypes.c_void_p),
        ('hStdInput', wintypes.HANDLE),
        ('hStdOutput', wintypes.HANDLE),
        ('hStdError', wintypes.HANDLE),
    ]

class PROCESS_INFORMATION(ctypes.Structure):
    _fields_ = [
        ('hProcess', wintypes.HANDLE),
        ('hThread', wintypes.HANDLE),
        ('dwProcessId', wintypes.DWORD),
        ('dwThreadId', wintypes.DWORD),
    ]

def _make_env_block(env_dict):
    if not env_dict:
        return None, 0
    block = "".join(f"{k}={v}\0" for k, v in env_dict.items()) + "\0"
    buf = ctypes.create_unicode_buffer(block, len(block))
    return buf, 0x00000400  # CREATE_UNICODE_ENVIRONMENT

_patched = False

def attach_to_interactive_desktop():
    """Attaches the current calling thread to the user's interactive Default desktop."""
    try:
        user32 = ctypes.windll.user32
        hdesk = user32.OpenDesktopW('Default', 0, False, 0x10000000)
        if hdesk:
            user32.SetThreadDesktop(hdesk)
    except Exception:
        pass

def enable_interactive_process_spawning():
    """Patches subprocess._winapi.CreateProcess to force lpDesktop = WinSta0\\Default."""
    global _patched
    if _patched:
        return
    attach_to_interactive_desktop()

    _winapi = getattr(subprocess, '_winapi', None)
    if not _winapi or not hasattr(_winapi, 'CreateProcess'):
        return

    orig_create_process = _winapi.CreateProcess

    def _desktop_patched_create_process(executable, args, proc_attrs, thread_attrs,
                                       inherit_handles, creationflags, env, cwd, startupinfo):
        si = STARTUPINFOW()
        si.cb = ctypes.sizeof(STARTUPINFOW)
        si.lpDesktop = "WinSta0\\Default"

        if startupinfo is not None:
            si.dwFlags = getattr(startupinfo, 'dwFlags', 0)
            si.wShowWindow = getattr(startupinfo, 'wShowWindow', 0)
            si.hStdInput = getattr(startupinfo, 'hStdInput', None)
            si.hStdOutput = getattr(startupinfo, 'hStdOutput', None)
            si.hStdError = getattr(startupinfo, 'hStdError', None)

        env_buf, extra_flags = _make_env_block(env) if isinstance(env, dict) else (None, 0)
        flags = creationflags | extra_flags

        pi = PROCESS_INFORMATION()
        k32 = ctypes.windll.kernel32
        success = k32.CreateProcessW(
            executable,
            args,
            None,
            None,
            bool(inherit_handles),
            flags,
            ctypes.byref(env_buf) if env_buf else None,
            cwd,
            ctypes.byref(si),
            ctypes.byref(pi)
        )
        if not success:
            err = k32.GetLastError()
            raise ctypes.WinError(err)

        return pi.hProcess, pi.hThread, pi.dwProcessId, pi.dwThreadId

    _winapi.CreateProcess = _desktop_patched_create_process
    _patched = True

# Auto-apply on import
enable_interactive_process_spawning()
