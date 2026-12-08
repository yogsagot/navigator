<!-- source: e62469c39342 -->
# Menulis plugin

Plugin adalah paket Python dengan sebuah `plugin.toml`, yang dimuat saat Navigator dimulai. Halaman ini membangun
satu plugin dari nol sampai menjadi perintah yang teruji; [PLUGINS.md](../../../PLUGINS.md) adalah referensi lengkap
tentang apa saja yang dapat didaftarkan plugin, dan
[`examples/plugins/protect`](../../../examples/plugins/protect/navigator_plugin_protect/__init__.py) serta
[`plugins/git`](../../../plugins/git/README.md) adalah plugin yang berfungsi.

## Mulai dari kerangka

```sh
nav plugin new hello --name "Hello"     # writes ./navigator-plugin-hello, builds its markup
nav --plugin-dev navigator-plugin-hello # Navigator with it loaded from there
nav plugin check navigator-plugin-hello # what would keep it out of Navigator or the plugin index
```

Dari checkout repositori, `nav` adalah `./venv/bin/python -m navigator`. Proyek yang ditulisnya:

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

Navigator membacanya tanpa mengimpor plugin, sehingga plugin yang dinonaktifkan atau tidak kompatibel tidak pernah
berjalan.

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

## Kelas plugin

`entry` menamai sebuah subkelas [`Plugin`](../../reference/navigator/plugin.md#plugin). Ketiga metodenya opsional:

- `register()` berjalan saat mulai, sebelum layar apa pun: berlangganan hook, mendaftarkan perintah dan jenis
  jendela.
- `start(app)` berjalan setelah desktop digambar: menambahkan butir menu dan tombol.
- `stop(app)` berjalan saat keluar.

Segala yang dilakukan melalui `self.host` (sebuah [`Host`](../../reference/navigator/lib/plugins/README.md#host))
dibatalkan saat plugin berhenti atau gagal, sehingga `stop` jarang punya pekerjaan.

Plugin dengan sebuah pengaturan, sebuah perintah pada butir menu dan tombol, serta hook yang menolak penghapusan:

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

- `register_command` untuk perintah yang tidak ditangani widget mana pun; handler-nya adalah
  `async def handler(app, command)`. Berikan `refusal=lambda app, command: "..."` untuk menampilkannya kelabu beserta
  alasannya.
- `register_keys` hanya mengisi tombol yang masih bebas, dan tombol pintas milik pengguna sendiri yang menang. Ikat
  pada `type(app)` untuk tombol yang berfungsi di mana saja, atau pada kelas widget (`Manager`, `FileEditor`) untuk
  tombol yang berfungsi di sana.
- Setiap nama yang dimiliki plugin diawali `plugin_<id>`: bagian pengaturan, tabel, stylesheet, jenis jendela.
- Gunakan `navkit.i18n.tr` untuk setiap keterangan dan sertakan katalog di `locales/`.
- Hook, payload-nya, dan mana yang dapat diveto tercantum di [PLUGINS.md](../../../PLUGINS.md#hooks-watch-or-refuse-what-happens).

Aturan yang dipegang setiap handler adalah aturan Navigator sendiri: handler `async def`, tidak ada akses disk atau
jaringan di loop (`asyncio.to_thread`), kotak dialog dimulai dengan `spawn` alih-alih ditunggu (await).

## Markup

Plugin boleh memuat komponen `.nml` (`hello_dialog/` pada kerangka). Navigator tidak pernah mengompilasi markup saat
memuat plugin, jadi bagian hasil generator ikut dikirim bersamanya:

```sh
cd navigator-plugin-hello
python -m navml build navigator_plugin_hello          # after editing any .nml
python -m navml build --check navigator_plugin_hello  # what nav plugin check runs
```

## Memuatnya

```sh
nav --plugin-dev navigator-plugin-hello   # this session only; repeatable
nav --no-plugins                          # none at all
```

Tempat lain yang diperiksa Navigator: `plugins/` di samping `navigator.ini` (satu direktori per paket plugin), plugin
yang dipasang `nav plugin install` di `~/.local/share/navigator/plugins/`, dan paket terpasang yang memiliki entry
point `navigator.plugins`. Plugin yang gagal diimpor atau memunculkan eksepsi ditinggalkan, dengan galatnya di
`errors.log` dan sebuah toast; plugin tidak pernah menghentikan Navigator.

## `nav plugin check`

Jalankan sebelum setiap rilis; CI sebaiknya juga.

```sh
nav plugin check navigator-plugin-hello            # manifest, entry point, generated markup, catalogues, a real load
nav plugin check --no-load navigator-plugin-hello  # without importing it
```

Setiap masalah adalah satu baris, *error* untuk yang menghalangi plugin dimuat atau dicantumkan, *warning* untuk
selebihnya; status keluarnya 1 bila ada error.

## Mengujinya

[`navigator.testing`](../../reference/navigator/testing.md) tidak memerlukan pytest.
[`Sandbox`](../../reference/navigator/testing.md#sandbox) menaruh setiap direktori XDG, pengaturan, basis data, dan
hook dalam keadaan sekali pakai, dan [`plugin_app()`](../../reference/navigator/testing.md#plugin_app) membangun
Navigator pada terminal tiruan dengan plugin yang dimuat oleh pemuat yang sebenarnya. `run_app` memulai plugin dan
menghentikannya di akhir.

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

Hal yang sama, dijalankan terhadap plugin contoh: F8 pada berkas yang dilindungi ditolak, dan berkasnya tetap ada.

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

[Pengujian](16-testing.md) membahas `run_app`, `Until`, dan cara menunggu lainnya.

## Menerbitkan

Bangun wheel (`python -m build`), terbitkan di PyPI atau di rilis GitHub, lalu buka pull request yang menambahkan
`plugin-index/entries/<id>.toml`; setelah itu `nav plugin install <id>` menemukannya. Langkah-langkahnya ada di
[PLUGINS.md](../../../PLUGINS.md#publishing-a-plugin).
