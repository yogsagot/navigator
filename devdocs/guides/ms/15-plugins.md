<!-- source: e62469c39342 -->
# Menulis pemalam

Pemalam ialah pakej Python dengan `plugin.toml`, dimuatkan semasa Navigator bermula. Halaman ini membinanya daripada
kosong hingga menjadi arahan yang diuji; [PLUGINS.md](../../../PLUGINS.md) ialah rujukan penuh tentang apa yang boleh
didaftarkan oleh pemalam, dan
[`examples/plugins/protect`](../../../examples/plugins/protect/navigator_plugin_protect/__init__.py) serta
[`plugins/git`](../../../plugins/git/README.md) ialah contoh yang berfungsi.

## Bermula daripada rangka

```sh
nav plugin new hello --name "Hello"     # writes ./navigator-plugin-hello, builds its markup
nav --plugin-dev navigator-plugin-hello # Navigator with it loaded from there
nav plugin check navigator-plugin-hello # what would keep it out of Navigator or the plugin index
```

Daripada salinan repositori (checkout), `nav` ialah `./venv/bin/python -m navigator`. Projek yang ditulisnya:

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

Navigator membacanya tanpa mengimport pemalam, jadi pemalam yang dinyahdayakan atau tidak serasi tidak pernah
dijalankan.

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

## Kelas pemalam

`entry` menamakan subkelas [`Plugin`](../../reference/navigator/plugin.md#plugin). Ketiga-tiga kaedah adalah pilihan:

- `register()` dijalankan semasa permulaan, sebelum sebarang skrin: melanggan cangkuk, mendaftarkan arahan dan jenis
  tetingkap.
- `start(app)` dijalankan sebaik sahaja desktop dilukis: menambah item menu dan kekunci.
- `stop(app)` dijalankan semasa keluar.

Segala yang dilakukan melalui `self.host` (sebuah [`Host`](../../reference/navigator/lib/plugins/README.md#host))
dibatalkan apabila pemalam berhenti atau gagal, jadi `stop` jarang mempunyai kerja untuk dilakukan.

Pemalam dengan satu tetapan, satu arahan pada item menu dan kekunci, dan satu cangkuk yang menolak pemadaman:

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

Catatan:

- `register_command` adalah untuk arahan yang tidak dikendalikan oleh mana-mana widget; pengendalinya ialah
  `async def handler(app, command)`. Hantar `refusal=lambda app, command: "..."` untuk mengelabukannya beserta sebab.
- `register_keys` hanya mengisi kekunci yang bebas, dan kekunci pintas pengguna sendiri menang. Ikat pada `type(app)`
  untuk kekunci yang berfungsi di mana-mana, atau pada kelas widget (`Manager`, `FileEditor`) untuk kekunci yang
  berfungsi di situ.
- Setiap nama yang dimiliki pemalam bermula dengan `plugin_<id>`: bahagian tetapan, jadual, helaian gaya, jenis
  tetingkap.
- Gunakan `navkit.i18n.tr` untuk setiap kapsyen dan sertakan katalog dalam `locales/`.
- Cangkuk, muatannya dan yang mana boleh diveto disenaraikan dalam
  [PLUGINS.md](../../../PLUGINS.md#hooks-watch-or-refuse-what-happens).

Peraturan yang dipatuhi oleh setiap pengendali ialah peraturan Navigator sendiri: pengendali `async def`, tiada cakera
atau rangkaian pada gelung (`asyncio.to_thread`), kotak dialog dimulakan dengan `spawn` dan bukannya ditunggu (await).

## Penanda

Pemalam boleh mengandungi komponen `.nml` (`hello_dialog/` dalam rangka). Navigator tidak pernah mengompil penanda
semasa memuatkan pemalam, jadi separuh yang dijana disertakan bersamanya:

```sh
cd navigator-plugin-hello
python -m navml build navigator_plugin_hello          # after editing any .nml
python -m navml build --check navigator_plugin_hello  # what nav plugin check runs
```

## Memuatkannya

```sh
nav --plugin-dev navigator-plugin-hello   # this session only; repeatable
nav --no-plugins                          # none at all
```

Tempat lain yang dicari oleh Navigator: `plugins/` di sebelah `navigator.ini` (satu direktori bagi setiap pakej
pemalam), pemalam yang dipasang oleh `nav plugin install` dalam `~/.local/share/navigator/plugins/`, dan pakej yang
dipasang dengan titik masuk `navigator.plugins`. Pemalam yang gagal diimport atau membangkitkan ralat ditinggalkan,
dengan ralatnya dalam `errors.log` dan satu toast; ia tidak pernah menghentikan Navigator.

## `nav plugin check`

Jalankannya sebelum setiap keluaran; CI juga patut berbuat demikian.

```sh
nav plugin check navigator-plugin-hello            # manifest, entry point, generated markup, catalogues, a real load
nav plugin check --no-load navigator-plugin-hello  # without importing it
```

Setiap masalah ialah satu baris, *error* untuk apa yang menghalang pemalam daripada dimuatkan atau disenaraikan,
*warning* untuk yang selebihnya; status keluar ialah 1 jika ada ralat.

## Mengujinya

[`navigator.testing`](../../reference/navigator/testing.md) tidak memerlukan pytest.
[`Sandbox`](../../reference/navigator/testing.md#sandbox) meletakkan setiap direktori XDG, tetapan, pangkalan data dan
cangkuk dalam keadaan pakai buang, dan [`plugin_app()`](../../reference/navigator/testing.md#plugin_app) membina
Navigator pada terminal palsu dengan pemalam dimuatkan oleh pemuat sebenar. `run_app` memulakan pemalam dan
menghentikannya pada akhirnya.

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

Perkara yang sama, dijalankan terhadap pemalam contoh: F8 pada fail yang dilindungi ditolak, dan fail itu kekal.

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

[Pengujian](16-testing.md) merangkumi `run_app`, `Until` dan cara menunggu yang lain.

## Menerbitkan

Bina wheel (`python -m build`), terbitkannya di PyPI atau pada keluaran GitHub, dan buka pull request yang menambah
`plugin-index/entries/<id>.toml`; selepas itu `nav plugin install <id>` menemuinya. Langkah-langkahnya ada dalam
[PLUGINS.md](../../../PLUGINS.md#publishing-a-plugin).
