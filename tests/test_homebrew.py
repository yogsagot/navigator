"""The Homebrew tap's formula: ``packaging/homebrew/``.  Checked without Homebrew
(packages.yml installs it on macOS): the template fills, the files its install
names exist, and publish.sh commits into a tap once."""

from __future__ import annotations

import importlib.util
import re
import shutil
import subprocess
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
HOMEBREW = ROOT / "packaging" / "homebrew"


def _update():
    spec = importlib.util.spec_from_file_location("homebrew_update", HOMEBREW / "update.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def test_the_template_fills_with_the_version_hash_and_resources():
    text = _update().render("9.8.7", "a" * 64, [("pyte", "https://files/pyte-0.8.2.tar.gz", "b" * 64)])
    assert not re.search(r"@[A-Z]+@", text)
    assert 'url "https://github.com/yogsagot/navigator/archive/refs/tags/v9.8.7.tar.gz"' in text
    assert f'sha256 "{"a" * 64}"' in text
    assert f'  resource "pyte" do\n    url "https://files/pyte-0.8.2.tar.gz"\n    sha256 "{"b" * 64}"\n  end\n' in text
    assert "virtualenv_install_with_resources" in text


def test_every_file_the_formula_installs_is_in_the_repository():
    paths = re.findall(r'install "(packaging/[^"]+)"', (HOMEBREW / "navigator-fm.rb").read_text())
    assert len(paths) == 4
    for path in paths:
        assert (ROOT / path).is_file(), path


def test_navigator_itself_is_not_a_resource():
    assert "navigator-fm" in _update().OWN


@pytest.mark.skipif(not shutil.which("git") or not shutil.which("bash"), reason="git and bash are needed")
def test_publish_commits_the_formula_once(tmp_path):
    tap = tmp_path / "tap.git"
    # GitHub's empty repository, its unborn HEAD named main: the first push is master all the same.
    subprocess.run(["git", "init", "--quiet", "--bare", "-b", "main", str(tap)], check=True)
    formula = tmp_path / "navigator-fm.rb"
    formula.write_text("class NavigatorFm < Formula\nend\n")
    env = {"TAP_URL": str(tap), "FORMULA": str(formula), "PATH": "/usr/bin:/bin", "HOME": str(tmp_path)}
    first = subprocess.run(["bash", str(HOMEBREW / "publish.sh"), "9.8.7"], env=env, capture_output=True, text=True)
    assert first.returncode == 0, first.stderr
    second = subprocess.run(["bash", str(HOMEBREW / "publish.sh"), "9.8.7"], env=env, capture_output=True, text=True)
    assert "already has" in second.stdout
    log = subprocess.run(["git", "--git-dir", str(tap), "log", "--all", "--format=%s"], capture_output=True, text=True)
    assert log.stdout.split("\n")[:1] == ["navigator-fm 9.8.7"] and log.stdout.count("navigator-fm") == 1
    branches = subprocess.run(["git", "--git-dir", str(tap), "branch", "--format=%(refname:short)"],
                              capture_output=True, text=True, check=True).stdout.split()
    assert branches == ["master"]


def test_a_commit_is_checked_from_a_local_tarball():
    text = _update().render("9.8.7", "a" * 64, [], url="file:///tmp/navigator.tar.gz")
    assert 'url "file:///tmp/navigator.tar.gz"\n  version "9.8.7"\n' in text and "archive/refs/tags" not in text


def test_7zz_comes_with_navigator():
    """p7zip's 7z takes every password as wrong on macOS: the formula brings the official 7-Zip."""
    assert 'depends_on "sevenzip"' in (ROOT / "packaging" / "homebrew" / "navigator-fm.rb").read_text(encoding="utf-8")
