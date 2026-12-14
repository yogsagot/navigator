#!/usr/bin/env python3
"""Paint the widget showroom's pictures from the pages' own examples.

Run it from the repository root::

    ./venv/bin/python tools/widget_shots.py [--check] [--only NAME]

Every page of the showroom, ``devdocs/guides/en/widgets/NAME.md``, has one
Python block marked ``<!-- shot: WIDTHxHEIGHT -->`` on the line above it.
The block defines ``example()``, which builds the widget the page is about;
this runs it, shows what it answers in a bare navkit
:class:`~navkit.application.Application` of that size, styled as Navigator
styles it (its default theme), and writes the screen as
``devdocs/guides/en/widgets/shots/NAME.svg`` (:func:`screenshot.as_svg`):

- a :class:`~navml.widgets.dialog.modal.Modal` -- a ``Dialog`` -- is
  executed over DOS Navigator's desktop pattern and the picture is cropped to
  it and its shadow;
- a :class:`~navml.widgets.window.Window` is opened on a
  :class:`~navml.widgets.desktop.Desktop` over that pattern, and anything
  else placed on the screen itself; the picture is the whole screen.

What a picture needs beyond building the widget -- a menu pulled down, a list
dropped, a toast shown -- is a stage of its own in ``tools/widget_stages/NAME.py``
(:data:`STAGES`), so the page's code stays what a reader would write.

``--check`` writes nothing and exits 1 when a picture is missing or stale
(``tests/test_widget_shots.py`` runs it); ``--only NAME`` paints one page's.
This is an asset pipeline, like ``tools/screenshot.py``, whose terminal, crop
and SVG writer it uses: nothing under ``navigator/`` imports it.
"""

from __future__ import annotations

import argparse
import asyncio
import re
import sys
from collections.abc import Awaitable, Callable
from dataclasses import replace
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "tools"))

import screenshot  # noqa: E402
from navkit.capabilities import FULL, VGA_PALETTE  # noqa: E402
from navkit.glyphs import GLYPHS_UNICODE  # noqa: E402
from navkit.screen import ScreenBuffer, Surface  # noqa: E402
from navkit.style import BLUE, LIGHT_GRAY, Style  # noqa: E402
from navkit.widget import Widget  # noqa: E402

PAGES = ROOT / "devdocs" / "guides" / "en" / "widgets"
SHOTS = PAGES / "shots"

#: The marker and the Python block under it: the page's picture.
SHOT = re.compile(r"^<!-- shot: (\d+)x(\d+) -->\n```python\n(.*?)^```", re.M | re.S)

#: DOS Navigator's desktop: ``░`` in blue on light grey, what its windows stand on.
BACKDROP = Style(fg=BLUE, bg=LIGHT_GRAY)


class Backdrop(Widget):
    """The screen behind the example: DOS Navigator's desktop pattern."""

    def render(self, surface: Surface) -> None:
        """Fill the whole widget with the pattern."""
        surface.fill(0, 0, self.width, self.height, "░", BACKDROP)


def shot_of(page: Path) -> tuple[int, int, str] | None:
    """*page*'s picture: the size its marker names and the code under it, or None for a page without one."""
    found = SHOT.search(page.read_text(encoding="utf-8"))
    if found is None:
        return None
    return int(found.group(1)), int(found.group(2)), found.group(3)


def example_of(page: Path, code: str) -> Widget:
    """Run *code*, *page*'s marked block, in a namespace of its own and answer what its ``example()`` builds."""
    namespace: dict[str, Any] = {"__name__": f"widget_page_{page.stem.replace('-', '_')}"}
    exec(compile(code, str(page), "exec"), namespace)  # noqa: S102 -- the repository's own pages
    widget = namespace["example"]()
    if not isinstance(widget, Widget):
        raise TypeError(f"{page.name}: example() answered {type(widget).__name__}, not a widget")
    return widget


# -- what a picture needs beyond building the widget -------------------------------------------------------------

#: One module a page that needs it, ``tools/widget_stages/NAME.py``: its ``async def stage(app, widget)`` is
#: called once the widget is up and answers what to crop to (a widget, an ``(x, y, width, height)`` rectangle) or
#: None for the rule's default -- a menu pulled down, a list dropped, a toast shown.
STAGES = Path(__file__).resolve().parent / "widget_stages"


