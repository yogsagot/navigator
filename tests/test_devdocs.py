"""The programming guides (``devdocs/guides/``) say nothing the code does not:
every ``python`` block compiles, every ``nml`` block parses, every block
marked ``<!-- test -->`` runs, and every link to another page -- a guide or
the library reference -- lands on a page and a heading that exist.  A
translation (``devdocs/guides/CODE/``) carries English's code blocks byte for
byte, as many headings, and the ``source`` line ``tools/guides.py`` reads (the
``developer-docs`` skill).

The widget showroom (``devdocs/guides/en/widgets/``) is held to more: each
page's markup is generated and every component it declares built, and each
page has the ``<!-- shot: WxH -->`` block ``tools/widget_shots.py`` paints
from (``tests/test_widget_shots.py`` paints them)."""

from __future__ import annotations

import re
import sys
import textwrap
import types
from pathlib import Path

import pytest

from navml.generator import generate
from navml.parser import parse
from navml.resolve import resolve
from navigator.lib.viewer.layout import slug

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))

import guides  # noqa: E402

DEVDOCS = ROOT / "devdocs"
WIDGETS = sorted((guides.ENGLISH / "widgets").glob("*.md"))
GUIDES = [*sorted(guides.ENGLISH.glob("*.md")), *WIDGETS]
TRANSLATED = sorted(page for code in guides.languages() for page in (guides.GUIDES / code).glob("*.md"))
PAGES = [DEVDOCS / "README.md", *GUIDES, *TRANSLATED]

_FENCE = re.compile(r"^(<!-- test -->\n)?```(\w*)[^\n]*\n(.*?)^```", re.M | re.S)
_LINK = re.compile(r"\]\(([^)\s]+)\)")


def blocks(page: Path) -> list[tuple[str, str, bool, int]]:
    """(language, code, marked to run, line) of each fenced block of *page*."""
    text = page.read_text(encoding="utf-8")
    return [(m.group(2), m.group(3), bool(m.group(1)), text.count("\n", 0, m.start()) + 1)
            for m in _FENCE.finditer(text)]


def anchors(page: Path) -> set[str]:
    taken: dict[str, int] = {}
    out: set[str] = set()
    fence = False
    for line in page.read_text(encoding="utf-8").splitlines():
        if line.startswith("```"):
            fence = not fence
        elif not fence and re.match(r"#{1,6} ", line):
            out.add(slug(line.lstrip("#").strip().replace("`", ""), taken))
    return out


def test_there_are_guides():
    assert GUIDES, "devdocs/guides/ has no pages"


@pytest.mark.parametrize("page", GUIDES, ids=lambda p: f"{p.parent.name}/{p.name}")
def test_python_blocks_compile(page):
    for language, code, _, line in blocks(page):
        if language == "python":
            compile(textwrap.dedent(code), f"{page.name}:{line}", "exec", dont_inherit=True)


@pytest.mark.parametrize("page", GUIDES, ids=lambda p: f"{p.parent.name}/{p.name}")
def test_nml_blocks_parse(page):
    for language, code, _, line in blocks(page):
        if language == "nml":
            parse(textwrap.dedent(code), filename=f"{page.name}:{line}")


@pytest.mark.parametrize("page", GUIDES, ids=lambda p: f"{p.parent.name}/{p.name}")
def test_marked_blocks_run(page, tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    for language, code, run, line in blocks(page):
        if run:
            assert language == "python", f"{page.name}:{line}: only a python block can be run"
            # A module of its own, as a reader's script would be: a dataclass looks its module up in
            # sys.modules, and this file's ``from __future__`` must not leak into the example.
            module = types.ModuleType("__guide__")
            monkeypatch.setitem(sys.modules, "__guide__", module)
            exec(compile(textwrap.dedent(code), f"{page.name}:{line}", "exec", dont_inherit=True), module.__dict__)


@pytest.mark.parametrize("page", PAGES, ids=lambda p: f"{p.parent.name}/{p.name}")
def test_links_land(page):
    text = page.read_text(encoding="utf-8")
    text = re.sub(r"^```.*?^```", "", text, flags=re.M | re.S)
    text = re.sub(r"`[^`\n]*`", "", text)
    broken = []
    for href in _LINK.findall(text):
        if re.match(r"[a-z]+:", href):
            continue
        path, _, anchor = href.partition("#")
        target = (page.parent / path).resolve() if path else page
        if (not target.exists() and page in TRANSLATED and target.parent == page.parent.resolve()
                and (guides.ENGLISH / target.name).is_file()):
            target = guides.ENGLISH / target.name  # not translated yet: English stands in, as on the site
            anchor = ""  # an English anchor into it is then English's, which the English page's test checks
        if not target.exists():
            broken.append(href)
        elif anchor and target.suffix == ".md" and anchor not in anchors(target):
            broken.append(href)
    assert not broken, f"{page.name}: links leading nowhere: {broken}"


@pytest.mark.parametrize("page", TRANSLATED, ids=lambda p: f"{p.parent.name}/{p.name}")
def test_a_translation_follows_its_english_page(page):
    english = guides.ENGLISH / page.name
    assert english.is_file(), f"{page}: no English page of that name"
    text = page.read_text(encoding="utf-8")
    assert guides.recorded(page), f"{page}: no <!-- source: HASH --> first line (tools/guides.py stamp)"
    assert guides.blocks(text) == guides.blocks(english.read_text(encoding="utf-8")), (
        f"{page}: its code blocks are not English's (tools/guides.py sync)")
    assert len(guides.headings(page)) == len(guides.headings(english)), f"{page}: not as many headings as English"


_DECLARED = re.compile(r"^([A-Z]\w*)\(", re.M)


@pytest.mark.parametrize("page", WIDGETS, ids=lambda p: p.name)
def test_a_widget_pages_markup_builds(page, tmp_path, monkeypatch):
    """Each ``nml`` block is a document that generates, runs, and builds every component it declares."""
    monkeypatch.chdir(tmp_path)
    for language, code, _, line in blocks(page):
        if language != "nml":
            continue
        name = f"{page.stem.replace('-', '_')}_{line}"
        source = generate(resolve(parse(textwrap.dedent(code), filename=f"{name}.nml")))
        module = types.ModuleType(name)
        monkeypatch.setitem(sys.modules, name, module)
        exec(compile(source, f"{page.name}:{line}", "exec", dont_inherit=True), module.__dict__)
        for component in _DECLARED.findall(textwrap.dedent(code)):
            module.__dict__[component]()


@pytest.mark.parametrize("page", [page for page in WIDGETS if page.name != "README.md"], ids=lambda p: p.name)
def test_a_widget_page_has_its_picture(page):
    import widget_shots

    assert widget_shots.shot_of(page) is not None, f"{page.name}: no <!-- shot: WxH --> python block"
    assert f"](shots/{page.stem}.svg)" in page.read_text(encoding="utf-8"), f"{page.name}: does not show its picture"
