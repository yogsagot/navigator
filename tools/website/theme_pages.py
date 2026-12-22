"""The website's theme pages (the ``navigator-website`` skill, *Themes*): in
each language, a gallery of the README's desktop in every shipped theme, and a
page a theme showing it in several scenes.

The pictures are painted at every build by ``tools/screenshot.py``, in every
theme and every language built, and never committed: they would be hundreds of
megabytes in git, and the desktop shows the version, so committed copies would
go stale at each release.  A paint changes the process's working directory,
environment, settings and language, so each runs in a worker process, many at
once (a paint mostly waits for the application to settle, so there are more
workers than processors).  Painting them all takes long (11,025 screens: some
17 minutes on 12 processors, hours on a small server), so ``build.py`` keeps
them in a cache outside the site (:func:`paint_all`'s *cache*): a screen is
painted again only when Navigator's version, its theme's sheet or
``tools/screenshot.py`` changed -- so between releases the pictures may lag a
change in the code or a translation, and ``--repaint`` paints them all anew.

The pages' text is translated in ``tools/website/locales/CODE.toml``, English
being the key, as the application's catalogues are: the captions here, and each
theme's title, description and credits as its sheet's header comment gives them.
``python tools/website/theme_pages.py missing CODE`` prints what a catalogue
lacks, as TOML to fill in; ``check`` exits 1 on any gap or stale entry.

This module knows the themes and writes the pages' bodies; ``build.py`` puts
them in the site's frame.
"""

from __future__ import annotations

import hashlib
import html
import json
import multiprocessing
import os
import re
import string
import sys
import tomllib
from collections.abc import Callable
from concurrent.futures import ProcessPoolExecutor
from dataclasses import dataclass
from pathlib import Path, PurePosixPath

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
THEMES = ROOT / "navigator" / "styles" / "themes"
LOCALES = HERE / "locales"
DEFAULT = "default"

#: The scenes a theme's page shows, ``tools/screenshot.py``'s by name, and their captions.
#: The first is the README's desktop, the gallery's picture.
SCENES: tuple[tuple[str, str], ...] = (
    ("desktop", "The desktop: two file panels and the About box"),
    ("panel-detailed", "A panel in the detailed view"),
    ("file-menu", "The File menu"),
    ("editor", "The editor, with syntax highlighting"),
    ("viewer", "The viewer"),
    ("copy", "Copying files"),
    ("compare-files", "Comparing two files"),
)

#: Where a theme comes from, as its sheet's header says, in the gallery's order: key, anchor, heading, about.
GROUPS = (
    ("dn", "dos-navigator", "DOS Navigator's palettes",
     "Converted from the .PAL files of DOS Navigator 1.51, in the colours the VGA showed them."),
    ("modern", "modern", "Modern themes",
     "Written for Navigator from today's popular editor themes, and a few of its own, in exact RGB."),
)

PINNED = ("This palette reprograms the sixteen VGA colour registers, and Navigator pins them to the values it "
          "asks for.")
UNPINNED = "This palette leaves the sixteen VGA colour registers alone: it only rearranges the standard colours."

#: The pages' own captions, besides the scenes' and the groups'.  `code` and *emphasis* are kept as
#: they are written; {placeholders} are filled in.
CAPTIONS = (
    "Navigator ships {count} colour schemes. Each is shown here on the same desktop as the front page's; choose "
    "one for its page of other screens.",
    "Start Navigator with `--theme NAME` to use one; `--list-themes` names them. *Options > Colors* changes the "
    "theme in use: see {link}.",
    "Navigator's desktop in the {theme} theme",
    "{caption}, in the {theme} theme",
    "Theme: {theme}",
    "All the themes",
)


@dataclass
class Theme:
    """A shipped theme, as its sheet's header comment describes it."""

    name: str  # what --theme takes
    title: str  # "Nord"
    blurb: str  # "arctic blue-greys, frost blues and a muted aurora."
    notes: list[str]  # the header's paragraphs worth showing: credits, licences, pinned registers
    group: str  # a GROUPS key
    sheet: Path


def site_directory(code: str) -> str:
    """The directory *code*'s pages are written under: the code kebab-cased, as every URL is --
    ``zh-tw`` for the catalogues' ``zh_TW``."""
    return code.lower().replace("_", "-")


def gallery_out(code: str) -> PurePosixPath:
    """Where *code*'s gallery is written."""
    return PurePosixPath(site_directory(code)) / "themes" / "index.html"


