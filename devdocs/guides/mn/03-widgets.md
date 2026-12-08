<!-- source: 80b88576cd08 -->
# Виджетүүд

[`Widget`](../../reference/navkit/widget.md#widget) бол мод доторх тэгш өнцөгт. Тэр өөрийн нүднүүдийг өөрөө зурж,
гарыг авч болох бөгөөд өөр рүү нь чиглэсэн хулганы үйл явдлуудыг хүлээн авна. Самбарын мөрийн хүрээнээс эхлээд бүх
ажлын талбар хүртэл дэлгэц дээрх бүх зүйл виджет юм.

## Геометр

`x`, `y`, `width` ба `height` нь реактив бөгөөд **эцэг виджетэд харьцангуй**. Үндсэн виджет дэлгэцийн эх цэгт
байрладаг.

```python
from navkit.widget import Widget

box = Widget(x=2, y=1, width=30, height=8, name="box")
```

Програм хэмжээ өөрчлөгдөх бүрд үндсэн виджет дээр
[`layout(width, height)`](../../reference/navkit/widget.md#widgetlayout)-ыг дуудна. Анхдагчаар виджет бүх талбайг
авч, холболттой талуудыг тойрон, хүүхдүүддээ өгнө. Тиймээс **Python-оос байрлуулсан виджет талуудаа оноохын оронд
холбоно**, эс бөгөөс анхны layout түүнийг эцгийнх нь хэмжээтэй болгоно:

```python
from navkit.reactive import bind

popup.pin_rect(10, 3, 40, 12)            # fixed rectangle
overlay.fill_parent()                    # follows the parent's size
status.height = bind(lambda w: 1)        # a size of its own ...
status.pin_edges(left=0, right=0, bottom=0)  # ... and insets from the parent's edges
```

[`pin_rect()`](../../reference/navkit/widget.md#widgetpin_rect),
[`fill_parent()`](../../reference/navkit/widget.md#widgetfill_parent) ба
[`pin_edges()`](../../reference/navkit/widget.md#widgetpin_edges) нь [холболтуудын](04-reactive.md) товчлол; өөр
ямар ч хэлбэр бол таны өөрийн `bind()`:

```python
sidebar.width = bind(lambda w: w.parent.width // 3)
```

Тэмдэглэгээнд геометрийг шинж чанарууд (property) ба `anchors:` хэлбэрээр бичдэг бөгөөд бүгд холбогдсон байна.

## Зурах

[`render(surface)`](../../reference/navkit/widget.md#widgetrender) нь виджетийг зурдаг боловч хүүхдүүдийг нь
зурдаггүй. [`Surface`](../../reference/navkit/screen.md#surface) яг виджетийг хамардаг тул `0, 0`-ээс зурна уу;
гадна талын юунд ч хүрч чадахгүй.

```python
from navkit.screen import DOUBLE_BOX


class Frame(Widget):
    parts = ("title",)

    def render(self, surface):
        surface.draw_box(0, 0, self.width, self.height, self.style, charset=DOUBLE_BOX, fill=" ")
        caption = " Files "
        surface.draw_text((self.width - len(caption)) // 2, 0, caption, self.part_style("title"))
```

- [`fill(x, y, w, h, char, style)`](../../reference/navkit/screen.md#surfacefill) тэгш өнцөгтийг дүүргэнэ.
- [`draw_text(x, y, text, style, max_width)`](../../reference/navkit/screen.md#surfacedraw_text) нэг мөр текст зурж,
  ашигласан нүдний тоог буцаана.
- [`draw_runs(x, y, runs, max_width)`](../../reference/navkit/screen.md#surfacedraw_runs) нэг мөр текстийг
  `(text, style)` хосоор өгсөн хэд хэдэн загвараар зурна.
- [`draw_box(x, y, w, h, style, charset=, fill=)`](../../reference/navkit/screen.md#surfacedraw_box) хүрээ зурна.

**Текстийг нэг нүдээр биш, `draw_text`/`draw_runs`-аар зурна уу.** Эдгээр нь еврей ба араб текст, өргөн тэмдэгт ба
нийлмэл тэмдгүүдийг байрлуулж, баруунаас зүүн тийш дэлгэц дээр толин тусгалаар эргүүлнэ. Тодруулсан үсэгтэй
гарчиг нь нэг `draw_runs` дуудлага:

```python
surface.draw_runs(1, 0, [("~", normal), ("C", hot), ("opy", normal)])
```

Өнгө загварын хүснэгтээс ирнэ: виджетэд `self.style`, түүний зурдаг нэрлэсэн хэсэгт
`self.part_style("row", selected=True)` ([Загварын хүснэгтүүд](06-stylesheets.md)-ийг үзнэ үү).
[`render_after()`](../../reference/navkit/widget.md#widgetrender_after) нь хүүхдүүдийн дээгүүр зурдаг тул хамгийн
дээр байх ёстой чимэглэлд зориулагдсан.

## Мод

[`add(child)`](../../reference/navkit/widget.md#widgetadd) хүүхдийг сүүлд нэмж, түүнийг буцаана; сүүлийн хүүхэд хамгийн
дээр байна. [`remove(child)`](../../reference/navkit/widget.md#widgetremove) түүнийг доорх бүх зүйлтэй нь хамт
салгана. `parent` ба `children` нь нэрнийхээ утгыг илэрхийлнэ.

```python
window = desktop.add(Window())
desktop.raise_child(window)   # reorder; never remove and re-add to raise
desktop.remove(window)
```

Хүүхдэд эцгийг нь байгуулагч дотор өгч болно: `Label(parent=dialog)`.

## Амьдралын мөчлөг: `mounted()` ба `unmounting()`

Виджет програмын модонд байх хугацаандаа *залгагдсан* (mounted) байна
([`is_mounted`](../../reference/navkit/widget.md#widgetis_mounted)).
[`mounted()`](../../reference/navkit/widget.md#widgetmounted) нь виджет нэгдмэгц (эхлээд эцэг) дуудагдана;
[`unmounting()`](../../reference/navkit/widget.md#widgetunmounting) нь гарахынх нь өмнөхөн (эхлээд хүүхдүүд). Хоёулаа
энгийн синхрон методууд.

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

Эффектүүдийг мөн `mounted()` дотор үүсгэдэг; `remove()` тэдгээрийг устгана ([Реактив утгууд](04-reactive.md)-ыг
үзнэ үү).

## Фокус

Товчнууд [`Application.focused`](../../reference/navkit/application.md#applicationfocused) руу очно. Товч авахыг
хүссэн виджет `can_focus = True` тохируулж, [`focus()`](../../reference/navkit/widget.md#widgetfocus)-ээр гарыг
авна. [`focus_next()`](../../reference/navkit/app/focus.md#focusfocus_next) нь tab дарааллын дагуу (харагдах,
фокус авах боломжтой виджетүүд модны дарааллаар) шилжинэ.

Товч эхлээд фокустай виджет рүү, дараа нь боловсруулагч `True` буцаатал түүний өвөг бүр рүү очно. Юу ч фокустай
биш бол зөвхөн үндсэн виджетэд хүрнэ.

```python
field = dialog.add(InputLine())
field.can_focus = True        # InputLine already does this
field.focus()                 # False if it cannot take focus now
assert field.focused          # computed; also the :focused state in a stylesheet
```

`can_focus`-ийг `__init__` дотор эсвэл тэмдэглэгээгээр тохируулна уу, хэзээ ч энгийн классын атрибут болгож
болохгүй: тэр нь реактив атрибутыг дарж халхална.

## Товчнууд ба хулгана

`on_key` нь [`KeyEvent`](../../reference/navkit/events.md#keyevent) авна: `name` бол товчны бүтэн нэр
(`"ctrl+shift+f6"`), `matches()` тодорхойлолтуудтай харьцуулна, `char` бол бичсэн текст, `is_printable` түүнийг
оруулах эсэхийг хэлнэ.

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

`on_mouse_click` нь [`MouseClickEvent`](../../reference/navkit/events.md#mouseclickevent)-ыг **виджетийн өөрийн
координатаар** авна. Энэ нь хөдөлгөөн ба дугуйг оролцуулан хулганы бүх мэдээлэл тул `action` ба `button`-ыг шалгана
уу. Давхар товшилт дарсны дараа нь `DoubleClickEvent` (`on_double_click`) болж ирнэ; буулгах үйлдэл `PasteEvent`
(`on_paste`) болж, товчны адил фокусын замд санал болгогдоно.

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

Урт `on_key`-ээс тушаалуудад холбосон товчнууд илүү тохиромжтой хэрэгсэл;
[Үйл явдал, тушаал ба товчнууд](05-events-commands-keys.md)-ыг үзнэ үү.

## Модал виджетүүд ба давхаргууд

[`Application.overlay(widget)`](../../reference/navkit/app/focus.md#focusoverlay) нь виджетийг үндсэн виджетийн
сүүлийн хүүхэд болгон, бүх зүйлийн дээр нэмнэ. `modal = True` виджет залгагдсан хугацаандаа бүх оролтыг авна: фокус
түүний дотор үлдэж, гадна талын товшилт юунд ч хүрэхгүй, програмын өөрийн товчны хүснэгт хойш суудаг. Түүнийг
устгахад фокус буцаж өгөгдөнө.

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

Харилцах цонх, цонх ба цэсүүд үүн дээр бүтээгдсэн; navml-ийн `Dialog.execute()` өөрийгөө давхарга болгон нэмж,
хаагдахдаа хариулна ([Харилцах цонх ба удирдлагын элементүүд](09-dialogs-and-controls.md)). Харилцах цонхны
геометр энд байгаа гарч ирэх цонхныхтой (popup) ижил шалтгаанаар холбогдсон байх ёстой.

## Курсор

Терминалын курсор зөвхөн фокусын зам дээрх виджет хүссэн газар харагдана.
[`cursor_position()`](../../reference/navkit/widget.md#widgetcursor_position) нь виджетийн өөрийн координатаар
`(x, y)` эсвэл `None` буцаана. Түүний хэлбэр бол [`caret`](../../reference/navkit/widget.md#widgetcaret) загварын
шинж чанар.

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
