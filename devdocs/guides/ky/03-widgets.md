<!-- source: 80b88576cd08 -->
# Виджеттер

[`Widget`](../../reference/navkit/widget.md#widget) - дарактагы тик бурчтук. Ал өз уячаларын өзү тартат, клавиатураны ала алат жана өзүнө багытталган чычкан окуяларын кабыл алат. Экрандагы бардык нерсе, панель сабынын алкагынан бүтүндөй иш тактага чейин, виджет болуп саналат.

## Геометрия

`x`, `y`, `width` жана `height` - реактивдүү жана **ата-виджетке салыштырмалуу**. Тамыр экрандын башталыш чекитинде турат.

```python
from navkit.widget import Widget

box = Widget(x=2, y=1, width=30, height=8, name="box")
```

Тиркеме ар бир өлчөм өзгөргөндө тамырда [`layout(width, height)`](../../reference/navkit/widget.md#widgetlayout) чакырат. Демейки боюнча виджет бүт аянтты ээлеп, аны балдарына берет, байланыштыруусу бар тараптарды айланып өтөт. Ошондуктан **Python'дон жайгаштырылган виджет өз тараптарын байланыштырат**, аларга маани ыйгарбайт, болбосо биринчи эле жайгаштыруу аны ата-виджеттей чоң кылып коёт:

```python
from navkit.reactive import bind

popup.pin_rect(10, 3, 40, 12)            # fixed rectangle
overlay.fill_parent()                    # follows the parent's size
status.height = bind(lambda w: 1)        # a size of its own ...
status.pin_edges(left=0, right=0, bottom=0)  # ... and insets from the parent's edges
```

[`pin_rect()`](../../reference/navkit/widget.md#widgetpin_rect), [`fill_parent()`](../../reference/navkit/widget.md#widgetfill_parent) жана [`pin_edges()`](../../reference/navkit/widget.md#widgetpin_edges) - [байланыштыруулардын](04-reactive.md) кыска жазылыштары; башка ар кандай форма - сиздин өз `bind()` чакыруңуз:

```python
sidebar.width = bind(lambda w: w.parent.width // 3)
```

Белгилөөдө геометрия касиеттер жана `anchors:` менен жазылат, жана анын баары байланыштырылган.

## Тартуу

[`render(surface)`](../../reference/navkit/widget.md#widgetrender) виджетти тартат, бирок анын балдарын эмес. [`Surface`](../../reference/navkit/screen.md#surface) виджетти так камтыйт, ошондуктан `0, 0` чекитинен баштап тартыңыз; сырттагы эч нерсеге жетүүгө болбойт.

```python
from navkit.screen import DOUBLE_BOX


class Frame(Widget):
    parts = ("title",)

    def render(self, surface):
        surface.draw_box(0, 0, self.width, self.height, self.style, charset=DOUBLE_BOX, fill=" ")
        caption = " Files "
        surface.draw_text((self.width - len(caption)) // 2, 0, caption, self.part_style("title"))
```

- [`fill(x, y, w, h, char, style)`](../../reference/navkit/screen.md#surfacefill) тик бурчтукту толтурат.
- [`draw_text(x, y, text, style, max_width)`](../../reference/navkit/screen.md#surfacedraw_text) бир сапты тартат жана колдонулган уячалардын санын кайтарат.
- [`draw_runs(x, y, runs, max_width)`](../../reference/navkit/screen.md#surfacedraw_runs) бир сапты бир нече стилде тартат, алар `(text, style)` жуптары менен берилет.
- [`draw_box(x, y, w, h, style, charset=, fill=)`](../../reference/navkit/screen.md#surfacedraw_box) алкак тартат.

**Текстти `draw_text`/`draw_runs` менен тартыңыз, эч качан бир-бир уячадан эмес.** Алар иврит жана араб тексттерин, кенен белгилерди жана бириктирүүчү белгилерди жайгаштырат, оңдон солго экранда күзгүдөй чагылдырат. Бөлүнүп көрсөтүлгөн тамгасы бар жазуу - бир `draw_runs` чакыруусу:

```python
surface.draw_runs(1, 0, [("~", normal), ("C", hot), ("opy", normal)])
```

Түстөр стилдер таблицасынан келет: виджет үчүн `self.style`, ал тарткан аталган бөлүк үчүн `self.part_style("row", selected=True)` (караңыз: [Стилдер таблицалары](06-stylesheets.md)). [`render_after()`](../../reference/navkit/widget.md#widgetrender_after) балдардын үстүнөн тартат - үстүндө турушу керек болгон жасалгалар үчүн.

## Дарак

[`add(child)`](../../reference/navkit/widget.md#widgetadd) бала-виджетти аягына кошуп, аны кайтарат; акыркы бала эң үстүндө турат. [`remove(child)`](../../reference/navkit/widget.md#widgetremove) аны жана анын астындагылардын баарын ажыратат. `parent` жана `children` аттары айткандай эле.

```python
window = desktop.add(Window())
desktop.raise_child(window)   # reorder; never remove and re-add to raise
desktop.remove(window)
```

Бала-виджетке ата-виджетин конструкторда да берсе болот: `Label(parent=dialog)`.

## Жашоо цикли: `mounted()` жана `unmounting()`

Виджет тиркеменин дарагында турганда *орнотулган* болот ([`is_mounted`](../../reference/navkit/widget.md#widgetis_mounted)). [`mounted()`](../../reference/navkit/widget.md#widgetmounted) ал даракка кошулганда чакырылат (адегенде ата-виджеттер); [`unmounting()`](../../reference/navkit/widget.md#widgetunmounting) - ал чыгып кетер алдында (адегенде балдар). Экөө тең жөнөкөй синхрондук методдор.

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

Эффекттер да `mounted()` ичинде түзүлөт; `remove()` аларды жок кылат (караңыз: [Реактивдүү маанилер](04-reactive.md)).

## Фокус

Баскычтар [`Application.focused`](../../reference/navkit/application.md#applicationfocused) виджетине барат. Аларды алгысы келген виджет `can_focus = True` коёт жана клавиатураны [`focus()`](../../reference/navkit/widget.md#widgetfocus) менен алат. [`focus_next()`](../../reference/navkit/app/focus.md#focusfocus_next) Tab тартиби боюнча жылат (дарак тартибиндеги көрүнүп турган, фокус ала алган виджеттер).

Баскыч адегенде фокустагы виджетке, анан анын ар бир ата-бабасына, кайсы бир иштеткич `True` кайтарганга чейин барат. Эч нерсе фокуста болбосо, ал тамырга гана жетет.

```python
field = dialog.add(InputLine())
field.can_focus = True        # InputLine already does this
field.focus()                 # False if it cannot take focus now
assert field.focused          # computed; also the :focused state in a stylesheet
```

`can_focus` маанисин `__init__` ичинде же белгилөө менен коюңуз, эч качан жөнөкөй класс атрибуту катары эмес: ал реактивдүү атрибутту жаап калат.

## Баскычтар жана чычкан

`on_key` [`KeyEvent`](../../reference/navkit/events.md#keyevent) алат: `name` - толук баскыч (`"ctrl+shift+f6"`), `matches()` спецификациялар менен салыштырат, `char` - терилген текст, `is_printable` аны киргизүү керекпи же жокпу айтат.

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

`on_mouse_click` [`MouseClickEvent`](../../reference/navkit/events.md#mouseclickevent) окуясын **виджеттин өз координаттарында** алат. Бул чычкандын ар бир билдирүүсү, кыймылдар жана дөңгөлөк да кошо, ошондуктан `action` жана `button` текшериңиз. Кош чыкылдатуу басылгандан кийин `DoubleClickEvent` (`on_double_click`) болуп келет; чаптоо - `PasteEvent` (`on_paste`) болуп, баскыч сыяктуу фокус жолуна сунушталат.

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

Буйруктарга байланган баскычтар узун `on_key` караганда жакшыраак курал; караңыз: [Окуялар, буйруктар жана баскычтар](05-events-commands-keys.md).

## Модалдык виджеттер жана оверлейлер

[`Application.overlay(widget)`](../../reference/navkit/app/focus.md#focusoverlay) виджетти тамырдын акыркы баласы катары, баарынын үстүнө кошот. `modal = True` болгон виджет орнотулуп турганда бардык киргизүүнү алат: фокус анын ичинде калат, сырттагы чыкылдатуулар эч нерсеге жетпейт, тиркеменин өз баскычтар таблицасы четке чыгат. Аны алып салуу фокусту кайра кайтарат.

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

Диалогдор, терезелер жана менюлар ушунун үстүнө курулган; navml'дин `Dialog.execute()` методу өзүн оверлей катары кошот жана жабылганда жооп берет ([Диалогдор жана башкаруу элементтери](09-dialogs-and-controls.md)). Диалогдун геометриясы бул жердеги калкыма терезеникиндей эле себеп менен байланыштырылышы керек.

## Курсор

Терминалдын курсору фокус жолундагы виджет аны сураган жерде гана көрсөтүлөт. [`cursor_position()`](../../reference/navkit/widget.md#widgetcursor_position) виджеттин өз координаттарындагы `(x, y)` же `None` кайтарат. Анын формасы - [`caret`](../../reference/navkit/widget.md#widgetcaret) стиль касиети.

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
