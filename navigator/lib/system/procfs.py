"""The few Linux ``/proc`` (and ``/etc``) files Navigator reads, readable on macOS too.

The mount table, memory, processor and uptime facts are read as Linux's text
files and parsed where they are used (``diskinfo``, ``volumes``, ``bookmarks``,
``filefind``, ``trash``, ``listing``, ``memory``, ``sysinfo``), each with its
own fallback when a file is missing.  macOS has no ``/proc``, so rather than a
second code path in each of those, :func:`read_text` gives the same text made
from macOS's own interfaces -- ``getfsstat`` for the mounts, ``sysctl`` and the
Mach VM statistics for memory -- in the format the parsers already read.  A
path that is not one of :data:`SYNTHESIZED`, or any path on Linux, is simply
read: the tests' files stay files.

Everything here is a system call or two that answers at once; a thread still
runs the callers, as the rule says.
"""

from __future__ import annotations

import os
import platform
import sys
import time
from pathlib import Path
from typing import Any

#: Whether the macOS stand-ins are used (a test may set it).
DARWIN = sys.platform == "darwin"

MOUNTS = "/proc/self/mounts"
MEMINFO = "/proc/meminfo"
CPUINFO = "/proc/cpuinfo"
UPTIME = "/proc/uptime"
OS_RELEASE = "/etc/os-release"


def read_text(path: str | os.PathLike[str], **options: str) -> str:
    """*path*'s text, as :meth:`Path.read_text` with *options*; on macOS one of
    :data:`SYNTHESIZED` is made instead.  Raises :class:`OSError` as reading would."""
    name = os.fspath(path)
    if DARWIN and name in SYNTHESIZED:
        try:
            return SYNTHESIZED[name]()
        except (OSError, AttributeError, ValueError) as error:
            raise OSError(f"{name}: {error}") from error
    return Path(name).read_text(**options)


# -- macOS ---------------------------------------------------------------------

def _libc() -> Any:
    # ctypes here, not at the top: only macOS pays for importing it.
    import ctypes.util

    return ctypes.CDLL(ctypes.util.find_library("c") or None, use_errno=True)


def sysctl(name: str, size: int = 8) -> bytes:
    """``sysctlbyname(name)``'s raw value (macOS)."""
    import ctypes

    libc = _libc()
    buffer = ctypes.create_string_buffer(size)
    length = ctypes.c_size_t(size)
    if libc.sysctlbyname(name.encode(), buffer, ctypes.byref(length), None, ctypes.c_size_t(0)) != 0:
        raise OSError(ctypes.get_errno(), f"sysctl {name}")
    return buffer.raw[:length.value]


def sysctl_int(name: str) -> int:
    """An integer ``sysctl`` (any width up to 64 bits)."""
    return int.from_bytes(sysctl(name), sys.byteorder)


def sysctl_text(name: str) -> str:
    """A string ``sysctl``."""
    return sysctl(name, 1024).split(b"\0", 1)[0].decode(errors="replace")


#: The flags of ``struct statfs`` named as ``/proc/self/mounts`` names them.
_MOUNT_FLAGS = ((0x8, "nosuid"), (0x10, "nodev"), (0x4, "noexec"))
#: ``sizeof(struct statfs)`` with 64-bit inodes, and its fields' offsets.
STATFS_SIZE = 2168
_FSTYPE, _ON, _FROM, _FLAGS = 72, 88, 1112, 64


def _escape(field: str) -> str:
    """A path as the kernel writes it into ``/proc/self/mounts``."""
    return field.replace("\\", "\\134").replace(" ", "\\040").replace("\t", "\\011").replace("\n", "\\012")


