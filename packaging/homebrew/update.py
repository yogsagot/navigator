"""Write the Homebrew tap's formula for a release: build/homebrew/navigator-fm.rb.

    python3 packaging/homebrew/update.py VERSION [--tarball FILE] [--out DIR]
                                         [--url URL] [--resolve-from DIR]

The template (``navigator-fm.rb`` beside this) gets the version, the SHA-256
of the tag's tarball (downloaded, or *FILE*), and a ``resource`` block for
every dependency: resolved by pip for ``navigator-fm==VERSION`` under
``packaging/constraints.txt`` -- so python-bidi stays at 0.4.2, the pure-Python
release, as in the .deb -- and each one's sdist found on PyPI, which is what
Homebrew builds from.  ``brew update-python-resources`` would do the second
half, but not with the constraint, and only on a machine with Homebrew.

A commit is checked before it is a release (packages.yml) with ``--tarball``
a ``git archive`` of it, ``--url`` that file's ``file://`` URL, and
``--resolve-from .``: the dependencies the checkout declares, not PyPI's
release's.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import subprocess
import sys
import tempfile
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
TEMPLATE = Path(__file__).with_name("navigator-fm.rb")
CONSTRAINTS = ROOT / "packaging" / "constraints.txt"
TARBALL = "https://github.com/yogsagot/navigator/archive/refs/tags/v{version}.tar.gz"
#: Navigator itself is the formula, not one of its resources.
OWN = {"navigator-fm"}


def resolve(version: str, source: Path | None = None) -> list[tuple[str, str]]:
    """``(name, version)`` of everything ``navigator-fm==version`` (or the project in *source*)
    installs, by pip's resolver."""
    with tempfile.TemporaryDirectory() as scratch:
        report = Path(scratch) / "report.json"
        subprocess.run([sys.executable, "-m", "pip", "install", "--quiet", "--dry-run", "--ignore-installed",
                        "--report", str(report), "--constraint", str(CONSTRAINTS),
                        str(source) if source is not None else f"navigator-fm=={version}"],
                       check=True)
        installed = json.loads(report.read_text())["install"]
    found = [(item["metadata"]["name"].lower(), item["metadata"]["version"]) for item in installed]
    return sorted((name, release) for name, release in found if name not in OWN)


def sdist(name: str, version: str) -> tuple[str, str]:
    """The URL and SHA-256 of *name* *version*'s sdist on PyPI."""
    with urllib.request.urlopen(f"https://pypi.org/pypi/{name}/{version}/json", timeout=60) as answer:
        urls = json.load(answer)["urls"]
    for item in urls:
        if item["packagetype"] == "sdist":
            return item["url"], item["digests"]["sha256"]
    raise SystemExit(f"update.py: {name} {version} has no sdist on PyPI")


def resource_blocks(resources: list[tuple[str, str, str]]) -> str:
    """The formula's ``resource`` blocks for ``(name, url, sha256)``, in Homebrew's layout."""
    return "".join(f'  resource "{name}" do\n    url "{url}"\n    sha256 "{sha256}"\n  end\n\n'
                   for name, url, sha256 in resources)


def render(version: str, sha256: str, resources: list[tuple[str, str, str]], url: str | None = None) -> str:
    """The template filled in; *url* in place of the tag's tarball."""
    text = TEMPLATE.read_text()
    for placeholder, value in (("@VERSION@", version), ("@SHA256@", sha256), ("@RESOURCES@\n", resource_blocks(resources))):
        if placeholder not in text:
            raise SystemExit(f"update.py: the template has no {placeholder.strip()}")
        text = text.replace(placeholder, value)
    if url is not None:
        # Homebrew reads the version off the URL, and a local file's has none.
        text = text.replace(f'url "{TARBALL.format(version=version)}"', f'url "{url}"\n  version "{version}"', 1)
    return text


def main(argv: list[str] | None = None) -> int:
    """The command line: write the formula, and say where."""
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("version")
    parser.add_argument("--tarball", type=Path, help="the tag's tarball, instead of downloading it")
    parser.add_argument("--out", type=Path, default=ROOT / "build" / "homebrew")
    parser.add_argument("--url", help="where the formula fetches the source, instead of the tag's tarball")
    parser.add_argument("--resolve-from", type=Path, help="resolve the dependencies of this project directory")
    args = parser.parse_args(argv)
    if args.tarball is not None:
        data = args.tarball.read_bytes()
    else:
        with urllib.request.urlopen(TARBALL.format(version=args.version), timeout=120) as answer:
            data = answer.read()
    resources = [(name, *sdist(name, release)) for name, release in resolve(args.version, args.resolve_from)]
    args.out.mkdir(parents=True, exist_ok=True)
    target = args.out / "navigator-fm.rb"
    target.write_text(render(args.version, hashlib.sha256(data).hexdigest(), resources, args.url))
    print(f"update.py: {target} for {args.version} ({len(resources)} resources)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
