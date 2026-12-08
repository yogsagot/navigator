"""The encrypted-vault tools, run as the user: gocryptfs and CryFS (FUSE),
and VeraCrypt (a volume file, mounted through its own sudo).

The password goes to each tool on its standard input -- never on its
command line, where every user's ``ps`` would see it, nor in its
environment.  Each runs in a session of its own, so it cannot ask on the
terminal Navigator draws on.  Everything here blocks: a thread's work.
"""

from __future__ import annotations

import os
import shutil
import subprocess
from dataclasses import dataclass
from pathlib import Path

from navkit.i18n import tr

TIMEOUT = 60

#: Each kind's program, and the package that has it.
PROGRAMS = {"gocryptfs": ("gocryptfs", "gocryptfs"), "cryfs": ("cryfs", "cryfs"),
            "veracrypt": ("veracrypt", "veracrypt")}
#: The names that are vaults, for Enter and the right-click menu.
MASKS = "gocryptfs.conf;cryfs.config;*.hc;*.tc"


class WrongPassword(Exception):
    """The tool refused the password."""


@dataclass(frozen=True)
class Vault:
    """A vault: its kind and its encrypted directory (or VeraCrypt's volume file)."""

    kind: str
    cipher: Path

    @property
    def name(self) -> str:
        return self.cipher.name


def detect(path: Path) -> Vault | None:
    """The vault *path* is -- a directory holding a vault's configuration, that
    configuration file itself, or a VeraCrypt volume -- or None."""
    if path.is_dir():
        if (path / "gocryptfs.conf").is_file():
            return Vault("gocryptfs", path)
        if (path / "cryfs.config").is_file():
            return Vault("cryfs", path)
        return None
    if path.name == "gocryptfs.conf":
        return Vault("gocryptfs", path.parent)
    if path.name == "cryfs.config":
        return Vault("cryfs", path.parent)
    if path.suffix.lower() in (".hc", ".tc") and path.is_file():
        return Vault("veracrypt", path)
    return None


def missing(kind: str) -> str:
    """Why *kind*'s vaults cannot be opened here (its program not installed), or ""."""
    program, package = PROGRAMS[kind]
    if shutil.which(program) is None:
        return tr("Opening a {kind} vault needs the {program} command (package {package})").format(
            kind=kind, program=program, package=package)
    if kind != "veracrypt" and shutil.which("fusermount3") is None and shutil.which("fusermount") is None:
        return tr("Opening a {kind} vault needs FUSE (package fuse3)").format(kind=kind)
    return ""


def _run(argv: list[str], password: str | None = None, env: dict[str, str] | None = None) -> subprocess.CompletedProcess[bytes]:
    return subprocess.run(argv, input=None if password is None else (password + "\n").encode(),
                          stdin=None if password is not None else subprocess.DEVNULL, capture_output=True,
                          timeout=TIMEOUT, start_new_session=True, env={**os.environ, **(env or {})})


def _said(done: subprocess.CompletedProcess[bytes]) -> str:
    text = (done.stderr or done.stdout).decode("utf-8", "replace").strip()
    return " ".join(text.split()) or tr("failed ({status})").format(status=done.returncode)


def mount(vault: Vault, point: Path, password: str) -> None:
    """*vault* opened at *point*: :class:`WrongPassword`, or ``OSError`` with the tool's words."""
    point.mkdir(mode=0o700, parents=True, exist_ok=True)
    if vault.kind == "gocryptfs":
        done = _run(["gocryptfs", "-q", "--", str(vault.cipher), str(point)], password)
        if done.returncode == 12 or b"password incorrect" in done.stderr.lower():
            raise WrongPassword
    elif vault.kind == "cryfs":
        if not (vault.cipher / "cryfs.config").is_file():
            # Run on a directory without its configuration, CryFS would make a new vault there.
            raise OSError(tr("{path} holds no cryfs.config").format(path=vault.cipher))
        done = _run(["cryfs", str(vault.cipher), str(point)], password, {"CRYFS_FRONTEND": "noninteractive"})
        if done.returncode == 11 or b"wrong password" in done.stderr.lower():
            raise WrongPassword
    else:
        done = _run(["veracrypt", "--text", "--non-interactive", "--stdin", "--pim=0", "--keyfiles=",
                     "--protect-hidden=no", str(vault.cipher), str(point)], password)
        if b"incorrect password" in (done.stderr + done.stdout).lower():
            raise WrongPassword
    if done.returncode != 0:
        raise OSError(_said(done))


def unmount(kind: str, point: Path) -> None:
    """The vault at *point* closed: ``OSError`` with the tool's words (``busy`` while something is in it)."""
    if kind == "veracrypt":
        argv = ["veracrypt", "--text", "--non-interactive", "--dismount", str(point)]
    else:
        argv = [shutil.which("fusermount3") or shutil.which("fusermount") or "fusermount3", "-u", str(point)]
    done = _run(argv)
    if done.returncode != 0:
        raise OSError(_said(done))


def is_mounted(point: Path) -> bool:
    return os.path.ismount(point)
