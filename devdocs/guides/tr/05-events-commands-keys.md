<!-- source: 720aa5a61f92 -->
# Olaylar, komutlar ve tuşlar

Girdi, odaktaki widget'a doğru aşağı iner; bir widget'ın kendi olayları ondan yukarı çıkar. Komut, kullanıcının bir
tuşla, menüden ya da bir düğmeyle istediği bir olaydır; klavye nerede olursa olsun.

## Olaylar ve işleyicileri

[`Event`](../../reference/navkit/events.md#event) dondurulmuş (frozen) bir dataclass'tır. İşleyicisinin adı sınıf
adından türetilir: `Event` atılır, geri kalanı snake_case'e çevrilir ve başına `on_` eklenir.

| Olay | İşleyici |
|---|---|
| `KeyEvent` | `on_key` |
| `MouseClickEvent` | `on_mouse_click` |
| `DoubleClickEvent` | `on_double_click` |
| `PasteEvent` | `on_paste` |
| `ClickEvent` (sizinki) | `on_click` |
| `MakeDirectory` (bir komut) | `on_make_directory` |

Her işleyici `async def`'tir ve olayı ele aldığında `True` döndürür.

## Kendi olaylarınızı yaymak

Olayı bildirin, widget'ın `emits` listesine ekleyin ve [`emit()`](../../reference/navkit/widget.md#widgetemit) ile
yayın. Olay önce widget'ın kendisine, sonra her bir atasına, sonra uygulamaya gider ve `True` döndüren ilk işleyicide
durur.

```python
from dataclasses import dataclass

from navkit.events import Event


@dataclass(frozen=True, slots=True)
class PickedEvent(Event):  # handled by on_picked
    name: str
```

<!-- test -->
```python
from navkit.application import Application
from navkit.events import Event, KeyEvent
from navkit.widget import Widget
from navigator.testing import FakeTerminal, run_app


class PickedEvent(Event):  # no fields, so no @dataclass needed
    pass


class Chooser(Widget):
    emits = (PickedEvent,)

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.can_focus = True

    async def on_key(self, event):
        if event.matches("enter"):
            await self.emit(PickedEvent())
            return True
        return False


class Window(Widget):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.picked = 0
        self.chooser = self.add(Chooser())

    async def on_picked(self, event):
        self.picked += 1
        return True


window = Window()
app = Application(window, terminal=FakeTerminal())
window.chooser.focus()
run_app(app, [KeyEvent("enter")])
assert window.picked == 1
```

İşaretleme, bir alt öğenin olayını kimliği (id) üzerinden bir metoda bağlar: `on_<id>_<event>` (bkz.
[`.nml` dili](07-nml-syntax.md)).

## Komutlar

[`Command`](../../reference/navkit/commands.md#command), menüler ve tuş çubuğu için bir `title` taşıyan bir olaydır.
Odaktaki widget'tan dışarıya doğru yayılır; bu yüzden tuşu kim bağlamış olursa olsun, **işleyicisi olan en yakın
widget onu çalıştırır**.

```python
from dataclasses import dataclass

from navkit.commands import Command


class MakeDirectory(Command):
    title = "Make directory"
    key_title = "MkDir"  # shorter, for the key bar


@dataclass(frozen=True, slots=True)
class GoTo(Command):  # a command with fields is a dataclass
    title = "Go to"
    line: int = 0
```

## Tuş tabloları

Bir widget'ın `keys` özelliği tuş tanımlarını komutlara eşler. Bir tuş odak yolundaki bir widget'a ulaştığında, onun
`on_key`'inden önce tablosuna bakılır. Tablolar sınıf hiyerarşisi boyunca aşağı doğru birleşir; alt sınıfın ataması
kazanır.

<!-- test -->
```python
from navkit.application import Application
from navkit.commands import Command
from navkit.events import KeyEvent
from navkit.widget import Widget
from navigator.testing import FakeTerminal, run_app


class Save(Command):
    title = "Save"


class Editor(Widget):
    keys = {"ctrl+s": Save, "f2": Save}

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.can_focus = True
        self.saved = 0
        self.modified = False

    def refusal(self, command):
        if isinstance(command, Save) and not self.modified:
            return "Nothing to save"
        return ""

    async def on_save(self, command):
        self.saved += 1
        self.modified = False
        return True

    async def on_key(self, event):
        if event.is_printable:
            self.modified = True
            return True
        return False


editor = Editor()
app = Application(editor, terminal=FakeTerminal())
editor.focus()
run_app(app, [KeyEvent("f2"), KeyEvent("a", "a"), KeyEvent("s", ctrl=True)])
assert editor.saved == 1  # the first F2 found Save disabled, so the key fell through
assert not app.command_enabled(Save)
```

- **Tuş tanımları** küçük harfle yazılır, değiştiriciler `ctrl+alt+shift+super` sırasıyla; boşluk `space`, `+` ise
  `plus` olur. Bir akor, aralarında boşluk bulunan tuşlardır: `"ctrl+k b"`. Hiçbir tuşla eşleşemeyecek bir tanım,
  sınıf oluşturulurken reddedilir.
- **Kimsenin işlemediği bir komut devre dışıdır** ve devre dışı bir komutun tuşu, hiç bağlanmamış gibi aşağıya düşer.
- **Karar en yakın işleyicinindir.** Nedenini söylemek için
  [`refusal(command)`](../../reference/navkit/widget.md#widgetrefusal) metodunu geçersiz kılın (gri bir menü öğesi
  ya da tuş çubuğu öğesi bunu ipucu olarak gösterir);
  [`enables()`](../../reference/navkit/widget.md#widgetenables) `not refusal(...)` demektir.
- [`checks(command)`](../../reference/navkit/widget.md#widgetchecks) bir aç/kapa komutu için `True`/`False`
  döndürür, menü bunu bir onay işaretiyle gösterir; başka her şey için `None` döndürür.
- Bunları reaktif durumdan okuyun: menüler ve tuş çubuğu her karede bunları sorar.

İşaretlemede tablo, kökteki bir `keys:` bloğudur:

```nml
from navkit.widget import Widget
from navml.widgets.dialog.commands import Cancel, Default

Picker(Widget):
    keys:
        escape: Cancel
        enter: Default
```

## Uygulamanın tablosu

`Application.keys`, her yerde çalışması gereken tuşlar için herhangi bir widget'tan önce sorulur ve **bir kalıcı
(modal) pencere açıkken kenara çekilir**. Uygulamanın kendi `on_key`'i bir tuşu bu tablodan sonra, widget'lardan önce
görür.

```python
from navkit.application import Application
from navkit.commands import Command


class Quit(Command):
    title = "Quit"


class MyApp(Application):
    keys = {"alt+x": Quit, "f10": OpenMenu}

    async def on_quit(self, command):
        self.exit()
        return True
```

## Koddan bir komut çalıştırmak

[`run_command(binding, start=None)`](../../reference/navkit/app/input.md#inputrun_command), bir komutu sanki tuşuna
basılmış gibi ister; menü öğeleri ve tuş çubuğu düğmeleri bunu çağırır.
[`command_enabled()`](../../reference/navkit/app/input.md#inputcommand_enabled) ve
[`command_checked()`](../../reference/navkit/app/input.md#inputcommand_checked) bir menünün göstermesi gerekenleri
yanıtlar.

```python
async def on_mouse_click(self, event):
    if event.action == "press":
        await self.application.run_command(GoTo(line=1))
        return True
    return False
```

## Tuş çubuğu

Navigator'ın tuş çubuğu atamalardan okunur: [`app.bindings()`](../../reference/navkit/app/input.md#inputbindings),
klavyenin şu an bulunduğu yerden bir komut isteyen her tuştur, en yakını önce.
[`key_label()`](../../reference/navkit/commands.md#key_label) bir tuşu gösterim için yazar,
[`key_for()`](../../reference/navkit/commands.md#key_for) ise bir komutu çalıştıran tuşu bulur.

<!-- test -->
```python
from navkit.application import Application
from navkit.commands import Command, key_for, key_label
from navkit.widget import Widget


class View(Command):
    title = "View"


class Edit(Command):
    title = "Edit"


class Files(Widget):
    keys = {"f3": View, "f4": Edit}

    async def on_view(self, command):
        return True


files = Files()
app = Application(files)
files.can_focus = True
files.focus()
assert {key: type(command) for key, command in app.bindings().items()} == {"f3": View, "f4": Edit}
assert app.command_enabled(View) and not app.command_enabled(Edit)  # nobody handles Edit
assert key_label(key_for(app, View)) == "F3"
```

Böylece tuş çubuğu *F3 View*'u tam, *F4 Edit*'i gri gösterir. Bir widget'ın tablo olmadan aldığı tuşlar (bir
listenin Space'i, bir kipin okları) tuş çubuğuna [`key_hints()`](../../reference/navkit/widget.md#widgetkey_hints)
aracılığıyla `(label, caption)` çiftleri olarak sunulur. Her tuş ipucunun yeri tuş çubuğudur, asla bir pencerenin
çerçevesi değil.
