"""``tools/website/publish-gh-pages.sh`` against a publish landing on gh-pages while it runs: nothing pushed, status
75 -- what the workflow answers by running it again -- and the second run publishing over what landed."""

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


def test_a_publish_that_lands_meanwhile_makes_it_exit_75_and_the_next_run_publishes_over_it(tmp_path):
    remote = tmp_path / "remote.git"
    git("init", "--bare", "--quiet", str(remote), cwd=tmp_path)
    # gh-pages as a release left it: a repository file the site must keep.
    seed = tmp_path / "seed"
    seed.mkdir()
    git("init", "--quiet", "-b", "gh-pages", cwd=seed)
    (seed / "deb").mkdir()
    (seed / "deb" / "Release").write_text("repository\n")
    git("add", "-A", cwd=seed)
    git("commit", "--quiet", "-m", "release", cwd=seed)
    git("push", "--quiet", str(remote), "gh-pages", cwd=seed)

    # A checkout with the script and a build that, the first time, lets another publish land on gh-pages first.
    work = tmp_path / "work"
    (work / "tools" / "website").mkdir(parents=True)
    shutil.copy(ROOT / "tools" / "website" / "publish-gh-pages.sh", work / "tools" / "website")
    git("init", "--quiet", cwd=work)
    git("add", "-A", cwd=work)
    git("commit", "--quiet", "-m", "source", cwd=work)
    landed = tmp_path / "landed"
    stub = tmp_path / "python"
    stub.write_text(textwrap.dedent(f"""\
        #!{sys.executable}
        import pathlib, subprocess, sys
        args = sys.argv[1:]
        if "--own-names" in args:
            print("index.html")
            sys.exit(0)
        out = pathlib.Path(args[args.index("--out") + 1])
        out.mkdir(parents=True, exist_ok=True)
        (out / "index.html").write_text("site\\n")
        marker = pathlib.Path({str(landed)!r})
        if not marker.exists():  # the plugin index publishing meanwhile
            marker.write_text("")
            seed = pathlib.Path({str(seed)!r})
            (seed / "plugins.json").write_text("index\\n")
            subprocess.run(["git", "add", "-A"], cwd=seed, check=True)
            subprocess.run(["git", "commit", "--quiet", "-m", "index"], cwd=seed, check=True)
            subprocess.run(["git", "push", "--quiet", {str(remote)!r}, "gh-pages"], cwd=seed, check=True)
        """))
    stub.chmod(0o755)
    env = {**os.environ, "PYTHON": str(stub), "GIT_AUTHOR_NAME": "t", "GIT_AUTHOR_EMAIL": "t@t",
           "GIT_COMMITTER_NAME": "t", "GIT_COMMITTER_EMAIL": "t@t", "GIT_CONFIG_GLOBAL": os.devnull,
           "GIT_CONFIG_NOSYSTEM": "1"}

    def publish() -> subprocess.CompletedProcess:
        return subprocess.run(["sh", "tools/website/publish-gh-pages.sh", str(remote), "https://x/"], cwd=work,
                              env=env, capture_output=True, text=True)

    first = publish()
    assert first.returncode == 75, first.stderr
    assert "gh-pages moved" in first.stderr
    assert git("ls-tree", "-r", "--name-only", "gh-pages", cwd=remote).split() == ["deb/Release", "plugins.json"]
    second = publish()
    assert second.returncode == 0, second.stderr
    # Published over what landed: the index's file and the release's kept, the site's added.
    assert git("ls-tree", "-r", "--name-only", "gh-pages", cwd=remote).split() == [
        ".nojekyll", "deb/Release", "index.html", "plugins.json"]
