<!-- source: e62469c39342 -->
# Plagin yazmaq

Plagin `plugin.toml` faylı olan Python paketidir və Navigator işə düşəndə yüklənir. Bu səhifə sıfırdan başlayıb test olunmuş əmrə qədər bir plagin qurur; [PLUGINS.md](../../../PLUGINS.md) plaginin qeydiyyatdan keçirə biləcəyi hər şeyin tam arayışıdır, [`examples/plugins/protect`](../../../examples/plugins/protect/navigator_plugin_protect/__init__.py) və [`plugins/git`](../../../plugins/git/README.md) isə işləyən plaginlərdir.

## Skeletdən başlayın

```sh
nav plugin new hello --name "Hello"     # writes ./navigator-plugin-hello, builds its markup
nav --plugin-dev navigator-plugin-hello # Navigator with it loaded from there
nav plugin check navigator-plugin-hello # what would keep it out of Navigator or the plugin index
```

Repozitorinin nüsxəsində (checkout) `nav` `./venv/bin/python -m navigator` deməkdir. Onun yazdığı layihə:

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

Navigator onu plagini idxal etmədən oxuyur, ona görə söndürülmüş və ya uyğunsuz plagin heç vaxt işə düşmür.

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

## Plagin sinfi

`entry` bir [`Plugin`](../../reference/navigator/plugin.md#plugin) alt sinfini göstərir. Hər üç metod könüllüdür:

- `register()` başlanğıcda, hər hansı ekrandan əvvəl işləyir: qarmaqlara abunə olun, əmrləri və pəncərə növlərini qeydiyyatdan keçirin.
- `start(app)` masaüstü çəkildikdən sonra işləyir: menyu bəndləri və düymələr əlavə edin.
- `stop(app)` çıxış zamanı işləyir.

`self.host` (bir [`Host`](../../reference/navigator/lib/plugins/README.md#host)) vasitəsilə edilən hər şey plagin dayananda və ya uğursuz olanda geri alınır, ona görə `stop` metodunun nadir hallarda işi olur.

Parametri, menyu bəndində və düymədə əmri, silməni rədd edən qarmağı olan plagin:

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

Qeydlər:

- `register_command` heç bir vidcetin emal etmədiyi əmr üçündür; emaledici `async def handler(app, command)` formasındadır. Əmri səbəblə boz göstərmək üçün `refusal=lambda app, command: "..."` ötürün.
- `register_keys` yalnız boş düymələri doldurur və istifadəçinin öz təyinatları üstün gəlir. Hər yerdə işləyən düymə üçün `type(app)` üzərində, yalnız müəyyən yerdə işləyən düymə üçün isə vidcet sinfi (`Manager`, `FileEditor`) üzərində təyin edin.
- Plaginin sahib olduğu hər ad `plugin_<id>` ilə başlayır: parametr bölmələri, cədvəllər, üslub cədvəlləri, pəncərə növləri.
- Hər başlıq üçün `navkit.i18n.tr` işlədin və kataloqları `locales/` içində plaginlə birlikdə paylayın.
- Qarmaqlar, onların göndərdiyi verilənlər (payload) və hansılarının veto oluna biləcəyi [PLUGINS.md](../../../PLUGINS.md#hooks-watch-or-refuse-what-happens) faylında sadalanıb.

Hər emaledicinin riayət etdiyi qaydalar Navigator-un öz qaydalarıdır: `async def` emaledicilər, dövrdə disk və ya şəbəkə əməliyyatı yoxdur (`asyncio.to_thread`), dialoq gözlənilmir, `spawn` ilə başladılır.

## Nişanlama

Plagində `.nml` komponentləri ola bilər (skeletin `hello_dialog/` qovluğu). Navigator plagini yükləyəndə heç vaxt nişanlamanı kompilyasiya etmir, ona görə generasiya olunmuş yarılar plaginlə birlikdə paylanır:

```sh
cd navigator-plugin-hello
python -m navml build navigator_plugin_hello          # after editing any .nml
python -m navml build --check navigator_plugin_hello  # what nav plugin check runs
```

## Onun yüklənməsi

```sh
nav --plugin-dev navigator-plugin-hello   # this session only; repeatable
nav --no-plugins                          # none at all
```

Navigator-un baxdığı başqa yerlər: `navigator.ini` yanındakı `plugins/` (hər plagin paketi üçün bir qovluq), `nav plugin install` əmrinin `~/.local/share/navigator/plugins/` qovluğuna qoyduğu plaginlər və `navigator.plugins` giriş nöqtəsi (entry point) olan quraşdırılmış paketlər. İdxal oluna bilməyən və ya istisna atan plagin kənarda qalır, xəta `errors.log` faylına yazılır və bildiriş göstərilir; o, Navigator-u heç vaxt dayandırmır.

## `nav plugin check`

Onu hər buraxılışdan əvvəl işə salın; CI də işə salmalıdır.

```sh
nav plugin check navigator-plugin-hello            # manifest, entry point, generated markup, catalogues, a real load
nav plugin check --no-load navigator-plugin-hello  # without importing it
```

Hər problem bir sətirdir: plaginin yüklənməsinə və ya siyahıda göstərilməsinə mane olan problem *error*, qalanları *warning* olur; xəta olduqda çıxış statusu 1-dir.

## Onun test edilməsi

[`navigator.testing`](../../reference/navigator/testing.md) pytest tələb etmir. [`Sandbox`](../../reference/navigator/testing.md#sandbox) hər XDG qovluğunu, parametrləri, verilənlər bazasını və qarmaqları atılacaq müvəqqəti vəziyyətə keçirir, [`plugin_app()`](../../reference/navigator/testing.md#plugin_app) isə saxta terminalda, plagini həqiqi yükləyici ilə yüklənmiş bir Navigator qurur. `run_app` plagini işə salır və sonda dayandırır.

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

Eyni şey nümunə plaginlə: qorunan fayl üzərində F8 rədd edilir və fayl yerində qalır.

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

[Testləşdirmə](16-testing.md) `run_app`, `Until` və digər gözləmələri əhatə edir.

## Dərc etmək

Wheel faylını qurun (`python -m build`), onu PyPI-da və ya GitHub buraxılışında dərc edin və `plugin-index/entries/<id>.toml` faylını əlavə edən pull request açın; bundan sonra `nav plugin install <id>` onu tapır. Addımlar [PLUGINS.md](../../../PLUGINS.md#publishing-a-plugin) faylındadır.
