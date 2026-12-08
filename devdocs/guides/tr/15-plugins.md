<!-- source: e62469c39342 -->
# Eklenti yazmak

Eklenti, Navigator başlarken yüklenen ve bir `plugin.toml` dosyası olan bir Python paketidir. Bu sayfa sıfırdan test
edilmiş bir komuta kadar bir eklenti oluşturur; [PLUGINS.md](../../../PLUGINS.md) bir eklentinin kaydedebileceği her
şeyin tam başvurusudur, [`examples/plugins/protect`](../../../examples/plugins/protect/navigator_plugin_protect/__init__.py)
ve [`plugins/git`](../../../plugins/git/README.md) ise çalışan eklentilerdir.

## İskeletten başlayın

```sh
nav plugin new hello --name "Hello"     # writes ./navigator-plugin-hello, builds its markup
nav --plugin-dev navigator-plugin-hello # Navigator with it loaded from there
nav plugin check navigator-plugin-hello # what would keep it out of Navigator or the plugin index
```

Bir kaynak kopyasından (checkout) `nav`, `./venv/bin/python -m navigator` demektir. Yazdığı proje:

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

Navigator onu eklentiyi içe aktarmadan okur; böylece devre dışı ya da uyumsuz bir eklenti hiçbir zaman çalışmaz.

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

## Eklenti sınıfı

`entry` bir [`Plugin`](../../reference/navigator/plugin.md#plugin) alt sınıfını adlandırır. Üç metodun üçü de
isteğe bağlıdır:

- `register()` başlangıçta, herhangi bir ekrandan önce çalışır: kancalara abone olun, komutları ve pencere türlerini
  kaydedin.
- `start(app)` masaüstü çizildikten sonra bir kez çalışır: menü öğelerini ve tuşları ekleyin.
- `stop(app)` çıkışta çalışır.

`self.host` (bir [`Host`](../../reference/navigator/lib/plugins/README.md#host)) aracılığıyla yapılan her şey eklenti
durduğunda ya da başarısız olduğunda geri alınır; bu yüzden `stop`'un yapacak işi nadiren olur.

Bir ayarı, bir menü öğesinde ve bir tuşta bir komutu ve bir silmeyi reddeden bir kancası olan bir eklenti:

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

Notlar:

- `register_command`, hiçbir widget'ın işlemediği bir komut içindir; işleyici `async def handler(app, command)`
  biçimindedir. Komutu bir nedenle gri göstermek için `refusal=lambda app, command: "..."` verin.
- `register_keys` yalnızca boş tuşları doldurur ve kullanıcının kendi tuş atamaları üstün gelir. Her yerde çalışan bir
  tuş için `type(app)` üzerine, yalnızca orada çalışan bir tuş için bir widget sınıfı (`Manager`, `FileEditor`) üzerine
  atayın.
- Eklentiye ait her ad `plugin_<id>` ile başlar: ayar bölümleri, tablolar, stil sayfaları, pencere türleri.
- Her başlık için `navkit.i18n.tr` kullanın ve katalogları `locales/` içinde dağıtın.
- Kancalar, yükleri ve hangilerinin veto edilebileceği [PLUGINS.md](../../../PLUGINS.md#hooks-watch-or-refuse-what-happens)
  içinde listelenir.

Her işleyicinin uyduğu kurallar Navigator'ın kendi kurallarıdır: `async def` işleyiciler, döngüde disk ya da ağ
erişimi yok (`asyncio.to_thread`), iletişim kutusu beklenmez, `spawn` ile başlatılır.

## İşaretleme

Bir eklenti `.nml` bileşenleri içerebilir (iskeletin `hello_dialog/` dizini). Navigator bir eklentiyi yüklerken
işaretlemeyi asla derlemez; bu yüzden üretilmiş yarılar eklentiyle birlikte dağıtılır:

```sh
cd navigator-plugin-hello
python -m navml build navigator_plugin_hello          # after editing any .nml
python -m navml build --check navigator_plugin_hello  # what nav plugin check runs
```

## Yüklemek

```sh
nav --plugin-dev navigator-plugin-hello   # this session only; repeatable
nav --no-plugins                          # none at all
```

Navigator'ın baktığı diğer yerler: `navigator.ini` yanındaki `plugins/` (eklenti paketi başına bir dizin),
`nav plugin install`'ın `~/.local/share/navigator/plugins/` içine koyduğu eklentiler ve `navigator.plugins` giriş
noktası (entry point) olan kurulu paketler. İçe aktarılamayan ya da istisna fırlatan bir eklenti dışarıda bırakılır;
hata `errors.log`'a yazılır ve bir bildirim (toast) gösterilir. Navigator'ı asla durdurmaz.

## `nav plugin check`

Her sürümden önce çalıştırın; CI da çalıştırmalıdır.

```sh
nav plugin check navigator-plugin-hello            # manifest, entry point, generated markup, catalogues, a real load
nav plugin check --no-load navigator-plugin-hello  # without importing it
```

Her sorun bir satırdır: eklentinin yüklenmesini ya da listelenmesini engelleyen sorunlar *error*, geri kalanlar
*warning* olur; bir hata varsa çıkış durumu 1'dir.

## Test etmek

[`navigator.testing`](../../reference/navigator/testing.md) pytest gerektirmez.
[`Sandbox`](../../reference/navigator/testing.md#sandbox) her XDG dizinini, ayarları, veritabanını ve kancaları
atılabilir bir duruma koyar; [`plugin_app()`](../../reference/navigator/testing.md#plugin_app) ise sahte bir terminal
üzerinde, eklentiyi gerçek yükleyiciyle yüklenmiş bir Navigator oluşturur. `run_app` eklentiyi başlatır ve sonda
durdurur.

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

Aynısı, örnek eklentiye karşı çalıştırıldığında: korunan bir dosyada F8 reddedilir ve dosya yerinde kalır.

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

[Test](16-testing.md) `run_app`'i, `Until`'i ve diğer beklemeleri anlatır.

## Yayımlamak

Wheel'i oluşturun (`python -m build`), PyPI'da ya da bir GitHub sürümünde yayımlayın ve
`plugin-index/entries/<id>.toml` ekleyen bir pull request açın; ardından `nav plugin install <id>` onu bulur. Adımlar
[PLUGINS.md](../../../PLUGINS.md#publishing-a-plugin) içindedir.
