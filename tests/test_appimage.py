"""The AppImage: ``packaging/appimage/build.sh`` and its ``AppRun``.  Checked here
without building one (packaging.yml and the release do that): the pins are
well-formed for both architectures, the files the build installs exist,
AppRun's two branches start what they should, and the extras it bundles are
pyproject.toml's."""

from __future__ import annotations

import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

from navigator.lib.system import bundle
from navigator.lib.system.roothelper import READY

ROOT = Path(__file__).resolve().parent.parent
BUILD = ROOT / "packaging" / "appimage" / "build.sh"
APPRUN = ROOT / "packaging" / "appimage" / "AppRun"

pytestmark = pytest.mark.skipif(not shutil.which("sh"), reason="sh is not installed")


def _assignments() -> dict[str, str]:
    return dict(re.findall(r"^([A-Z_0-9a-z]+)=(\S+)$", BUILD.read_text(), re.M))


@pytest.mark.parametrize("arch", ["x86_64", "aarch64"])
def test_every_download_is_pinned_for_both_architectures(arch):
    values = _assignments()
    for name in ("PYTHON_SHA256", "TOOL_SHA256", "RUNTIME_SHA256"):
        assert re.fullmatch(r"[0-9a-f]{64}", values[f"{name}_{arch}"]), name
    assert values[f"PYTHON_FILE_{arch}"].endswith(f"-manylinux2014_{arch}.AppImage")
    # AppRun names the interpreter's minor version; the pinned one must be it.
    minor = re.search(r"opt/python(3\.\d+)/bin", APPRUN.read_text()).group(1)
    assert values[f"PYTHON_FILE_{arch}"].startswith(f"python{minor}.")


def test_every_file_the_build_installs_is_in_the_repository():
    paths = re.findall(r"(?:install -D?m\d+|cp) (packaging/\S+)", BUILD.read_text())
    assert len(paths) >= 6
    for path in paths:
        assert (ROOT / path).is_file(), path


def test_the_bundled_extras_are_pyprojects():
    assert re.search(r'for name in \("sftp", "keyring", "images"\)', BUILD.read_text())


def test_the_helper_argument_is_the_one_elevate_sends():
    assert f'= {bundle.ROOT_HELPER_ARGUMENT} ]' in APPRUN.read_text()


@pytest.fixture
def appdir(tmp_path):
    """An AppDir whose 'interpreter' prints its arguments, one a line."""
    python = tmp_path / "opt" / "python3.12" / "bin" / "python3.12"
    python.parent.mkdir(parents=True)
    python.write_text('#!/bin/sh\nfor a in "$@"; do printf "%s\\n" "$a"; done\n')
    python.chmod(0o755)
    shutil.copy(APPRUN, tmp_path / "AppRun")
    return tmp_path


def _run(appdir: Path, *arguments: str) -> list[str]:
    done = subprocess.run([str(appdir / "AppRun"), *arguments], capture_output=True, text=True, check=True,
                          env={"PATH": os.environ.get("PATH", "/usr/bin:/bin")})
    return done.stdout.splitlines()


def test_apprun_starts_navigator_with_its_directory_as_an_argument(appdir):
    lines = _run(appdir, "--version", "a b")
    assert lines[0] == "-sP" and lines[1] == "-c"
    lib = str((appdir / "usr" / "lib" / "navigator-fm").resolve())
    assert lines[-3:] == [lib, "--version", "a b"]
    assert 'run_module("navigator"' in "\n".join(lines)


def test_apprun_starts_the_root_helper_isolated(appdir):
    lines = _run(appdir, bundle.ROOT_HELPER_ARGUMENT)
    assert lines[:3] == ["-I", "-B", "-c"]
    assert "from navigator.lib.system.roothelper import main" in "\n".join(lines)
    assert lines[-1] == str((appdir / "usr" / "lib" / "navigator-fm").resolve())


def test_the_helper_code_runs(tmp_path):
    """AppRun's -c program, run by this interpreter against this checkout: it must reach the helper's main."""
    code = re.search(r"--navigator-root-helper \]; then\n    exec \"\$PYTHON\" -I -B -c '(.*?)' \"\$LIB\"",
                     APPRUN.read_text(), re.S).group(1)
    done = subprocess.run([sys.executable, "-I", "-B", "-c", code, str(ROOT)], input=b"",
                          capture_output=True, timeout=30)
    assert done.stdout.startswith(READY)


def test_the_tree_is_opened_to_everyone_after_the_last_file_is_in():
    """python-appimage's directories are 0700: in a snap, whose files are root's, a user
    got ``exec: Permission denied`` on the interpreter (packages.yml, 2026-12-28)."""
    text = BUILD.read_text()
    chmod = text.index('chmod -R u+rwX,go+rX,go-w "$APPDIR"')
    assert chmod > text.index("stage.sh") and chmod > text.rindex("pip install")
    assert "! -perm -o=rx" in text[chmod:text.index('if [ -n "$ONLY_APPDIR" ]; then\n    echo')]
