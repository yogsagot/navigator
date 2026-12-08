<!-- source: 5d5c54aadec6 -->
# Python'dan widget'lar

İşaretlemenin yaptığı her şey Python'da da yapılabilir: işaretleme yalnızca Python üretir. Bu sayfa widget'ları kodda
oluşturur, değiştirir, bağlar, bulur, odaklar ve kaldırır; sonunda da can yakan kuralları toplar.

## Oluşturmak

Her [`Widget`](../../reference/navkit/widget.md#widget) geometrisini ve `parent` değerini anahtar sözcüklü argüman
olarak alır. Bir bileşen ayrıca bildirdiği her özelliği de alır:

```python
from navkit.widget import Widget
from navml.widgets import Button, Dialog, Field, Label

root = Widget(width=80, height=24)
panel = Widget(parent=root, x=0, y=1, width=40, height=20)   # added to root
dialog = Dialog(title="Connect", buttons="ok-cancel", modal_width=50, modal_height=9)
host = Field(parent=dialog, x=2, y=2, width=46, label_text="~H~ost", label_width=8)
ok = Button("~G~o", parent=dialog, x=2, y=5, width=11, height=2, default=True)
```

Bir bileşenin işaretlemesinin kurduğu her alt öğe, yapıcıdan sonra zaten oradadır: `dialog.ok`, `dialog.cancel`,
`host.entry`.

## Eklemek ve yerleştirmek

`parent.add(child)` (ya da yapıcıda `parent=`) bir widget'ı bağlar. Zaten ekranda olan bir widget'a eklenirse, hemen
yerleştirilir ve ağaca takılır (mount).

Düz bir `Widget` üst öğesi, bir kenarı **bağlı** olmadıkça alt öğelerini kendi boyutuna göre yerleştirir. Bir alt
öğeyi kendiniz yerleştirmek için onu bağlayın:

```python
from navkit.widget import Widget

root = Widget(width=80, height=24)
status = Widget(parent=root)
status.pin_rect(0, 23, 80, 1)                 # this rectangle, kept
backdrop = Widget(parent=root)
backdrop.fill_parent()                        # the parent's whole area, following it
sidebar = Widget(parent=root)
sidebar.pin_edges(left=0, top=1, bottom=1)    # insets, as markup's anchors:
sidebar.width = 20
```

Bir işaretleme bileşeninin (`Dialog`, `Window`) alt öğeleri kendilerine verileni korur: bir bileşen alt öğelerini
hiçbir zaman kendisi yerleştirmez.

## Ekransız çalışan kendi widget'ınız

<!-- test -->
```python
from navkit.application import Application
from navkit.events import KeyEvent
from navkit.reactive import reactive
from navkit.screen import Surface
from navkit.widget import Widget
from navigator.testing import FakeTerminal, run_app


class Counter(Widget):
    count: int = reactive(0)

    def __init__(self, **kwargs) -> None:
        super().__init__(**kwargs)
        self.can_focus = True

    def render(self, surface: Surface) -> None:
        surface.draw_text(0, 0, f"Count: {self.count}", self.style, self.width)

    async def on_key(self, event: KeyEvent) -> bool:
        if event.key == "+":
            self.count += 1          # a reactive write: the widget repaints
            return True
        return False                 # not ours: let it go on


root = Widget()
counter = Counter(parent=root)
counter.pin_rect(2, 1, 20, 1)
terminal = FakeTerminal(40, 5)
app = Application(root, terminal=terminal)

run_app(app, [
    lambda app: counter.focus(),
    KeyEvent(key="+", char="+"),
    KeyEvent(key="+", char="+"),
])
assert counter.count == 2
assert "Count: 0" in terminal.frames[0]
```

- Her `on_*` işleyicisi `async def`'tir; eşzamanlı olan, sınıf oluşturulurken reddedilir.
- Bir işleyici olayı tükettiyse True döndürür.
- Herhangi bir yerde yazılan reaktif bir öznitelik, onu okuyan her şeyi yeniden çizer.

## Özellikleri değiştirmek

Reaktif bir özniteliğe atama yapın; onu okuyan her şey onu izler. İki şey reddedilir ya da gözden kaçar:

- **Canlı bir bağlamanın üzerine atama yapmak istisna fırlatır.** Önce `unbind()` ile bağlamayı kaldırın.
- **Bir koleksiyon değişmiş sayılması için yerinde değiştirilmemeli, yenisiyle değiştirilmelidir**:
  `w.items = [*w.items, "new"]`, hiçbir zaman `w.items.append("new")` değil.

<!-- test -->
```python
from navkit.reactive import ReactiveError, bind, is_bound, unbind
from navkit.widget import Widget

root = Widget(width=80, height=24)
side = Widget(parent=root)
side.width = bind(lambda w: w.parent.width // 2)     # what markup's `width: parent.width // 2` is
assert side.width == 40
root.width = 100
assert side.width == 50

try:
    side.width = 10
except ReactiveError:
    pass                                             # bound: refused
else:
    raise AssertionError("assigning over a binding should raise")

unbind(side, Widget.width)                           # keep 50, follow nothing
side.width = 10
assert side.width == 10 and not is_bound(side, Widget.width)
```

`unbind()` özniteliği bir dizeyle değil, bildirimiyle adlandırır (`Widget.width`, `Label.text`).

**Yol veren** (yielding) bir bağlama, düz bir atamanın reddedilmek yerine yerini aldığı bir varsayılandır.
İşaretlemenin çevrilmiş başlıkları bu şekilde bağlanır; `dialog.ok.text = "~S~ave"` ataması `text: "O~K~"` üzerinde bu
yüzden çalışır:

```python
from navkit.i18n import tr
from navkit.reactive import bind
from navml.widgets import Label

caption = Label()
caption.text = bind(lambda _o: tr("~N~ame"), yielding=True)   # follows the language
caption.text = "~T~itle"                                    # allowed: replaces it
```

Bir widget'ın görünümü `inline_style` ya da `merge_style()` ile yazılır; `style` hesaplanan bir değerdir ve ona atama
yapılamaz.

## Efektler `mounted()` içine aittir

Bir [`effect`](../../reference/navkit/reactive.md#effect) bir işlevi hemen ve okuduğu şey her değiştiğinde yeniden
çalıştırır. Bir widget'ı kaldırmak efektlerini ortadan kaldırır; bu yüzden kaldırılıp geri konabilen bir widget (her
iletişim kutusu, her pencere) efektlerini her bağlanışta çalışan
[`mounted()`](../../reference/navkit/widget.md#widgetmounted) içinde bildirir. Reaktif çizgenin dışındaki her şeyi
(bir zamanlayıcı, bir süreç) [`unmounting()`](../../reference/navkit/widget.md#widgetunmounting) içinde serbest
bırakın.

<!-- test -->
```python
from navkit.application import Application
from navkit.reactive import effect, reactive
from navkit.widget import Widget
from navigator.testing import FakeTerminal, settle


class Watcher(Widget):
    ticks: int = reactive(0)

    def mounted(self) -> None:
        super().mounted()
        self.seen = []
        effect(self, lambda w: w.seen.append(w.ticks))


root = Widget()
app = Application(root, terminal=FakeTerminal(40, 5))
watcher = Watcher(parent=root)        # mounted: the effect runs once
watcher.ticks = 1
settle()                              # what the loop does between events
assert watcher.seen == [0, 1]

root.remove(watcher)                  # its effects are disposed
watcher.ticks = 2
settle()
assert watcher.seen == [0, 1] and not watcher.is_mounted
```

Çalışan bir döngünün dışında, bir değişiklik ile bir efektin yaptığını okumak arasında `navigator.testing` modülündeki
`settle()` işlevini çağırın.

## Widget'ları bulmak

Bir sorgu dili yoktur; ağaç düz özniteliklerden oluşur.

```python
def find_all(widget, kind):
    """Every widget of class *kind* under *widget*."""
    for child in widget.children:
        if isinstance(child, kind):
            yield child
        yield from find_all(child, kind)
```

| Ulaşılacak | Kullanın |
|---|---|
| bir işaretleme alt öğesi | `id` değerini öznitelik olarak: `dialog.ok`, `field.entry` |
| ağaç | `widget.children`, `widget.parent` |
| uygulama | `widget.application` (bağlanana kadar None) |
| klavyeyi tutan öğe | `app.focused` |
| en üstteki iletişim kutusu ya da menü | `app.modal` |
| pencereler | `desktop.windows()`, `desktop.active_window` |
| bir iletişim kutusunun denetim öğeleri | `dialog.controls()` |

`Widget.name`, bir stil sayfasındaki `#name` seçicisinin eşleştiği şeydir; bir kimlik (id) değildir.

## Odak

[`focus()`](../../reference/navkit/widget.md#widgetfocus) bir widget'a klavyeyi verir ve bunu yapıp yapamadığını
yanıtlar: widget'ın `can_focus` özelliği olmalı, görünür olmalı, devre dışı olmamalı, ağaca bağlı olmalı ve varsa en
üstteki iletişim kutusunun içinde bulunmalıdır. `app.focus_next()` ve `app.focus_next(reverse=True)` Tab ve
Shift+Tab'dır.

**Odağı, gösterileni değiştiren aynı çağrının içinde taşıyın**; hiçbir zaman bir efektten değil, çünkü efekt ancak
bütün olay grubundan sonra çalışır:

```python
from navkit.widget import Widget


class Pages(Widget):
    def show_page(self, page: Widget, first: Widget) -> None:
        for child in self.children:
            child.visible = child is page
        first.focus()            # here, in this call
```

Bir iletişim kutusu ya da pencere, klavyeyi ilk hangi denetim öğesinin alacağını işaretlemede ya da anahtar sözcüklü
argüman olarak `first_focus` ile söyler.

## Kaldırmak

`parent.remove(child)` alt öğeyi ve altındaki her şeyi ağaçtan söker (unmount), onların `unmounting()` metotlarını
çalıştırır, efektlerini ortadan kaldırır ve odak içerideyse odağı bırakır. Widget daha sonra yeniden eklenebilir.

```python
from navkit.widget import Widget

root = Widget(width=80, height=24)
note = Widget(parent=root)
root.remove(note)
assert note.parent is None
root.add(note)                    # back again; mounted() runs again
```

## Pencereleri ve iletişim kutularını kapatmak

```python
async def finish(dialog, window) -> None:
    dialog.close("done")          # execute() answers "done"
    dialog.close()                # ... or None, a cancel
    window.request_close()        # as the close icon: asks first if must_ask()
    window.close()                # at once
```

Bir iletişim kutusunu ya da pencereyi hiçbir zaman üst öğesinden elle kaldırmayın: `close()` ayrıca onu bekleyen
herkese yanıt verir ve sonraki pencereyi etkinleştirir.

## İşleyicilerden iletişim kutusu başlatmak

Bir iletişim kutusunu bekleyen bir işleyici programı dondurur: iletişim kutusunu çizecek ve tuşlarını iletecek olan
döngüyü tutar. İşi `spawn` ile başlatın ve dönün:

```python
from navkit.events import KeyEvent
from navkit.widget import Widget
from navml.widgets import Dialog


class Panel(Widget):
    async def on_key(self, event: KeyEvent) -> bool:
        if event.key == "f8":
            self.spawn(self.erase())    # started; the handler returns at once
            return True
        return False

    async def erase(self) -> None:
        answer = await Dialog(title="Erase", prompt="Erase it?", buttons="yes-no").execute(self.application)
        if answer is True:
            ...
```

`spawn` çalışan bir uygulama gerektirir; bir uygulamaya bağlı olmayan bir widget'ta istisna fırlatır.