def mount_lines(records: bytes) -> str:
    """``/proc/self/mounts`` text for an array of ``struct statfs`` *records*."""
    lines = []
    for start in range(0, len(records) - STATFS_SIZE + 1, STATFS_SIZE):
        record = records[start:start + STATFS_SIZE]

        def text(offset: int, size: int) -> str:
            return record[offset:offset + size].split(b"\0", 1)[0].decode(errors="surrogateescape")

        flags = int.from_bytes(record[_FLAGS:_FLAGS + 4], sys.byteorder)
        options = ["ro" if flags & 0x1 else "rw", *(name for bit, name in _MOUNT_FLAGS if flags & bit)]
        lines.append(f"{_escape(text(_FROM, 1024))} {_escape(text(_ON, 1024))} {text(_FSTYPE, 16)} "
                     f"{','.join(options)} 0 0")
    return "".join(line + "\n" for line in lines)


def _darwin_mounts() -> str:
    import ctypes

    libc = _libc()
    # x86_64 keeps the 32-bit-inode getfsstat under the plain name.
    call = getattr(libc, "getfsstat$INODE64", None) if platform.machine() == "x86_64" else None
    call = call or libc.getfsstat
    count = call(None, 0, 2)  # MNT_NOWAIT
    if count < 0:
        raise OSError(ctypes.get_errno(), "getfsstat")
    buffer = ctypes.create_string_buffer(STATFS_SIZE * (count + 8))
    count = call(buffer, len(buffer), 2)
    if count < 0:
        raise OSError(ctypes.get_errno(), "getfsstat")
    return mount_lines(buffer.raw[:count * STATFS_SIZE])


def meminfo_lines(total: int, available: int, swap_total: int, swap_free: int) -> str:
    """``/proc/meminfo`` text for these byte counts."""
    return "".join(f"{name}: {value // 1024} kB\n" for name, value in (
        ("MemTotal", total), ("MemFree", available), ("MemAvailable", available),
        ("SwapTotal", swap_total), ("SwapFree", swap_free)))


def _darwin_meminfo() -> str:
    total = sysctl_int("hw.memsize")
    # struct xsw_usage: total, avail, used (uint64), pagesize, encrypted.
    swap = sysctl("vm.swapusage", 32)
    swap_total, swap_free = (int.from_bytes(swap[i:i + 8], sys.byteorder) for i in (0, 8))
    # host_statistics64(HOST_VM_INFO64): free, active, inactive, wire (natural_t),
    # nine 64-bit counters, then purgeable and speculative.
    import ctypes

    libc = _libc()
    libc.mach_host_self.restype = ctypes.c_uint
    stats = (ctypes.c_uint32 * 38)()
    count = ctypes.c_uint(38)
    if libc.host_statistics64(libc.mach_host_self(), 4, stats, ctypes.byref(count)) != 0:
        raise OSError("host_statistics64")
    page = os.sysconf("SC_PAGE_SIZE")
    available = (stats[0] + stats[2] + stats[23]) * page
    return meminfo_lines(total, min(available, total), swap_total, swap_free)


def _darwin_cpuinfo() -> str:
    model = sysctl_text("machdep.cpu.brand_string")
    count = os.cpu_count() or 1
    return "".join(f"processor\t: {n}\nmodel name\t: {model}\n\n" for n in range(count))


def _darwin_uptime() -> str:
    # struct timeval: tv_sec (long), tv_usec.
    booted = int.from_bytes(sysctl("kern.boottime", 16)[:8], sys.byteorder)
    return f"{max(0.0, time.time() - booted):.2f} 0.00\n"


def _darwin_os_release() -> str:
    version = platform.mac_ver()[0]
    return f'NAME="macOS"\nVERSION_ID="{version}"\nPRETTY_NAME="macOS {version}"\n'


#: The files made on macOS, and what makes each.
SYNTHESIZED = {
    MOUNTS: _darwin_mounts,
    MEMINFO: _darwin_meminfo,
    CPUINFO: _darwin_cpuinfo,
    UPTIME: _darwin_uptime,
    OS_RELEASE: _darwin_os_release,
}
