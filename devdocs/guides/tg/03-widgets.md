<!-- source: 80b88576cd08 -->
# Виҷетҳо

[`Widget`](../../reference/navkit/widget.md#widget) росткунҷаест дар дарахт. Он ҳуҷайраҳои худро мекашад, метавонад
клавиатураро гирад ва ҳодисаҳои мушро, ки ба он нигаронида шудаанд, қабул мекунад. Ҳама чизи экран, аз чаҳорчӯбаи
сатри панел то тамоми мизи корӣ, виҷет аст.

## Геометрия

`x`, `y`, `width` ва `height` реактивӣ ва **нисбат ба волид** мебошанд. Реша дар ибтидои координатаҳои экран ҷой
дорад.

```python
from navkit.widget import Widget

box = Widget(x=2, y=1, width=30, height=8, name="box")
```

Барнома ҳангоми ҳар тағйири андоза [`layout(width, height)`](../../reference/navkit/widget.md#widgetlayout)-ро барои
реша даъват мекунад. Ба таври пешфарз виҷет тамоми майдонро мегирад ва онро ба фарзандонаш медиҳад ва аз ҳар тарафе,
ки пайвастан дорад, мегузарад. Бинобар ин **виҷете, ки аз Python ҷойгир карда мешавад, тарафҳояшро мепайвандад**, на
таъин мекунад, вагарна ҷойгиркунии аввал онро ба андозаи волидаш калон мекунад:

```python
from navkit.reactive import bind

popup.pin_rect(10, 3, 40, 12)            # fixed rectangle
overlay.fill_parent()                    # follows the parent's size
status.height = bind(lambda w: 1)        # a size of its own ...
status.pin_edges(left=0, right=0, bottom=0)  # ... and insets from the parent's edges
```

[`pin_rect()`](../../reference/navkit/widget.md#widgetpin_rect),
[`fill_parent()`](../../reference/navkit/widget.md#widgetfill_parent) ва
[`pin_edges()`](../../reference/navkit/widget.md#widgetpin_edges) шаклҳои кӯтоҳи [пайвастанҳо](04-reactive.md)
мебошанд; ҳар шакли дигар `bind()`-и худи шумост:

```python
sidebar.width = bind(lambda w: w.parent.width // 3)
```

Дар нишонагузорӣ геометрия ҳамчун хосиятҳо ва `anchors:` навишта мешавад ва ҳамааш пайваст аст.

## Кашидан

[`render(surface)`](../../reference/navkit/widget.md#widgetrender) виҷетро мекашад, вале фарзандонашро не.
[`Surface`](../../reference/navkit/screen.md#surface) айнан виҷетро фаро мегирад, бинобар ин аз `0, 0` кашед; ба
берун аз он расидан ғайриимкон аст.

```python
from navkit.screen import DOUBLE_BOX


class Frame(Widget):
    parts = ("title",)

    def render(self, surface):
        surface.draw_box(0, 0, self.width, self.height, self.style, charset=DOUBLE_BOX, fill=" ")
        caption = " Files "
        surface.draw_text((self.width - len(caption)) // 2, 0, caption, self.part_style("title"))
```

- [`fill(x, y, w, h, char, style)`](../../reference/navkit/screen.md#surfacefill) росткунҷаро пур мекунад.
- [`draw_text(x, y, text, style, max_width)`](../../reference/navkit/screen.md#surfacedraw_text) як сатрро мекашад
  ва шумораи ҳуҷайраҳои истифодашударо бармегардонад.
- [`draw_runs(x, y, runs, max_width)`](../../reference/navkit/screen.md#surfacedraw_runs) як сатрро бо якчанд
  услуб мекашад, ки ҳамчун ҷуфтҳои `(text, style)` дода мешаванд.
- [`draw_box(x, y, w, h, style, charset=, fill=)`](../../reference/navkit/screen.md#surfacedraw_box) чаҳорчӯба
  мекашад.

**Матнро бо `draw_text`/`draw_runs` кашед, ҳеҷ гоҳ ҳуҷайра ба ҳуҷайра.** Онҳо матни ибрӣ ва арабӣ, аломатҳои паҳн ва
аломатҳои омехташавандаро ҷойгир мекунанд ва дар экрани аз рост ба чап инъикос мекунанд. Сарлавҳа бо ҳарфи
равшаншуда як даъвати `draw_runs` аст:

```python
surface.draw_runs(1, 0, [("~", normal), ("C", hot), ("opy", normal)])
```

Рангҳо аз ҷадвали услубҳо меоянд: `self.style` барои виҷет, `self.part_style("row", selected=True)` барои қисми
номдоре, ки он мекашад (нигаред ба [Ҷадвалҳои услубҳо](06-stylesheets.md)).
[`render_after()`](../../reference/navkit/widget.md#widgetrender_after) болои фарзандон мекашад, барои ороише, ки
бояд дар боло бошад.

## Дарахт

[`add(child)`](../../reference/navkit/widget.md#widgetadd) фарзандро ба охир илова мекунад ва бармегардонад; фарзанди
охирин дар боло аст. [`remove(child)`](../../reference/navkit/widget.md#widgetremove) онро бо ҳама чизи зераш ҷудо
мекунад. `parent` ва `children` ҳамон чизе мебошанд, ки номашон мегӯяд.

```python
window = desktop.add(Window())
desktop.raise_child(window)   # reorder; never remove and re-add to raise
desktop.remove(window)
```

Волиди фарзандро дар конструктор низ додан мумкин аст: `Label(parent=dialog)`.

## Давраи ҳаёт: `mounted()` ва `unmounting()`

Виҷет то он даме ки дар дарахти барнома аст, *васлшуда* ҳисоб мешавад
([`is_mounted`](../../reference/navkit/widget.md#widgetis_mounted)).
[`mounted()`](../../reference/navkit/widget.md#widgetmounted) вақте даъват мешавад, ки он ҳамроҳ мешавад (аввал
волидон); [`unmounting()`](../../reference/navkit/widget.md#widgetunmounting) каме пеш аз рафтанаш (аввал
фарзандон). Ҳар ду методҳои оддии синхронӣ мебошанд.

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

Эффектҳо низ дар `mounted()` сохта мешаванд; `remove()` онҳоро нест мекунад (нигаред ба
[Қиматҳои реактивӣ](04-reactive.md)).

## Фокус

Тугмаҳо ба [`Application.focused`](../../reference/navkit/application.md#applicationfocused) мераванд. Виҷете, ки
онҳоро мехоҳад, `can_focus = True` таъин мекунад ва клавиатураро бо
[`focus()`](../../reference/navkit/widget.md#widgetfocus) мегирад.
[`focus_next()`](../../reference/navkit/app/focus.md#focusfocus_next) бо тартиби Tab ҳаракат мекунад (виҷетҳои
намоён ва фокусгиранда бо тартиби дарахт).

Тугма аввал ба виҷети фокусдор меравад, баъд ба ҳар яке аз аҷдодонаш, то он даме ки коркардкунандае `True`
баргардонад. Вақте ки ҳеҷ чиз фокус надорад, он танҳо ба реша мерасад.

```python
field = dialog.add(InputLine())
field.can_focus = True        # InputLine already does this
field.focus()                 # False if it cannot take focus now
assert field.focused          # computed; also the :focused state in a stylesheet
```

`can_focus`-ро дар `__init__` ё бо нишонагузорӣ таъин кунед, ҳеҷ гоҳ ҳамчун атрибути оддии синф: он атрибути
реактивиро пинҳон мекард.

## Тугмаҳо ва муш

`on_key` [`KeyEvent`](../../reference/navkit/events.md#keyevent) мегирад: `name` тамоми тугма аст
(`"ctrl+shift+f6"`), `matches()` бо тавсифҳо муқоиса мекунад, `char` матни воридшуда аст, `is_printable` мегӯяд,
ки оё онро бояд дарҷ кард.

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

`on_mouse_click` [`MouseClickEvent`](../../reference/navkit/events.md#mouseclickevent)-ро дар **координатаҳои худи
виҷет** мегирад. Ин ҳар гузориши муш аст, аз ҷумла ҳаракатҳо ва чархак, бинобар ин `action` ва `button`-ро санҷед.
Дукарата пахш кардан ҳамчун `DoubleClickEvent` (`on_double_click`) пас аз пахши худ меояд; гузоштан (paste) ҳамчун
`PasteEvent` (`on_paste`), ки мисли тугма ба роҳи фокус пешниҳод мешавад.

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

Тугмаҳое, ки ба фармонҳо пайваст шудаанд, аз `on_key`-и дароз беҳтаранд; нигаред ба
[Ҳодисаҳо, фармонҳо ва тугмаҳо](05-events-commands-keys.md).

## Виҷетҳои модалӣ ва қабатҳои болоӣ

[`Application.overlay(widget)`](../../reference/navkit/app/focus.md#focusoverlay) виҷетро ҳамчун фарзанди охирини
реша, болои ҳама чиз, илова мекунад. Виҷети дорои `modal = True` то он даме ки васл аст, тамоми вурудро мегирад:
фокус дар дохили он мемонад, пахшҳо дар берун ба ҳеҷ чиз намерасанд ва ҷадвали тугмаҳои худи барнома канор
меистад. Хориҷ кардани он фокусро бармегардонад.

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

Равзанаҳои гуфтугӯ, тирезаҳо ва менюҳо бар ҳамин сохта шудаанд; `Dialog.execute()`-и navml худро ҳамчун қабати болоӣ
илова мекунад ва ҳангоми пӯшиданаш ҷавоб медиҳад ([Равзанаҳои гуфтугӯ ва унсурҳои идоракунӣ](09-dialogs-and-controls.md)).
Геометрияи равзанаи гуфтугӯ бояд бо ҳамон сабаб пайваст бошад, ки геометрияи равзанаи поп-ап дар ин ҷо.

## Курсор

Курсори терминал танҳо дар ҷое нишон дода мешавад, ки виҷете дар роҳи фокус онро талаб мекунад.
[`cursor_position()`](../../reference/navkit/widget.md#widgetcursor_position) `(x, y)`-ро дар координатаҳои худи
виҷет бармегардонад ё `None`. Шакли онро хосияти услуби [`caret`](../../reference/navkit/widget.md#widgetcaret)
муайян мекунад.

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
