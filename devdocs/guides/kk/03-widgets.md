<!-- source: 80b88576cd08 -->
# Виджеттер

[`Widget`](../../reference/navkit/widget.md#widget) -- ағаштағы тіктөртбұрыш. Ол өз ұяшықтарын өзі сызады,
пернетақтаны қабылдай алады және өзіне бағытталған тінтуір оқиғаларын алады. Экрандағының бәрі, панель жолының
жақтауынан бүкіл жұмыс үстеліне дейін, виджет болып табылады.

## Геометрия

`x`, `y`, `width` және `height` реактивті және **ата-ана виджетке қатысты**. Түбір экранның бас нүктесінде тұрады.

```python
from navkit.widget import Widget

box = Widget(x=2, y=1, width=30, height=8, name="box")
```

Қолданба әр өлшем өзгерген сайын түбірде [`layout(width, height)`](../../reference/navkit/widget.md#widgetlayout)
шақырады. Әдепкі бойынша виджет бүкіл аумақты алады да, оны еншілес виджеттеріне береді, байлауы бар жақтарды аттап өтеді.
Сондықтан **Python-нан орналастырылған виджет өз жақтарын байлайды**, оларға мән бермейді, әйтпесе алғашқы
орналасу оны ата-ана виджетпен бірдей үлкен етеді:

```python
from navkit.reactive import bind

popup.pin_rect(10, 3, 40, 12)            # fixed rectangle
overlay.fill_parent()                    # follows the parent's size
status.height = bind(lambda w: 1)        # a size of its own ...
status.pin_edges(left=0, right=0, bottom=0)  # ... and insets from the parent's edges
```

[`pin_rect()`](../../reference/navkit/widget.md#widgetpin_rect),
[`fill_parent()`](../../reference/navkit/widget.md#widgetfill_parent) және
[`pin_edges()`](../../reference/navkit/widget.md#widgetpin_edges) -- [байлаулардың](04-reactive.md) қысқа жазылуы;
кез келген басқа пішін -- өзіңіздің `bind()` байлауыңыз:

```python
sidebar.width = bind(lambda w: w.parent.width // 3)
```

Белгілеу тілінде геометрия қасиеттер мен `anchors:` түрінде жазылады, және оның бәрі байланған болады.

## Сызу

[`render(surface)`](../../reference/navkit/widget.md#widgetrender) виджетті сызады, бірақ оның еншілес виджеттерін емес.
[`Surface`](../../reference/navkit/screen.md#surface) дәл виджетті қамтиды, сондықтан `0, 0` нүктесінен бастап
сызыңыз; одан тыс жерге қол жетпейді.

```python
from navkit.screen import DOUBLE_BOX


class Frame(Widget):
    parts = ("title",)

    def render(self, surface):
        surface.draw_box(0, 0, self.width, self.height, self.style, charset=DOUBLE_BOX, fill=" ")
        caption = " Files "
        surface.draw_text((self.width - len(caption)) // 2, 0, caption, self.part_style("title"))
```

- [`fill(x, y, w, h, char, style)`](../../reference/navkit/screen.md#surfacefill) тіктөртбұрышты толтырады.
- [`draw_text(x, y, text, style, max_width)`](../../reference/navkit/screen.md#surfacedraw_text) бір жолды сызады
  және пайдаланылған ұяшықтар санын қайтарады.
- [`draw_runs(x, y, runs, max_width)`](../../reference/navkit/screen.md#surfacedraw_runs) `(text, style)` жұптары
  түрінде берілген бірнеше стильмен бір жолды сызады.
- [`draw_box(x, y, w, h, style, charset=, fill=)`](../../reference/navkit/screen.md#surfacedraw_box) жақтау сызады.

**Мәтінді `draw_text`/`draw_runs` арқылы сызыңыз, ешқашан ұяшықтап емес.** Олар иврит пен араб мәтінін, кең
таңбаларды және біріктірілетін белгілерді орналастырады, оңнан солға экранда айналы бейнелейді. Ерекшеленген әрпі
бар жазу -- бір `draw_runs` шақыруы:

```python
surface.draw_runs(1, 0, [("~", normal), ("C", hot), ("opy", normal)])
```

Түстер стильдер кестесінен алынады: виджеттің өзі үшін `self.style`, ол сызатын аталған бөлік үшін
`self.part_style("row", selected=True)` ([Стильдер кестелері](06-stylesheets.md) бетін қараңыз).
[`render_after()`](../../reference/navkit/widget.md#widgetrender_after) еншілес виджеттердің үстінен сызады, үстінде тұруы
тиіс безендіру үшін.

## Ағаш

[`add(child)`](../../reference/navkit/widget.md#widgetadd) еншілес виджетті соңына қосып, оны қайтарады; соңғысы ең
үстінде болады. [`remove(child)`](../../reference/navkit/widget.md#widgetremove) оны және оның астындағының бәрін
ажыратады. `parent` және `children` аттарынан көрініп тұрғандай.

```python
window = desktop.add(Window())
desktop.raise_child(window)   # reorder; never remove and re-add to raise
desktop.remove(window)
```

Еншілес виджетке ата-анасын конструкторда да беруге болады: `Label(parent=dialog)`.

## Өмірлік цикл: `mounted()` және `unmounting()`

Виджет қолданбаның ағашында тұрғанда *монтаждалған* (mounted) болады
([`is_mounted`](../../reference/navkit/widget.md#widgetis_mounted)).
[`mounted()`](../../reference/navkit/widget.md#widgetmounted) ол ағашқа қосылғанда шақырылады (алдымен ата-ана виджеттер);
[`unmounting()`](../../reference/navkit/widget.md#widgetunmounting) ол кетер алдында (алдымен еншілес виджеттер). Екеуі де
кәдімгі синхронды әдістер.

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

Эффектілер де `mounted()` ішінде жасалады; `remove()` оларды жояды ([Реактивті мәндер](04-reactive.md) бетін
қараңыз).

## Фокус

Пернелер [`Application.focused`](../../reference/navkit/application.md#applicationfocused) виджетіне барады.
Оларды алғысы келетін виджет `can_focus = True` орнатады және пернетақтаны
[`focus()`](../../reference/navkit/widget.md#widgetfocus) арқылы алады.
[`focus_next()`](../../reference/navkit/app/focus.md#focusfocus_next) Tab ретімен жылжиды (ағаш ретіндегі көрінетін,
фокус ала алатын виджеттер).

Перне алдымен фокустағы виджетке, содан кейін өңдеуіштердің бірі `True` қайтарғанша оның әр арғы атасына барады.
Ештеңе фокуста болмаса, ол тек түбірге жетеді.

```python
field = dialog.add(InputLine())
field.can_focus = True        # InputLine already does this
field.focus()                 # False if it cannot take focus now
assert field.focused          # computed; also the :focused state in a stylesheet
```

`can_focus` мәнін `__init__` ішінде немесе белгілеу арқылы орнатыңыз, ешқашан кәдімгі класс атрибуты ретінде емес:
ол реактивті атрибутты көлегейлеп қалады.

## Пернелер және тінтуір

`on_key` [`KeyEvent`](../../reference/navkit/events.md#keyevent) алады: `name` -- толық перне (`"ctrl+shift+f6"`),
`matches()` спецификациялармен салыстырады, `char` -- терілген мәтін, `is_printable` оны кірістіру керек пе, соны
айтады.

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

`on_mouse_click` [`MouseClickEvent`](../../reference/navkit/events.md#mouseclickevent) оқиғасын **виджеттің өз
координаттарында** алады. Бұл тінтуірдің әр хабары, жылжу мен дөңгелек те кіреді, сондықтан `action` және `button`
мәндерін тексеріңіз. Қос шерту басудан кейін `DoubleClickEvent` (`on_double_click`) болып келеді; қою `PasteEvent`
(`on_paste`) болып келеді және перне сияқты фокус жолына ұсынылады.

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

Пәрмендерге байланған пернелер ұзын `on_key` әдісінен жақсырақ құрал;
[Оқиғалар, пәрмендер және пернелер](05-events-commands-keys.md) бетін қараңыз.

## Модальды виджеттер және қабаттамалар

[`Application.overlay(widget)`](../../reference/navkit/app/focus.md#focusoverlay) виджетті түбірдің соңғы еншілес виджеті
ретінде, бәрінің үстіне қосады. `modal = True` виджеті монтаждалып тұрғанда барлық енгізуді алады: фокус оның ішінде
қалады, одан тыс шертулер ешнәрсеге жетпейді, ал қолданбаның өз пернелер кестесі шетке шығады. Оны алып тастау
фокусты кері қайтарады.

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

Диалог терезелері, терезелер мен мәзірлер осының үстіне құрылған; navml-дің `Dialog.execute()` әдісі өзін қабаттама
ретінде қосады және жабылғанда жауап береді ([Диалог терезелері және басқару
элементтері](09-dialogs-and-controls.md)). Диалог терезесінің геометриясы осындағы қалқымалы терезенікі сияқты
себеппен байлануы тиіс.

## Меңзер

Терминал меңзері фокус жолындағы виджет сұраған жерде ғана көрсетіледі.
[`cursor_position()`](../../reference/navkit/widget.md#widgetcursor_position) виджеттің өз координаттарындағы
`(x, y)` мәнін немесе `None` қайтарады. Оның пішіні -- [`caret`](../../reference/navkit/widget.md#widgetcaret) стиль
қасиеті.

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
