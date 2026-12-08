#!/usr/bin/env python3
"""Keep the translated programming guides in step with English's
(``devdocs/guides/CODE/``, the ``developer-docs`` skill).

    ./venv/bin/python tools/guides.py status [CODE...]           # missing, stale and current pages
    ./venv/bin/python tools/guides.py sync [CODE...]             # copy English's code blocks into the translations
    ./venv/bin/python tools/guides.py stamp CODE [PAGE...]       # record the English text a translation follows
    ./venv/bin/python tools/guides.py anchors [--check] [CODE...]  # point links at the translated headings

A translation's code blocks are English's, byte for byte -- only the prose is
translated -- so ``sync`` can bring a code change to every language at once;
``tests/test_devdocs.py`` fails on a page whose blocks differ.  Each translated
page's first line, ``<!-- source: HASH -->``, is the English page it was
translated from (the first 12 hex digits of its SHA-256); a page whose English
has changed since is *stale*: still shown, with a note on the website, until a
translator brings its prose up to date and ``stamp`` records the new text.

A translator writes links as English does (``03-widgets.md#focus``);
``anchors`` rewrites each to the heading standing in the same place in the
translated page, as ``tools/help_anchors.py`` does for Help.  Links into the
library reference, which is English only, are left alone.
"""

from __future__ import annotations

import argparse
import hashlib
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from navigator.lib.help.pages import aliases  # noqa: E402
from navigator.lib.viewer.layout import slug  # noqa: E402

GUIDES = ROOT / "devdocs" / "guides"
ENGLISH = GUIDES / "en"

#: A fenced block: its opening line (with the language), body and closing fence.
FENCE = re.compile(r"^```[^\n]*\n.*?^```[ \t]*$", re.M | re.S)
#: The line a translation starts with.
SOURCE = re.compile(r"\A<!-- source: ([0-9a-f]{12}) -->\n")
_LINK = re.compile(r"\]\((?P<target>[^()\s#]*)#(?P<anchor>[^()\s]+)\)")


def languages() -> list[str]:
    """The codes of the languages with a directory of guides, English left out."""
    return sorted(p.name for p in GUIDES.iterdir() if p.is_dir() and p != ENGLISH)


def source_hash(page: Path) -> str:
    """The hash a translation of the English *page* records."""
    return hashlib.sha256(page.read_bytes()).hexdigest()[:12]


def recorded(page: Path) -> str | None:
    """The hash *page*'s ``source`` line records, or None when it has none."""
    found = SOURCE.match(page.read_text(encoding="utf-8"))
    return found.group(1) if found else None


def blocks(text: str) -> list[str]:
    """The fenced code blocks of *text*, fences included, in order."""
    return FENCE.findall(text)


def headings(page: Path) -> list[str]:
    """*page*'s heading anchors in order, as GitHub makes them."""
    taken: dict[str, int] = {}
    out: list[str] = []
    text = FENCE.sub("", page.read_text(encoding="utf-8"))
    for line in text.splitlines():
        if re.match(r"#{1,6} ", line):
            out.append(slug(line.lstrip("#").strip().replace("`", ""), taken))
    return out


def status(code: str) -> dict[str, list[str]]:
    """*code*'s pages by state: ``missing``, ``stale`` (English changed since), ``current``."""
    out: dict[str, list[str]] = {"missing": [], "stale": [], "current": []}
    for english in sorted(ENGLISH.glob("*.md")):
        page = GUIDES / code / english.name
        if not page.is_file():
            out["missing"].append(english.name)
        elif recorded(page) != source_hash(english):
            out["stale"].append(english.name)
        else:
            out["current"].append(english.name)
    return out


def sync(page: Path) -> str | None:
    """*page*'s text with English's code blocks in place of its own, or None when
    the two do not have the same number of blocks."""
    english = blocks((ENGLISH / page.name).read_text(encoding="utf-8"))
    text = page.read_text(encoding="utf-8")
    own = blocks(text)
    if len(own) != len(english):
        return None
    replacements = iter(english)
    return FENCE.sub(lambda m: next(replacements), text)


def stamp(page: Path) -> str:
    """*page*'s text with its ``source`` line set to its English page's current hash."""
    text = SOURCE.sub("", page.read_text(encoding="utf-8"))
    return f"<!-- source: {source_hash(ENGLISH / page.name)} -->\n" + text


def fix_anchors(page: Path) -> tuple[str, list[str]]:
    """*page*'s text with English anchors in links to its language's pages
    rewritten to the translated headings, and the links that could not be."""
    language = page.parent
    text = page.read_text(encoding="utf-8")
    problems: list[str] = []

    def rewrite(match: re.Match[str]) -> str:
        target, anchor = match["target"], match["anchor"]
        other = (page.parent / target).resolve() if target else page
        if not other.is_file() or other.parent != language.resolve():
            return match[0]  # the reference, or another language's: English anchors stand
        own = headings(other)
        if anchor in own:
            return match[0]
        english = ENGLISH / other.name
        mapped = aliases(headings(english), own).get(anchor) if english.is_file() else None
        if mapped is None:
            problems.append(f"{page.relative_to(GUIDES)}: no heading for {target}#{anchor}")
            return match[0]
        return f"]({target}#{mapped})"

    # Code blocks are English's and are left exactly as they are.
    parts = re.split(f"({FENCE.pattern})", text, flags=re.M | re.S)
    return "".join(p if i % 2 else _LINK.sub(rewrite, p) for i, p in enumerate(parts)), problems


def main(argv: list[str] | None = None) -> int:
    """The command line."""
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    sub = parser.add_subparsers(dest="command", required=True)
    for name in ("status", "sync"):
        sub.add_parser(name).add_argument("languages", nargs="*", metavar="CODE")
    stamp_ = sub.add_parser("stamp")
    stamp_.add_argument("language", metavar="CODE")
    stamp_.add_argument("pages", nargs="*", metavar="PAGE", help="file names (every page of the language by default)")
    anchors_ = sub.add_parser("anchors")
    anchors_.add_argument("languages", nargs="*", metavar="CODE")
    anchors_.add_argument("--check", action="store_true", help="write nothing; exit 1 when a page would change")
    args = parser.parse_args(argv)

    if args.command == "status":
        total = len(list(ENGLISH.glob("*.md")))
        for code in args.languages or languages():
            found = status(code)
            line = f"{code}: {len(found['current'])}/{total} current"
            for state in ("stale", "missing"):
                if found[state]:
                    line += f"; {state}: {', '.join(found[state])}"
            print(line)
        return 0

    if args.command == "stamp":
        names = args.pages or [p.name for p in sorted((GUIDES / args.language).glob("*.md"))]
        for name in names:
            page = GUIDES / args.language / name
            page.write_text(stamp(page), encoding="utf-8")
        return 0

    codes = args.languages or languages()
    failed = False
    for code in codes:
        for page in sorted((GUIDES / code).glob("*.md")):
            if args.command == "sync":
                text = sync(page)
                if text is None:
                    print(f"{page.relative_to(GUIDES)}: not the same number of code blocks as English; "
                          "fix it by hand", file=sys.stderr)
                    failed = True
                    continue
            else:
                text, problems = fix_anchors(page)
                for problem in problems:
                    print(problem, file=sys.stderr)
                failed = failed or bool(problems)
            if text != page.read_text(encoding="utf-8"):
                if getattr(args, "check", False):
                    print(f"{page.relative_to(GUIDES)}: anchors to rewrite", file=sys.stderr)
                    failed = True
                else:
                    page.write_text(text, encoding="utf-8")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
