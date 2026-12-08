<!-- source: 80b88576cd08 -->
# Vidjetlar

[`Widget`](../../reference/navkit/widget.md#widget) -- daraxtdagi toʻrtburchak. U oʻz katakchalarini oʻzi chizadi,
klaviaturani olishi mumkin va oʻziga yoʻnaltirilgan sichqoncha hodisalarini qabul qiladi. Ekrandagi hamma narsa,
panel qatorining ramkasidan butun ish stoligacha, vidjetdir.

## Geometriya

`x`, `y`, `width` va `height` reaktiv va **ota-vidjetga nisbatan**. Ildiz ekranning boshlangʻich nuqtasida turadi.

```python
from navkit.widget import Widget

box = Widget(x=2, y=1, width=30, height=8, name="box")
```

Ilova har bir oʻlcham oʻzgarishida ildizda [`layout(width, height)`](../../reference/navkit/widget.md#widgetlayout)
ni chaqiradi. Standart holatda vidjet butun maydonni egallaydi va uni bolalariga beradi, bogʻlash berilgan har bir
tomonni chetlab oʻtadi. Shuning uchun **Python kodidan joylashtirilgan vidjet oʻz tomonlarini bogʻlaydi**, ularga
qiymat bermaydi, aks holda birinchi joylashuv uni ota-vidjet kattaligida qiladi:

```python
from navkit.reactive import bind

popup.pin_rect(10, 3, 40, 12)            # fixed rectangle
overlay.fill_parent()                    # follows the parent's size
status.height = bind(lambda w: 1)        # a size of its own ...
status.pin_edges(left=0, right=0, bottom=0)  # ... and insets from the parent's edges
```

[`pin_rect()`](../../reference/navkit/widget.md#widgetpin_rect),
[`fill_parent()`](../../reference/navkit/widget.md#widgetfill_parent) va
[`pin_edges()`](../../reference/navkit/widget.md#widgetpin_edges) -- [bogʻlashlar](04-reactive.md) uchun
qisqartmalar; boshqa har qanday shakl -- oʻzingizning `bind()` ingiz:

```python
sidebar.width = bind(lambda w: w.parent.width // 3)
```

Belgilashda geometriya xususiyatlar va `anchors:` sifatida yoziladi va hammasi bogʻlangan boʻladi.

## Chizish

[`render(surface)`](../../reference/navkit/widget.md#widgetrender) vidjetni chizadi, lekin uning bolalarini emas.
[`Surface`](../../reference/navkit/screen.md#surface) aynan vidjetni qoplaydi, shuning uchun `0, 0` dan boshlab
chizing; tashqaridagi hech narsaga yetib boʻlmaydi.

```python
from navkit.screen import DOUBLE_BOX


class Frame(Widget):
    parts = ("title",)

    def render(self, surface):
        surface.draw_box(0, 0, self.width, self.height, self.style, charset=DOUBLE_BOX, fill=" ")
        caption = " Files "
        surface.draw_text((self.width - len(caption)) // 2, 0, caption, self.part_style("title"))
```

- [`fill(x, y, w, h, char, style)`](../../reference/navkit/screen.md#surfacefill) toʻrtburchakni toʻldiradi.
- [`draw_text(x, y, text, style, max_width)`](../../reference/navkit/screen.md#surfacedraw_text) bitta satrni
  chizadi va ishlatilgan katakchalar sonini qaytaradi.
- [`draw_runs(x, y, runs, max_width)`](../../reference/navkit/screen.md#surfacedraw_runs) bitta satrni
  `(text, style)` juftliklari sifatida berilgan bir nechta uslubda chizadi.
- [`draw_box(x, y, w, h, style, charset=, fill=)`](../../reference/navkit/screen.md#surfacedraw_box) ramka chizadi.

**Matnni `draw_text`/`draw_runs` bilan chizing, hech qachon katakchama-katakcha emas.** Ular ibroniy va arab
matnini, keng belgilarni va birikuvchi belgilarni joylashtiradi hamda oʻngdan chapga ekranda koʻzgu kabi
aks ettiradi. Ajratilgan harfli yozuv -- bitta `draw_runs` chaqiruvi:

```python
surface.draw_runs(1, 0, [("~", normal), ("C", hot), ("opy", normal)])
```

Ranglar uslublar jadvalidan olinadi: vidjet uchun `self.style`, u chizadigan nomli qism uchun
`self.part_style("row", selected=True)` ([Uslublar jadvallari](06-stylesheets.md) ga qarang).
[`render_after()`](../../reference/navkit/widget.md#widgetrender_after) bolalar ustidan chizadi, eng ustida
turishi kerak boʻlgan bezak uchun.

## Daraxt

[`add(child)`](../../reference/navkit/widget.md#widgetadd) bolani oxiriga qoʻshadi va uni qaytaradi; oxirgi bola eng
ustda boʻladi. [`remove(child)`](../../reference/navkit/widget.md#widgetremove) uni va uning ostidagi hamma narsani
ajratadi. `parent` va `children` nomlari aytganidek.

```python
window = desktop.add(Window())
desktop.raise_child(window)   # reorder; never remove and re-add to raise
desktop.remove(window)
```

Bolaga ota-vidjetni konstruktorda ham berish mumkin: `Label(parent=dialog)`.

## Hayot sikli: `mounted()` va `unmounting()`

Vidjet ilova daraxtida turgan paytda *oʻrnatilgan* (mounted) hisoblanadi
([`is_mounted`](../../reference/navkit/widget.md#widgetis_mounted)).
[`mounted()`](../../reference/navkit/widget.md#widgetmounted) u daraxtga qoʻshilgach chaqiriladi (avval
ota-vidjetlar); [`unmounting()`](../../reference/navkit/widget.md#widgetunmounting) -- u chiqib ketishidan oldin
(avval bolalar). Ikkalasi ham oddiy sinxron metodlar.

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

Effektlar ham `mounted()` da yaratiladi; `remove()` ularni yoʻq qiladi ([Reaktiv qiymatlar](04-reactive.md) ga
qarang).

## Fokus

Tugmalar [`Application.focused`](../../reference/navkit/application.md#applicationfocused) ga boradi. Ularni
olishni istagan vidjet `can_focus = True` ni oʻrnatadi va klaviaturani
[`focus()`](../../reference/navkit/widget.md#widgetfocus) bilan oladi.
[`focus_next()`](../../reference/navkit/app/focus.md#focusfocus_next) tab tartibi (daraxt tartibidagi koʻrinadigan,
fokus oladigan vidjetlar) boʻylab oʻtadi.

Tugma avval fokusdagi vidjetga, keyin uning har bir ajdodiga, biror ishlovchi `True` qaytarguncha boradi. Hech
narsa fokusda boʻlmasa, u faqat ildizga yetadi.

```python
field = dialog.add(InputLine())
field.can_focus = True        # InputLine already does this
field.focus()                 # False if it cannot take focus now
assert field.focused          # computed; also the :focused state in a stylesheet
```

`can_focus` ni `__init__` da yoki belgilashda oʻrnating, hech qachon oddiy sinf atributi sifatida emas: u reaktiv
atributni toʻsib qoʻyadi.

## Tugmalar va sichqoncha

`on_key` [`KeyEvent`](../../reference/navkit/events.md#keyevent) oladi: `name` -- butun tugma (`"ctrl+shift+f6"`),
`matches()` spetsifikatsiyalar bilan solishtiradi, `char` -- terilgan matn, `is_printable` uni qoʻyish kerakmi-yoʻqmi
aytadi.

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

`on_mouse_click` [`MouseClickEvent`](../../reference/navkit/events.md#mouseclickevent) ni **vidjetning oʻz
koordinatalarida** oladi. Bu sichqonchaning har bir xabari, harakatlar va gʻildirak ham, shuning uchun `action` va
`button` ni tekshiring. Ikki marta bosish bosishdan keyin `DoubleClickEvent` (`on_double_click`) sifatida keladi;
qoʻyish -- `PasteEvent` (`on_paste`) sifatida, u tugma kabi fokus yoʻliga taklif qilinadi.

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

Buyruqlarga biriktirilgan tugmalar uzun `on_key` dan yaxshiroq vosita;
[Hodisalar, buyruqlar va tugmalar](05-events-commands-keys.md) ga qarang.

## Modal vidjetlar va ustki qatlamlar

[`Application.overlay(widget)`](../../reference/navkit/app/focus.md#focusoverlay) vidjetni ildizning oxirgi bolasi
sifatida, hamma narsaning ustiga qoʻshadi. `modal = True` boʻlgan vidjet oʻrnatilgan paytda butun kiritishni oladi:
fokus uning ichida qoladi, tashqaridagi bosishlar hech narsaga yetmaydi va ilovaning oʻz tugmalar jadvali chetga
chiqadi. Uni olib tashlash fokusni qaytarib beradi.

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

Muloqot oynalari, oynalar va menyular shunga asoslangan; navml ning `Dialog.execute()` i oʻzini ustki qatlamga
qoʻyadi va yopilganda javob beradi ([Muloqot oynalari va boshqaruv elementlari](09-dialogs-and-controls.md)).
Muloqot oynasining geometriyasi bu yerdagi popup oynaniki bilan bir xil sababga koʻra bogʻlangan boʻlishi shart.

## Kursor

Terminal kursori faqat fokus yoʻlidagi vidjet soʻragan joyda koʻrsatiladi.
[`cursor_position()`](../../reference/navkit/widget.md#widgetcursor_position) vidjetning oʻz koordinatalarida
`(x, y)` ni yoki `None` ni qaytaradi. Uning shakli -- [`caret`](../../reference/navkit/widget.md#widgetcaret) uslub
xususiyati.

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