def theme_out(code: str, theme: str) -> PurePosixPath:
    """Where *code*'s page of *theme* is written."""
    return PurePosixPath(site_directory(code)) / "themes" / theme / "index.html"


def _header(text: str) -> list[str]:
    """The sheet's first comment as paragraphs of plain text."""
    found = re.match(r"\s*/\*(.*?)\*/", text, re.S)
    if found is None:
        return []
    lines = [re.sub(r"^\s*\*\s?", "", line).rstrip() for line in found.group(1).splitlines()]
    paragraphs: list[str] = []
    current: list[str] = []
    for line in [*lines, ""]:
        if line.strip():
            current.append(line.strip())
        elif current:
            paragraphs.append(" ".join(current))
            current = []
    return paragraphs


def describe(sheet: Path) -> Theme:
    """*sheet*'s theme: its title and blurb from the header's first line
    (``Title -- blurb``), its credits from the paragraphs before ``Generated by``."""
    paragraphs = _header(sheet.read_text(encoding="utf-8"))
    first = paragraphs[0] if paragraphs else sheet.stem
    title, _, blurb = first.partition(" -- ")
    generated = next((i for i, paragraph in enumerate(paragraphs) if paragraph.startswith("Generated by")),
                     len(paragraphs))
    group = "dn" if "palconv.py" in " ".join(paragraphs[generated:generated + 1]) else "modern"
    notes = paragraphs[1:generated]
    if group == "dn":
        pins = any("reprograms the sixteen VGA colour registers" in paragraph for paragraph in paragraphs)
        notes.append(PINNED if pins else UNPINNED)
    return Theme(sheet.stem, title.strip(), blurb.strip(), notes, group, sheet)


def shipped_themes(only: list[str] | None = None) -> list[Theme]:
    """The themes in ``navigator/styles/themes/`` -- never the user's own --, the default first, then
    DOS Navigator's, then the modern ones; *only* keeps those named."""
    themes = [describe(sheet) for sheet in sorted(THEMES.glob("*.nss"))]
    if only is not None:
        unknown = set(only) - {theme.name for theme in themes}
        if unknown:
            raise LookupError(f"no shipped theme {sorted(unknown)}")
        themes = [theme for theme in themes if theme.name in only]
    order = {key: i for i, (key, *_) in enumerate(GROUPS)}
    return sorted(themes, key=lambda theme: (theme.name != DEFAULT, order[theme.group], theme.name))


# -- translation ----------------------------------------------------------------------------------------------

def keys(themes: list[Theme] | None = None) -> list[str]:
    """Every text the pages show, in English: what a catalogue translates."""
    found = [*CAPTIONS, *(caption for _, caption in SCENES)]
    for _, _, heading, about in GROUPS:
        found += [heading, about]
    for theme in themes if themes is not None else shipped_themes():
        found += [text for text in (theme.title, theme.blurb, *theme.notes) if text]
    return list(dict.fromkeys(found))


def catalogue(code: str) -> dict[str, str]:
    """*code*'s translations, English to its own; English's is empty."""
    path = LOCALES / f"{code}.toml"
    if code == "en" or not path.is_file():
        return {}
    with path.open("rb") as file:
        return tomllib.load(file)


def _fields(text: str) -> set[str]:
    return {name for _, name, _, _ in string.Formatter().parse(text) if name}


class Text:
    """*code*'s translation of a key, with its placeholders filled in; the English where there is none."""

    def __init__(self, code: str) -> None:
        self.code = code
        self.strings = catalogue(code)

    def __call__(self, key: str, **values: str) -> str:
        text = self.strings.get(key) or key
        return text.format(**values) if values else text


def markup(text: str, **links: str) -> str:
    """*text* as HTML: escaped, `code` and *emphasis* marked, and each {name} the HTML *links* give."""
    escaped = html.escape(text, quote=False)
    escaped = re.sub(r"`([^`]+)`", r"<code>\1</code>", escaped)
    escaped = re.sub(r"\*([^*]+)\*", r"<em>\1</em>", escaped)
    for name, value in links.items():
        escaped = escaped.replace("{" + name + "}", value)
    return escaped


def problems(codes: list[str]) -> list[str]:
    """What each of *codes*' catalogues lacks, keeps that no page shows, or translates with other
    placeholders."""
    wanted = keys()
    found: list[str] = []
    for code in codes:
        if code == "en":
            continue
        strings = catalogue(code)
        if not (LOCALES / f"{code}.toml").is_file():
            found.append(f"{code}: no tools/website/locales/{code}.toml")
            continue
        for key in wanted:
            if not strings.get(key):
                found.append(f"{code}: missing {key!r}")
            elif _fields(strings[key]) != _fields(key):
                found.append(f"{code}: {key!r} has placeholders {sorted(_fields(strings[key]))}")
        for key in set(strings) - set(wanted):
            found.append(f"{code}: stale {key!r}")
    return found


