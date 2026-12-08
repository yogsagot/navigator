<!-- source: e62469c39342 -->
# כתיבת תוסף

תוסף הוא חבילת Python עם `plugin.toml`, הנטענת כש-Navigator מופעל. דף זה בונה תוסף מאפס ועד פקודה בדוקה; [PLUGINS.md](../../../PLUGINS.md) הוא התיעוד המלא של מה שתוסף יכול לרשום, ו-[`examples/plugins/protect`](../../../examples/plugins/protect/navigator_plugin_protect/__init__.py) ו-[`plugins/git`](../../../plugins/git/README.md) הם תוספים עובדים.

## מתחילים מהשלד

```sh
nav plugin new hello --name "Hello"     # writes ./navigator-plugin-hello, builds its markup
nav --plugin-dev navigator-plugin-hello # Navigator with it loaded from there
nav plugin check navigator-plugin-hello # what would keep it out of Navigator or the plugin index
```

מתוך עותק של המאגר, `nav` הוא `./venv/bin/python -m navigator`. הפרויקט שהפקודה כותבת:

```
navigator-plugin-hello/
  pyproject.toml                 # builds the wheel; the navigator.plugins entry point
  navigator_plugin_hello/
    plugin.toml                  # what the plugin is
    __init__.py                  # the Plugin subclass plugin.toml names
    hello_dialog/                # a .nml component with its generated halves
    locales/                     # translations
    docs/en/README.md            # its F1 page
  tests/test_plugin.py
```

## `plugin.toml`

Navigator קורא אותו בלי לייבא את התוסף, כך שתוסף מושבת או לא תואם לעולם אינו רץ.

```toml
id = "hello"                     # lower-case letters and digits: owns every name plugin_hello*
name = "Hello"
version = "0.1.0"
api = 1                          # navigator.plugin.API_VERSION it was written for
entry = "navigator_plugin_hello:HelloPlugin"
description = "Says hello"
license = "MIT"

[data]                           # what `nav plugin remove --purge` deletes
settings = true
tables = false
keybindings = false
```

## מחלקת התוסף

