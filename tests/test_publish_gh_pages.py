"""``tools/website/publish-gh-pages.sh`` against a publish landing on gh-pages while it runs: the lease refuses, and
the script publishes over what landed without building the site again -- or, out of attempts, exits 75 having
pushed nothing."""

from __future__ import annotations

import os
import shutil
import subprocess
import sys
import textwrap
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent

pytestmark = pytest.mark.skipif(shutil.which("git") is None, reason="git is not installed")


def git(*args: str, cwd: Path) -> str:
    env = {**os.environ, "GIT_AUTHOR_NAME": "t", "GIT_AUTHOR_EMAIL": "t@t", "GIT_COMMITTER_NAME": "t",
           "GIT_COMMITTER_EMAIL": "t@t", "GIT_CONFIG_GLOBAL": os.devnull, "GIT_CONFIG_NOSYSTEM": "1"}
    return subprocess.run(["git", *args], cwd=cwd, env=env, check=True, capture_output=True, text=True).stdout.strip()


@pytest.fixture
def setup(tmp_path):
    """gh-pages as a release left it, a checkout with the script, a build stub counting its runs, and a ``git`` shim
    that lands another publish (the plugin index's) on gh-pages just before the script's first push."""
    remote = tmp_path / "remote.git"
    git("init", "--bare", "--quiet", str(remote), cwd=tmp_path)
    seed = tmp_path / "seed"
    seed.mkdir()
    git("init", "--quiet", "-b", "gh-pages", cwd=seed)
    (seed / "deb").mkdir()
    (seed / "deb" / "Release").write_text("repository\n")
    git("add", "-A", cwd=seed)
    git("commit", "--quiet", "-m", "release", cwd=seed)
    git("push", "--quiet", str(remote), "gh-pages", cwd=seed)

    work = tmp_path / "work"
    (work / "tools" / "website").mkdir(parents=True)
    shutil.copy(ROOT / "tools" / "website" / "publish-gh-pages.sh", work / "tools" / "website")
    git("init", "--quiet", cwd=work)
    git("add", "-A", cwd=work)
    git("commit", "--quiet", "-m", "source", cwd=work)

    builds = tmp_path / "builds"
    stub = tmp_path / "python"
    stub.write_text(textwrap.dedent(f"""\
        #!{sys.executable}
        import pathlib, sys
        args = sys.argv[1:]
        if "--own-names" in args:
            print("index.html")
            sys.exit(0)
        out = pathlib.Path(args[args.index("--out") + 1])
        out.mkdir(parents=True, exist_ok=True)
        (out / "index.html").write_text("site\\n")
        with open({str(builds)!r}, "a") as f:
            f.write("build\\n")
        """))
    stub.chmod(0o755)

    shim_dir = tmp_path / "bin"
    shim_dir.mkdir()
    landed = tmp_path / "landed"
    real_git = shutil.which("git")
    shim = shim_dir / "git"
    shim.write_text(textwrap.dedent(f"""\
        #!{sys.executable}
        import os, pathlib, subprocess, sys
        landed = pathlib.Path({str(landed)!r})
        if "push" in sys.argv[1:3] and not landed.exists():  # the plugin index publishing meanwhile
            landed.write_text("")
            seed = pathlib.Path({str(seed)!r})
            (seed / "plugins.json").write_text("index\\n")
            for step in (["add", "-A"], ["commit", "--quiet", "-m", "index"],
                         ["push", "--quiet", {str(remote)!r}, "gh-pages"]):
                subprocess.run([{real_git!r}, *step], cwd=seed, check=True)
        os.execv({real_git!r}, [{real_git!r}, *sys.argv[1:]])
        """))
    shim.chmod(0o755)

    env = {**os.environ, "PYTHON": str(stub), "PATH": f"{shim_dir}{os.pathsep}{os.environ['PATH']}",
           "GIT_AUTHOR_NAME": "t", "GIT_AUTHOR_EMAIL": "t@t", "GIT_COMMITTER_NAME": "t",
           "GIT_COMMITTER_EMAIL": "t@t", "GIT_CONFIG_GLOBAL": os.devnull, "GIT_CONFIG_NOSYSTEM": "1"}

    def publish(**extra: str) -> subprocess.CompletedProcess:
        return subprocess.run(["sh", "tools/website/publish-gh-pages.sh", str(remote), "https://x/"], cwd=work,
                              env={**env, **extra}, capture_output=True, text=True)

    return publish, remote, builds


def test_a_publish_that_lands_meanwhile_is_published_over_without_building_again(setup):
    publish, remote, builds = setup
    run = publish()
    assert run.returncode == 0, run.stderr
    assert "gh-pages moved" in run.stderr
    # The site is built once: building inside the lease's window is what lost every attempt (2026-12-18).
    assert builds.read_text().count("build") == 1
    # Published over what landed: the index's file and the release's kept, the site's added.
    assert git("ls-tree", "-r", "--name-only", "gh-pages", cwd=remote).split() == [
        ".nojekyll", "deb/Release", "index.html", "plugins.json"]


def test_out_of_attempts_it_exits_75_having_pushed_nothing(setup):
    publish, remote, _builds = setup
    run = publish(ATTEMPTS="1")
    assert run.returncode == 75, run.stderr
    assert git("ls-tree", "-r", "--name-only", "gh-pages", cwd=remote).split() == ["deb/Release", "plugins.json"]
