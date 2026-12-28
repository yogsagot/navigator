"""Whether Navigator runs from an AppImage or a classic snap, and the variables their runtimes leave.

The runtime mounts the image on FUSE (``/tmp/.mount_XXXX``) and exports
``APPIMAGE`` (the image file), ``APPDIR`` (the mount), ``ARGV0`` and ``OWD``.
Two things follow:

- **Root cannot see the mount** (FUSE without ``allow_other``), so the root
  helper cannot be the running interpreter: it is the image file itself, run
  as root with ``--navigator-root-helper``, which mounts root's own copy
  (``AppRun``, ``elevate.ElevationManager.argv``).
- **The variables would reach every program Navigator starts** -- the console's
  shell and everything typed there -- and other programs read ``APPDIR`` or
  ``APPIMAGE`` as *I am inside an AppImage* and look for their files in this
  one's mount.  So :func:`adopt` takes them out of :data:`os.environ` once, at
  the start of ``main()``, before anything is spawned: one place instead of a
  scrub in every spawner.  :func:`restore_environment` gives them back to
  ``restart_process``, whose new copy has to know it is in an AppImage too.

A **classic snap** (``packaging/snap/``) is the same tree, mounted by snapd
under ``/snap/navigator-fm/REVISION``, which root can read: As root needs
nothing there.  But snapd exports ``SNAP`` and a score of ``SNAP_*``
variables, which other snaps' launchers and many programs (VS Code, Electron)
read as *I am that snap*; :func:`adopt` takes those out the same way.

Both carry python-appimage's interpreter, a manylinux build whose OpenSSL
looks for certificates under ``/opt/_internal``, which no host has.  Exporting
``SSL_CERT_FILE`` would be one more variable every child inherits, so
:func:`adopt` instead makes :meth:`ssl.SSLContext.load_default_certs` also
load the host's bundle (else the image's own copy), unless the user set
``SSL_CERT_FILE`` or ``SSL_CERT_DIR`` themselves.
"""

from __future__ import annotations

import os
import sys
from collections.abc import Mapping
from pathlib import Path

#: What the AppImage runtime exports, taken out of the environment by :func:`adopt`.
VARIABLES = ("APPIMAGE", "APPDIR", "ARGV0", "OWD")
#: The argument ``AppRun`` turns into the root helper.
ROOT_HELPER_ARGUMENT = "--navigator-root-helper"

#: The hosts' certificate bundles, in the order they are looked for (Debian, Fedora, openSUSE, Arch/Alpine).
HOST_CERTIFICATES = ("/etc/ssl/certs/ca-certificates.crt", "/etc/pki/tls/certs/ca-bundle.crt",
                     "/etc/ssl/ca-bundle.pem", "/etc/ssl/cert.pem")
#: The image's own bundle, below ``APPDIR`` (python-appimage's).
IMAGE_CERTIFICATES = "opt/_internal/certs.pem"

#: The image file this copy runs from, or None outside an AppImage (set by :func:`adopt`).
APPIMAGE: Path | None = None
#: ``"appimage"``, ``"snap"``, or None for anything else (set by :func:`adopt`).
KIND: str | None = None
#: The runtime's variables as :func:`adopt` found them.
_TAKEN: dict[str, str] = {}


def _inside(executable: str, directory: str) -> bool:
    try:
        Path(executable).resolve().relative_to(Path(directory).resolve())
    except (OSError, ValueError):
        return False
    return True


def kind_of(environ: Mapping[str, str], executable: str) -> str | None:
    """What *environ* says *executable* runs from: ``"appimage"`` (``APPIMAGE`` an
    existing file, *executable* inside ``APPDIR``), ``"snap"`` (*executable* inside
    ``SNAP``), else None.  A stray variable -- Navigator started from another
    AppImage's or snap's terminal -- is not ours, and is passed through."""
    image, mount = environ.get("APPIMAGE"), environ.get("APPDIR")
    if image and mount and Path(image).is_file() and _inside(executable, mount):
        return "appimage"
    snap = environ.get("SNAP")
    if snap and Path(snap).is_dir() and _inside(executable, snap):
        return "snap"
    return None


def adopt(environ: dict[str, str] | None = None, executable: str | None = None) -> Path | None:
    """Take the runtime's variables out of *environ* (:data:`os.environ`) when they are
    this copy's own, and set :data:`KIND` and :data:`APPIMAGE`.  Returns :data:`KIND`;
    idempotent."""
    global APPIMAGE, KIND
    environ = os.environ if environ is None else environ
    if KIND is not None:
        return KIND
    kind = kind_of(environ, sys.executable if executable is None else executable)
    if kind is None:
        return None
    KIND = kind
    if kind == "appimage":
        APPIMAGE = Path(environ["APPIMAGE"])
        root, names = environ["APPDIR"], [name for name in VARIABLES if name in environ]
    else:
        root, names = environ["SNAP"], [name for name in environ if name == "SNAP" or name.startswith("SNAP_")]
    if "SSL_CERT_FILE" not in environ and "SSL_CERT_DIR" not in environ:
        _load_certificates_from(certificates(root))
    for name in names:
        _TAKEN[name] = environ.pop(name)
    return KIND


def description() -> str:
    """How ``nav --version`` names the bundle this copy runs from, or ``""``."""
    if KIND == "appimage":
        return f", AppImage {APPIMAGE}"
    if KIND == "snap":
        return f", snap revision {_TAKEN.get('SNAP_REVISION', '?')}"
    return ""


def restore_environment(environ: Mapping[str, str]) -> dict[str, str]:
    """*environ* with the variables :func:`adopt` took put back (a copy)."""
    return {**environ, **_TAKEN}


def certificates(mount: str) -> str | None:
    """The certificate bundle a bundle mounted at *mount* verifies TLS against: the host's, else its own."""
    for path in (*HOST_CERTIFICATES, str(Path(mount) / IMAGE_CERTIFICATES)):
        if Path(path).is_file():
            return path
    return None


def _load_certificates_from(cafile: str | None) -> None:
    """Make every default TLS context trust *cafile* besides OpenSSL's own (missing) default."""
    if cafile is None:
        return
    import ssl  # here: only an AppImage pays for importing it at start

    original = ssl.SSLContext.load_default_certs

    def load_default_certs(self: ssl.SSLContext, purpose: ssl.Purpose = ssl.Purpose.SERVER_AUTH) -> None:
        original(self, purpose)
        self.load_verify_locations(cafile=cafile)

    ssl.SSLContext.load_default_certs = load_default_certs  # type: ignore[method-assign]