`entry` מציין תת-מחלקה של [`Plugin`](../../reference/navigator/plugin.md#plugin). שלוש המתודות כולן אופציונליות:

- `register()` רצה בהפעלה, לפני כל מסך: הרשמה ל-hooks, רישום פקודות וסוגי חלונות.
- `start(app)` רצה ברגע ששולחן העבודה מצויר: הוספת פריטי תפריט ומקשים.
- `stop(app)` רצה ביציאה.

כל מה שנעשה דרך `self.host` (מופע של [`Host`](../../reference/navigator/lib/plugins/README.md#host)) מבוטל כשהתוסף נעצר או נכשל, כך של-`stop` כמעט אף פעם אין עבודה.

תוסף עם הגדרה, פקודה על פריט תפריט ועל מקש, ו-hook שמסרב למחיקה:

```python
from __future__ import annotations

from typing import Any, cast

from navkit.commands import Command
from navkit.i18n import tr

from navigator.plugin import Plugin
from navigator.settings import SETTINGS, Section, Setting


class HelloData(Section):
    """[plugin_hello] in navigator.ini."""

    name = "plugin_hello"
    title = "Hello"

    greeting: str = Setting("Hello from a plugin", doc="What the Hello box says")
    keep_mask: str = Setting("*.keep", doc="Names F8 refuses to erase")


def settings() -> HelloData:
    return cast(HelloData, getattr(SETTINGS, HelloData.name))


class ShowHello(Command):
    """Utilities > Hello: its title is what the command palette lists."""

    title = "Hello"


async def show_hello(app: Any, command: ShowHello) -> None:
    """Runs on the loop: start the dialog, never wait for it here."""
    from navml.widgets.dialog.dialog import Dialog

    app.shell.spawn(Dialog(title=tr("Hello"), prompt=settings().greeting, buttons="ok").execute(app))


def refuse_kept(call: Any) -> None:
    """file.erase, before: a match refuses the whole erase, and Navigator shows the reason."""
    import fnmatch

    kept = [source.name for source in call["sources"] if fnmatch.fnmatch(source.name, settings().keep_mask)]
    if kept:
        call.veto(tr("Kept: {names}").format(names=", ".join(kept)))


class HelloPlugin(Plugin):
    sections = (HelloData,)             # registered for it before register()

    def register(self) -> None:
        self.host.register_command(ShowHello, show_hello)
        self.host.on("file.erase", refuse_kept, phase="before")

    async def start(self, app: Any) -> None:
        self.host.add_menu_item(app.shell.menu.utilities, tr("~H~ello..."), ShowHello)
        self.host.register_keys(type(app), {"ctrl+shift+h": ShowHello})
```

הערות:

- `register_command` מיועד לפקודה שאף ווידג'ט אינו מטפל בה; המטפל הוא `async def handler(app, command)`. העבירו `refusal=lambda app, command: "..."` כדי להציג אותה באפור עם סיבה.
- `register_keys` ממלא רק מקשים פנויים, וההקצאות של המשתמש עצמו גוברות. הקצו על `type(app)` למקש שעובד בכל מקום, או על מחלקת ווידג'ט (`Manager`, `FileEditor`) למקש שעובד שם.
- כל שם שהתוסף מחזיק מתחיל ב-`plugin_<id>`: מקטעי הגדרות, טבלאות, גיליונות סגנונות, סוגי חלונות.
- השתמשו ב-`navkit.i18n.tr` לכל כיתוב וצרפו קטלוגים ב-`locales/`.
- ה-hooks, המטענים שלהם ואילו מהם אפשר להטיל עליהם וטו מפורטים ב-[PLUGINS.md](../../../PLUGINS.md#hooks-watch-or-refuse-what-happens).

הכללים שכל מטפל שומר עליהם הם אלה של Navigator עצמו: מטפלי `async def`, שום גישה לדיסק או לרשת בלולאה (`asyncio.to_thread`), ותיבת דו-שיח שמופעלת ב-`spawn` ולא ממתינים לה.

## סימון

תוסף יכול להכיל רכיבי `.nml` (ה-`hello_dialog/` של השלד). Navigator לעולם אינו מהדר סימון כשהוא טוען תוסף, ולכן החצאים שנוצרו אוטומטית מצורפים אליו:

```sh
cd navigator-plugin-hello
python -m navml build navigator_plugin_hello          # after editing any .nml
python -m navml build --check navigator_plugin_hello  # what nav plugin check runs
```

## טעינתו

```sh
nav --plugin-dev navigator-plugin-hello   # this session only; repeatable
nav --no-plugins                          # none at all
```

מקומות נוספים ש-Navigator מחפש בהם: `plugins/` לצד `navigator.ini` (תיקייה לכל חבילת תוסף), התוספים ש-`nav plugin install` הניח ב-`~/.local/share/navigator/plugins/`, וחבילות מותקנות עם נקודת כניסה `navigator.plugins`. תוסף שנכשל בייבוא או זורק חריגה מושאר בחוץ, עם השגיאה ב-`errors.log` והודעה קופצת; הוא לעולם אינו עוצר את Navigator.

## `nav plugin check`

הריצו אותה לפני כל שחרור; גם ה-CI צריך לעשות זאת.

```sh
nav plugin check navigator-plugin-hello            # manifest, entry point, generated markup, catalogues, a real load
nav plugin check --no-load navigator-plugin-hello  # without importing it
```

כל בעיה היא שורה, *error* למה שמונע מהתוסף להיטען או להופיע ברשימה, *warning* לכל השאר; מצב היציאה הוא 1 כשיש error.

## הבדיקה שלו

[`navigator.testing`](../../reference/navigator/testing.md) אינו זקוק ל-pytest. [`Sandbox`](../../reference/navigator/testing.md#sandbox) מעביר כל תיקיית XDG, את ההגדרות, את מסד הנתונים ואת ה-hooks למצב זמני שנזרק בסוף, ו-[`plugin_app()`](../../reference/navigator/testing.md#plugin_app) בונה Navigator על מסוף מדומה, עם התוסף טעון על ידי הטוען האמיתי. `run_app` מפעיל את התוסף ועוצר אותו בסוף.

```python
from pathlib import Path

from navkit.events import KeyEvent
from navigator.testing import Sandbox, Until, plugin_app, run_app

PACKAGE = Path(__file__).resolve().parent.parent / "navigator_plugin_hello"


def started(app) -> bool:
    return app.plugins.get("hello").state == "started"


def test_the_key_opens_the_box(tmp_path):
    with Sandbox(tmp_path):
        app = plugin_app(PACKAGE)
        seen = {}
        run_app(app, [
            Until(started),
            KeyEvent("h", ctrl=True, shift=True),
            Until(lambda a: a.modal is not None),
            lambda a: seen.update(prompt=str(a.modal.prompt)),
            KeyEvent("escape"),
        ])
        assert seen["prompt"] == "Hello from a plugin"
        assert app.plugins.get("hello").state == "stopped"
```

אותו דבר, מורץ מול התוסף לדוגמה: F8 על קובץ מוגן נדחה, והקובץ נשאר.

<!-- test -->
```python
from pathlib import Path

import navigator
from navkit.events import KeyEvent
from navigator.testing import Sandbox, Until, plugin_app, run_app

PACKAGE = Path(navigator.__file__).parent.parent / "examples/plugins/protect/navigator_plugin_protect"
files = Path("files").resolve()
files.mkdir()
(files / "notes.keep").write_text("keep me")


def started(app) -> bool:
    return app.plugins.get("protect").state == "started"


with Sandbox(Path("home").resolve()):
    app = plugin_app(PACKAGE, directory=files)
    toasts = []
    run_app(app, [
        Until(started),
        lambda a: setattr(a.shell, "toast", lambda text, **kw: toasts.append(text)),
        Until(lambda a: a.manager.left.items),
        KeyEvent("end"),                        # the cursor on notes.keep
        KeyEvent("f8"),
        Until(lambda a: a.modal is not None),   # the Delete box
        KeyEvent("enter"),
        Until(lambda a: toasts),
    ])

assert (files / "notes.keep").exists()
assert toasts == ["Protected: notes.keep"]
assert app.plugins.get("protect").state == "stopped"
```

הדף [בדיקות](16-testing.md) עוסק ב-`run_app`, ב-`Until` ובשאר ההמתנות.

## פרסום

בנו את ה-wheel (`python -m build`), פרסמו אותו ב-PyPI או בשחרור של GitHub, ופתחו pull request שמוסיף את `plugin-index/entries/<id>.toml`; אז `nav plugin install <id>` מוצא אותו. השלבים מפורטים ב-[PLUGINS.md](../../../PLUGINS.md#publishing-a-plugin).