def stage_of(page: Path) -> Callable[[Any, Widget], Awaitable[Any]] | None:
    """*page*'s stage from :data:`STAGES`, or None when its picture needs none."""
    path = STAGES / f"{page.stem}.py"
    if not path.is_file():
        return None
    namespace: dict[str, Any] = {"__name__": f"widget_stage_{page.stem.replace('-', '_')}"}
    exec(compile(path.read_text(encoding="utf-8"), str(path), "exec"), namespace)  # noqa: S102
    return namespace["stage"]


# -- painting -----------------------------------------------------------------------------------------------------

def paint(page: Path) -> ScreenBuffer | None:
    """*page*'s picture, painted from its marked block; None for a page without one."""
    found = shot_of(page)
    if found is None:
        return None
    width, height, code = found
    from navigator.lib.appearance.scheme import load_scheme
    from navkit.application import Application
    from navkit.database import DATABASE
    from navml.widgets.desktop import Desktop
    from navml.widgets.dialog.modal import Modal

    DATABASE.open()  # an empty one: a history or a field's past lines are nobody's
    # The library's own date form: a Navigator built earlier in the process (a test) puts its country's on
    # the class, and the picture would follow whatever ran before it.
    from navml.widgets.dialog.file_list.file_list import FileInfoPane
    FileInfoPane.stamp = staticmethod(FileInfoPane.dn_stamp)
    screenshot._pin_today()
    info = replace(FULL, palette=VGA_PALETTE, glyphs=GLYPHS_UNICODE)

    async def main() -> ScreenBuffer:
        root = Backdrop()
        desktop = Desktop(parent=root)
        app = Application(root, terminal=screenshot.HeadlessTerminal(width, height, info),
                          stylesheet=load_scheme())
        desktop.width, desktop.height = width, height
        task = asyncio.create_task(app.run_async())
        await asyncio.sleep(0.15)
        widget = example_of(page, code)
        keep: Any = None
        if isinstance(widget, Modal):
            # A Dialog runs to its answer; a bare Modal has no execute() and is only overlaid.
            if hasattr(widget, "execute"):
                asyncio.create_task(widget.execute(app))
            else:
                app.overlay(widget)
            keep = widget
        else:
            from navml.widgets.window import Window

            # A window lives on the desktop; anything else on the screen itself.
            (desktop if isinstance(widget, Window) else root).add(widget)
            if hasattr(widget, "focus") and getattr(widget, "can_focus", False):
                widget.focus()
        await asyncio.sleep(0.15)
        staged = stage_of(page)
        if staged is not None:
            keep = await staged(app, widget) or keep
            await asyncio.sleep(0.15)
        buffer = ScreenBuffer(width, height)
        root.render_tree(buffer)
        if keep is not None:
            buffer = screenshot.cropped(buffer, keep)
        app.exit()
        await task
        return buffer

    return asyncio.run(asyncio.wait_for(main(), 20))


def outputs(only: str | None = None) -> dict[Path, str]:
    """Every picture the pages ask for, by the path it is written to: *only*'s alone if named."""
    found: dict[Path, str] = {}
    for page in sorted(PAGES.glob("*.md")):
        if only not in (None, page.stem):
            continue
        buffer = paint(page)
        if buffer is not None:
            info = replace(FULL, palette=VGA_PALETTE, glyphs=GLYPHS_UNICODE)
            found[SHOTS / f"{page.stem}.svg"] = screenshot.as_svg(buffer, info)
    return found


def main(argv: list[str] | None = None) -> int:
    """Paint the pictures and write those that changed, or with ``--check`` return 1 when any is stale."""
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--check", action="store_true", help="write nothing; exit 1 if any picture would change")
    parser.add_argument("--only", metavar="NAME", help="paint this page's picture alone (its file name, no .md)")
    args = parser.parse_args(argv)
    found = outputs(args.only)
    stale = [path for path, text in found.items()
             if not path.exists() or path.read_text(encoding="utf-8") != text]
    if args.check:
        for path in stale:
            print(f"{path.relative_to(ROOT)} is out of date", file=sys.stderr)
        return 1 if stale else 0
    for path in stale:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(found[path], encoding="utf-8")
        print(f"wrote {path.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
