<!-- source: 80b88576cd08 -->
# Widget'lar

Bir [`Widget`](../../reference/navkit/widget.md#widget) (pencere öğesi), bir ağaçtaki bir dikdörtgendir. Kendi
hücrelerini çizer, klavyeyi alabilir ve kendisine yönelen fare olaylarını alır. Ekrandaki her şey, bir panel
satırının çerçevesinden bütün masaüstüne kadar, birer widget'tır.

## Geometri

`x`, `y`, `width` ve `height` reaktiftir ve **üst öğeye göredir**. Kök, ekranın başlangıç noktasında durur.

```python
from navkit.widget import Widget

box = Widget(x=2, y=1, width=30, height=8, name="box")
```

Uygulama her yeniden boyutlandırmada kök üzerinde
[`layout(width, height)`](../../reference/navkit/widget.md#widgetlayout) çağırır. Varsayılan olarak bir widget
bütün alanı alır ve onu alt öğelerine verir; bağlaması olan kenarlara dokunmaz. Bu yüzden **Python'dan
yerleştirilen bir widget kenarlarını atamak yerine bağlar**; yoksa ilk yerleşim onu üst öğesi kadar büyük yapar:

```python
from navkit.reactive import bind

popup.pin_rect(10, 3, 40, 12)            # fixed rectangle
overlay.fill_parent()                    # follows the parent's size
status.height = bind(lambda w: 1)        # a size of its own ...
status.pin_edges(left=0, right=0, bottom=0)  # ... and insets from the parent's edges
```

[`pin_rect()`](../../reference/navkit/widget.md#widgetpin_rect),
[`fill_parent()`](../../reference/navkit/widget.md#widgetfill_parent) ve
[`pin_edges()`](../../reference/navkit/widget.md#widgetpin_edges) [bağlamaların](04-reactive.md) kısaltmalarıdır;
başka her biçim sizin kendi `bind()` çağrınızdır:

```python
sidebar.width = bind(lambda w: w.parent.width // 3)
```

İşaretleme dilinde geometri özellikler ve `anchors:` olarak yazılır ve tamamı bağlıdır.

## Çizim

[`render(surface)`](../../reference/navkit/widget.md#widgetrender) widget'ı çizer, alt öğelerini değil.
[`Surface`](../../reference/navkit/screen.md#surface) tam olarak widget'ı kaplar, bu yüzden `0, 0` noktasından
itibaren çizin; dışarıdaki hiçbir yere ulaşılamaz.

```python
from navkit.screen import DOUBLE_BOX


class Frame(Widget):
    parts = ("title",)

    def render(self, surface):
        surface.draw_box(0, 0, self.width, self.height, self.style, charset=DOUBLE_BOX, fill=" ")
        caption = " Files "
        surface.draw_text((self.width - len(caption)) // 2, 0, caption, self.part_style("title"))
```

- [`fill(x, y, w, h, char, style)`](../../reference/navkit/screen.md#surfacefill) bir dikdörtgeni doldurur.
- [`draw_text(x, y, text, style, max_width)`](../../reference/navkit/screen.md#surfacedraw_text) tek bir dizgiyi
  çizer ve kullanılan hücre sayısını döndürür.
- [`draw_runs(x, y, runs, max_width)`](../../reference/navkit/screen.md#surfacedraw_runs) tek bir dizgiyi, `(text,
  style)` çiftleri olarak verilen birkaç stille çizer.
- [`draw_box(x, y, w, h, style, charset=, fill=)`](../../reference/navkit/screen.md#surfacedraw_box) bir çerçeve
  çizer.

**Metni `draw_text`/`draw_runs` ile çizin, asla hücre hücre değil.** Bunlar İbranice ve Arapçayı, geniş
karakterleri ve birleşen işaretleri yerleştirir ve sağdan sola bir ekranda aynalar. Vurgulu bir harfi olan bir
başlık tek bir `draw_runs` çağrısıdır:

```python
surface.draw_runs(1, 0, [("~", normal), ("C", hot), ("opy", normal)])
```

Renkler stil sayfasından gelir: widget için `self.style`, çizdiği adlandırılmış bir parça için
`self.part_style("row", selected=True)` (bkz. [Stil sayfaları](06-stylesheets.md)).
[`render_after()`](../../reference/navkit/widget.md#widgetrender_after) alt öğelerin üzerine çizer; en üstte durması
gereken süslemeler içindir.

## Ağaç

[`add(child)`](../../reference/navkit/widget.md#widgetadd) alt öğeyi sona ekler ve döndürür; son alt öğe en üsttedir.
[`remove(child)`](../../reference/navkit/widget.md#widgetremove) onu ve altındaki her şeyi ayırır. `parent` ve
`children` adlarının söylediği şeydir.

```python
window = desktop.add(Window())
desktop.raise_child(window)   # reorder; never remove and re-add to raise
desktop.remove(window)
```

Bir alt öğeye üst öğesi yapıcıda da verilebilir: `Label(parent=dialog)`.

## Yaşam döngüsü: `mounted()` ve `unmounting()`

Bir widget, bir uygulamanın ağacında bulunduğu sürece *ağaca takılıdır* (mounted)
([`is_mounted`](../../reference/navkit/widget.md#widgetis_mounted)).
[`mounted()`](../../reference/navkit/widget.md#widgetmounted) ağaca katıldığında bir kez çağrılır (önce üst öğeler);
[`unmounting()`](../../reference/navkit/widget.md#widgetunmounting) ise ayrılmadan hemen önce (önce alt öğeler).
İkisi de düz, eşzamanlı metotlardır.

```python
class Clock(Widget):
    def mounted(self):
        # The application, the stylesheet and the size are all there now.
        self._timer = self.application.call_every(1, self._tick)

    def unmounting(self):
        # Release what the reactive layer does not own: timers, processes, files.
        self._timer.cancel()

    async def _tick(self):
        self.invalidate()
```

Efektler de `mounted()` içinde oluşturulur; `remove()` onları ortadan kaldırır (bkz.
[Reaktif değerler](04-reactive.md)).

## Odak

Tuşlar [`Application.focused`](../../reference/navkit/application.md#applicationfocused) widget'ına gider. Tuşları
isteyen bir widget `can_focus = True` ayarlar ve klavyeyi [`focus()`](../../reference/navkit/widget.md#widgetfocus)
ile alır. [`focus_next()`](../../reference/navkit/app/focus.md#focusfocus_next) sekme sırası boyunca ilerler (ağaç
sırasındaki görünür, odaklanabilir widget'lar).

Bir tuş önce odaktaki widget'a, sonra bir işleyici `True` döndürene kadar onun her bir atasına gider. Hiçbir şey
odakta değilken yalnızca köke ulaşır.

```python
field = dialog.add(InputLine())
field.can_focus = True        # InputLine already does this
field.focus()                 # False if it cannot take focus now
assert field.focused          # computed; also the :focused state in a stylesheet
```

`can_focus` değerini `__init__` içinde ya da işaretleme diliyle ayarlayın, asla düz bir sınıf özniteliği olarak
değil: bu, reaktif olanı gölgeler.

## Tuşlar ve fare

`on_key` bir [`KeyEvent`](../../reference/navkit/events.md#keyevent) alır: `name` tuşun tamamıdır
(`"ctrl+shift+f6"`), `matches()` belirtimlerle karşılaştırır, `char` yazılan metindir, `is_printable` onun eklenip
eklenmeyeceğini söyler.

```python
async def on_key(self, event):
    if event.matches("ctrl+y"):
        self.delete_line()
    elif event.is_printable:
        self.insert(event.char)
    else:
        return False  # not ours: let the ancestors have it
    return True
```

`on_mouse_click` bir [`MouseClickEvent`](../../reference/navkit/events.md#mouseclickevent) alır; koordinatları
**widget'ın kendi koordinatlarıdır**. Hareketler ve tekerlek dahil her fare bildirimi budur, bu yüzden `action` ve
`button` değerlerini denetleyin. Çift tıklama, basışından sonra bir `DoubleClickEvent` (`on_double_click`) olarak
gelir; yapıştırma ise bir `PasteEvent` (`on_paste`) olarak gelir ve bir tuş gibi odak yoluna sunulur.

```python
async def on_mouse_click(self, event):
    if event.button == "left" and event.action == "press":
        self.cursor = event.y
        return True
    if event.is_wheel:
        self.scroll(-3 if event.button == "wheel_up" else 3)
        return True
    return False
```

Komutlara bağlı tuşlar uzun bir `on_key` metodundan daha iyi bir araçtır; bkz.
[Olaylar, komutlar ve tuşlar](05-events-commands-keys.md).

## Kipli widget'lar ve kaplamalar

[`Application.overlay(widget)`](../../reference/navkit/app/focus.md#focusoverlay) bir widget'ı kökün son alt öğesi
olarak, her şeyin üstüne ekler. `modal = True` olan bir widget ağaca takılı olduğu sürece bütün girdiyi alır: odak
onun içinde kalır, dışarıdaki tıklamalar hiçbir yere ulaşmaz ve uygulamanın kendi tuş tablosu kenara çekilir. Onu
kaldırmak odağı geri verir.

<!-- test -->
```python
from navkit.application import Application
from navkit.events import KeyEvent
from navkit.widget import Widget
from navigator.testing import FakeTerminal, run_app


class Popup(Widget):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.modal = True
        self.can_focus = True

    def render(self, surface):
        surface.draw_box(0, 0, self.width, self.height, self.style, fill=" ")
        surface.draw_text(2, 1, "Esc closes", self.style)

    async def on_key(self, event):
        if event.matches("escape"):
            self.parent.remove(self)
        return True  # a modal keeps every key


class Screen(Widget):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.can_focus = True
        self.seen = []

    async def on_key(self, event):
        self.seen.append(event.name)
        if event.matches("f2"):
            popup = Popup()
            popup.pin_rect(5, 2, 20, 3)  # bound, or it would fill the screen
            self.application.overlay(popup)
        return True


screen = Screen()
app = Application(screen, terminal=FakeTerminal(40, 10))
screen.focus()
modals = []
run_app(app, [
    KeyEvent("f2"),
    lambda app: modals.append(app.modal),
    KeyEvent("a", "a"),          # goes to the popup, not to the screen
    KeyEvent("escape"),
    KeyEvent("b", "b"),          # back to the screen
])
assert isinstance(modals[0], Popup)
assert screen.seen == ["f2", "b"]
assert app.focused is screen and app.modal is None
```

İletişim kutuları, pencereler ve menüler bunun üzerine kuruludur; navml'in `Dialog.execute()` metodu kendini
kaplama olarak ekler ve kapandığında yanıt verir ([İletişim kutuları ve denetim öğeleri](09-dialogs-and-controls.md)).
Bir iletişim kutusunun geometrisi, buradaki açılır pencereninkiyle aynı nedenle bağlanmalıdır.

## İmleç

Terminalin imleci yalnızca odak yolundaki bir widget onu istediği yerde gösterilir.
[`cursor_position()`](../../reference/navkit/widget.md#widgetcursor_position) widget'ın kendi koordinatlarında
`(x, y)` ya da `None` döndürür. Şekli, [`caret`](../../reference/navkit/widget.md#widgetcaret) stil özelliğidir.

<!-- test -->
```python
from navkit.application import Application
from navkit.events import KeyEvent
from navkit.reactive import reactive
from navkit.widget import Widget
from navigator.testing import FakeTerminal, run_app


class Line(Widget):
    text: str = reactive("")

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.can_focus = True

    def render(self, surface):
        surface.fill(0, 0, self.width, 1, " ", self.style)
        surface.draw_text(0, 0, self.text, self.style)

    def cursor_position(self):
        return (len(self.text), 0)

    async def on_key(self, event):
        if event.is_printable:
            self.text += event.char
            return True
        if event.matches("backspace"):
            self.text = self.text[:-1]
            return True
        return False


line = Line()
app = Application(line, terminal=FakeTerminal(20, 1))
line.focus()
run_app(app, [KeyEvent("h", "h"), KeyEvent("i", "i"), KeyEvent("x", "x"), KeyEvent("backspace")])
assert line.text == "hi"
assert line.cursor_position() == (2, 0)
```