# -- painting -------------------------------------------------------------------------------------------------

def _paint(theme: str, scene_name: str, code: str, path: str) -> str:
    """In a worker: paint *scene_name* in *theme* and *code*'s language into the SVG file *path*."""
    tools = str(ROOT / "tools")
    if tools not in sys.path:
        sys.path.insert(0, tools)
    import screenshot  # noqa: PLC0415 -- in the worker only: it imports the whole application

    scene = next(scene for scene in screenshot.SCENES if scene.name == scene_name)
    # Always named, English too: a worker painted another language before this.
    buffer, info = screenshot.paint(scene, theme, language_code=code)
    Path(path).write_text(screenshot.as_svg(buffer, info), encoding="utf-8")
    return path


def fingerprint(theme: Theme, scene: str) -> str:
    """What a cached picture of *scene* in *theme* was painted from: Navigator's version, the theme's
    sheet and the painter. Any of them changed, the picture is painted again."""
    from navigator import __version__  # noqa: PLC0415

    digest = hashlib.sha256()
    for part in (__version__.encode(), scene.encode(), theme.sheet.read_bytes(),
                 (ROOT / "tools" / "screenshot.py").read_bytes()):
        digest.update(len(part).to_bytes(8, "big") + part)
    return digest.hexdigest()[:16]


#: What one painting worker holds, about 95 MB measured, with room to spare.
WORKER_MEMORY = 150 * 1024 * 1024


def default_jobs() -> int:
    """How many pictures to paint at once: one a processor this process may use, but no more than the
    memory now free holds -- three a processor once pegged every core and a small server ran out."""
    try:
        processors = len(os.sched_getaffinity(0))
    except AttributeError:  # not Linux
        processors = os.cpu_count() or 1
    try:
        with open("/proc/meminfo", encoding="ascii") as meminfo:
            available = next(int(line.split()[1]) * 1024 for line in meminfo if line.startswith("MemAvailable:"))
    except (OSError, StopIteration, ValueError):
        return processors
    return max(1, min(processors, available // WORKER_MEMORY))


def paint_all(themes: list[Theme], codes: list[str], scratch: Path, jobs: int | None = None,
              progress: Callable[[int, int], None] | None = None, cache: Path | None = None,
              repaint: bool = False) -> dict[tuple[str, str, str], Path]:
    """Every scene of every theme in each language of *codes*, by ``(code, theme, scene)``; *jobs*
    painted at once (:func:`default_jobs` by default).  With *cache*, a picture
    painted before from the same :func:`fingerprint` is taken from there (unless *repaint*) and a new
    one kept there, replacing its stale versions; else they are painted into *scratch*."""
    where = cache if cache is not None else scratch
    where.mkdir(parents=True, exist_ok=True)
    shots: dict[tuple[str, str, str], Path] = {}
    tasks: list[tuple[str, str, str, Path]] = []
    for theme in themes:
        for scene, _ in SCENES:
            key = fingerprint(theme, scene)
            for code in codes:
                path = where / f"{code}--{theme.name}--{scene}--{key}.svg"
                shots[code, theme.name, scene] = path
                if repaint or cache is None or not path.is_file():
                    tasks.append((code, theme.name, scene, path))
    if tasks:
        if progress is not None and cache is not None:
            print(f"themes: {len(shots) - len(tasks)} screens from the cache, {len(tasks)} to paint",
                  file=sys.stderr, flush=True)
        workers = max(1, min(jobs or default_jobs(), len(tasks)))
        # spawn, not fork: a forked worker would inherit the builder's imports and state.
        with ProcessPoolExecutor(workers, mp_context=multiprocessing.get_context("spawn")) as pool:
            # Painted beside the cache and moved in when whole: an interrupted build leaves no half picture.
            futures = [pool.submit(_paint, theme, scene, code, str(path.with_suffix(".part")))
                       for code, theme, scene, path in tasks]
            for done, (future, task) in enumerate(zip(futures, tasks), 1):
                future.result()  # a failed paint fails the build
                path = task[3]
                os.replace(path.with_suffix(".part"), path)
                if progress is not None:
                    progress(done, len(tasks))
    if cache is not None:  # the stale versions of what this build used
        used = {path.name for path in shots.values()}
        prefixes = {path.name.rsplit("--", 1)[0] + "--" for path in shots.values()}
        for old in cache.glob("*.svg"):
            if old.name not in used and old.name.rsplit("--", 1)[0] + "--" in prefixes:
                old.unlink()
    return shots


# -- the pages ------------------------------------------------------------------------------------------------

def _rel(target: PurePosixPath, page: PurePosixPath) -> str:
    return html.escape(os.path.relpath(str(target), str(page.parent)))


def _heading(anchor: str, text: str) -> str:
    return (f'<h2 id="{anchor}">{html.escape(text)}'
            f'<a class="anchor" href="#{anchor}" aria-hidden="true">§</a></h2>')


def _described(text: Text, theme: Theme) -> str:
    title = html.escape(text(theme.title))
    return f"{title} -- {html.escape(text(theme.blurb))}" if theme.blurb else title


def gallery_body(code: str, themes: list[Theme], shots: dict[tuple[str, str, str], Path],
                 inline_svg: Callable[[Path, str], str], help_page: tuple[PurePosixPath, str]) -> str:
    """*code*'s gallery: the desktop in each theme, a card a theme linking its page; *help_page* is
    Help's page on colours in that language, where and what it is called."""
    text = Text(code)
    here = gallery_out(code)
    link = f'<a href="{_rel(help_page[0], here)}">{html.escape(help_page[1])}</a>'
    parts = [f"<p>{markup(text(CAPTIONS[0], count=str(len(themes))))}</p>",
             f"<p>{markup(text(CAPTIONS[1]), link=link)}</p>"]
    for key, anchor, heading, about in GROUPS:
        members = [theme for theme in themes if theme.group == key]
        if not members:
            continue
        parts += [_heading(anchor, text(heading)), f"<p>{html.escape(text(about))}</p>", '<ul class="gallery">']
        for theme in members:
            href = _rel(theme_out(code, theme.name), here)
            svg = inline_svg(shots[code, theme.name, SCENES[0][0]], text(CAPTIONS[2], theme=theme.name))
            parts.append(f'<li class="card"><a class="card-title" href="{href}" dir="ltr">{html.escape(theme.name)}</a>\n'
                         f'<a class="card-shot" href="{href}" tabindex="-1">{svg}</a>'
                         f"<p>{_described(text, theme)}</p></li>")
        parts.append("</ul>")
    return "\n".join(parts) + "\n"


def theme_title(code: str, theme: Theme) -> str:
    """The title of *theme*'s page in *code*'s language: "Theme: nord"."""
    return Text(code)(CAPTIONS[4], theme=theme.name)


def theme_body(code: str, theme: Theme, shots: dict[tuple[str, str, str], Path],
               inline_svg: Callable[[Path, str], str], gallery_title: str) -> str:
    """*code*'s page of *theme*: what it is, how to start with it, and each scene in it."""
    text = Text(code)
    here = theme_out(code, theme.name)
    parts = [f"<p><strong>{_described(text, theme)}</strong></p>"]
    parts += [f"<p>{html.escape(text(note))}</p>" for note in theme.notes]
    parts.append(f'<pre class="code" dir="ltr"><code>nav --theme {html.escape(theme.name)}</code></pre>')
    for scene, caption in SCENES:
        parts.append(_heading(scene, text(caption)))
        alt = text(CAPTIONS[3], caption=text(caption), theme=theme.name)
        parts.append(f'<figure class="scene">{inline_svg(shots[code, theme.name, scene], alt)}</figure>')
    parts.append(f'<p><a href="{_rel(gallery_out(code), here)}">{html.escape(text(CAPTIONS[5]))}</a></p>')
    return "\n".join(parts) + "\n"


# -- the command line -----------------------------------------------------------------------------------------

def main(argv: list[str]) -> int:
    """``missing CODE...``: print what each catalogue lacks as TOML to fill in; ``check [CODE...]``:
    exit 1 on any gap (every catalogue by default)."""
    if argv[:1] == ["missing"] and len(argv) > 1:
        for code in argv[1:]:
            strings = catalogue(code)
            print(f"# {code}")
            for key in keys():
                if not strings.get(key):
                    print(f"{json.dumps(key, ensure_ascii=False)} = {json.dumps(key, ensure_ascii=False)}")
        return 0
    if argv[:1] == ["check"]:
        codes = argv[1:] or sorted(path.stem for path in LOCALES.glob("*.toml"))
        found = problems(codes)
        for problem in found:
            print(problem, file=sys.stderr)
        return 1 if found else 0
    print(main.__doc__, file=sys.stderr)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
