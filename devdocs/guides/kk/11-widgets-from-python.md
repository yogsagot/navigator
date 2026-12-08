<!-- source: 5d5c54aadec6 -->
# Python-нан виджеттер

Белгілеу істей алатынның бәрін Python-да да істеуге болады: белгілеу тек Python кодын генерациялайды. Бұл бетте
виджеттер кодта құрылады, өзгертіледі, байланады, ізделеді, фокус алады және алынып тасталады, сонымен қатар оңай
ұрынатын ережелер қорытындыланады.

## Құру

Әр [`Widget`](../../reference/navkit/widget.md#widget) өз геометриясын және `parent` мәнін кілттік аргументтер
ретінде қабылдайды. Компонент бұған қоса өзі жариялаған әр қасиетті қабылдайды:

```python
from navkit.widget import Widget
from navml.widgets import Button, Dialog, Field, Label

root = Widget(width=80, height=24)
panel = Widget(parent=root, x=0, y=1, width=40, height=20)   # added to root
dialog = Dialog(title="Connect", buttons="ok-cancel", modal_width=50, modal_height=9)
host = Field(parent=dialog, x=2, y=2, width=46, label_text="~H~ost", label_width=8)
ok = Button("~G~o", parent=dialog, x=2, y=5, width=11, height=2, default=True)
```

Компоненттің белгілеуі құратын әр ішкі элемент конструктордан кейін бірден бар болады: `dialog.ok`, `dialog.cancel`,
`host.entry`.

## Қосу және орналастыру

`parent.add(child)` (немесе конструктордағы `parent=`) виджетті тіркейді. Экранда тұрған виджетке қосылса, ол бірден
орналастырылады және монтаждалады (mount).

Қарапайым `Widget` ата-ана өз ішкі элементтерін, қандай да бір жағы **байланбаса**, өз өлшеміне қарай орналастырады.
Ішкі элементті өзіңіз орналастыру үшін оны байлаңыз:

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

Белгілеу компонентінің (`Dialog`, `Window`) ішкі элементтері өздеріне берілгенін сақтайды: компонент ешқашан өз
ішкі элементтерін орналастырмайды.

## Өз виджетіңіз, экрансыз іске қосылған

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

- Әр `on_*` өңдеуіші -- `async def`; синхронды өңдеуіш класс жасалған кезде қабылданбайды.
- Өңдеуіш оқиғаны өңдеп болса, True қайтарады.
- Кез келген жерде жазылған реактивті атрибут оны оқыған барлық нәрсені қайта сыздырады.

## Қасиеттерді өзгерту

Реактивті атрибутқа мән беріңіз, сонда оны оқитынның бәрі соған ілеседі. Екі нәрсе қабылданбайды немесе
байқалмайды:

- **Тірі байлаудың үстінен мән беру ерекше жағдай лақтырады.** Алдымен оны `unbind()` арқылы ажыратыңыз.
- **Жинақ өзгерген болып саналуы үшін оны өзгертпей, ауыстыру керек**: `w.items = [*w.items, "new"]`, ешқашан
  `w.items.append("new")` емес.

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

`unbind()` атрибутты жол арқылы емес, оның жариялануы арқылы атайды (`Widget.width`, `Label.text`).

**Жол беретін** (yielding) байлау -- қарапайым мән беру қабылдамаудың орнына ауыстыратын әдепкі мән. Белгілеудің
аударылған жазулары осылай байланады, сондықтан `dialog.ok.text = "~S~ave"` `text: "O~K~"` үстінен жұмыс істейді:

```python
from navkit.i18n import tr
from navkit.reactive import bind
from navml.widgets import Label

caption = Label()
caption.text = bind(lambda _o: tr("~N~ame"), yielding=True)   # follows the language
caption.text = "~T~itle"                                    # allowed: replaces it
```

Виджеттің сыртқы түрі `inline_style` немесе `merge_style()` арқылы беріледі; оның `style` мәні есептелетін мән және
оған мән беруге болмайды.

## Эффектілердің орны -- `mounted()`

[`effect`](../../reference/navkit/reactive.md#effect) функцияны қазір, сосын ол оқыған нәрсе өзгерген сайын қайта
орындайды. Виджетті алып тастау оның эффектілерін жояды, сондықтан алынып, қайта қойыла алатын виджет (әр диалог
терезесі, әр терезе) оларды әр тіркелгенде орындалатын
[`mounted()`](../../reference/navkit/widget.md#widgetmounted) ішінде жариялайды. Реактивті графтан тыс кез келген
нәрсені (таймер, процесс) [`unmounting()`](../../reference/navkit/widget.md#widgetunmounting) ішінде босатыңыз.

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

Іске қосылған циклден тыс жерде өзгеріс пен эффектінің нәтижесін оқу арасында `navigator.testing` ішіндегі
`settle()` функциясын шақырыңыз.

## Виджеттерді табу

Сұрау тілі жоқ; ағаш -- қарапайым атрибуттар.

```python
def find_all(widget, kind):
    """Every widget of class *kind* under *widget*."""
    for child in widget.children:
        if isinstance(child, kind):
            yield child
        yield from find_all(child, kind)
```

| Неге жету керек | Не пайдалану керек |
|---|---|
| белгілеудегі ішкі элемент | оның `id` мәні атрибут ретінде: `dialog.ok`, `field.entry` |
| ағаш | `widget.children`, `widget.parent` |
| қолданба | `widget.application` (тіркелгенге дейін None) |
| пернетақтаны ұстап тұрған элемент | `app.focused` |
| ең үстіндегі диалог терезесі немесе мәзір | `app.modal` |
| терезелер | `desktop.windows()`, `desktop.active_window` |
| диалог терезесінің басқару элементтері | `dialog.controls()` |

`Widget.name` -- стильдер кестесіндегі `#name` селекторы сәйкестендіретін нәрсе; ол id емес.

## Фокус

[`focus()`](../../reference/navkit/widget.md#widgetfocus) виджетке пернетақтаны береді және мұны істей алғанын-алмағанын
қайтарады: виджетте `can_focus` болуы, ол көрінетін, өшірілмеген, тіркелген болуы, ал ең үстінде диалог терезесі
болса, соның ішінде болуы керек. `app.focus_next()` және `app.focus_next(reverse=True)` -- Tab және Shift+Tab.

**Фокусты көрсетілетін нәрсені өзгертетін шақырудың өзінде жылжытыңыз**, ешқашан эффектіден емес, өйткені эффект
оқиғалардың бүкіл топтамасынан кейін ғана орындалады:

```python
from navkit.widget import Widget


class Pages(Widget):
    def show_page(self, page: Widget, first: Widget) -> None:
        for child in self.children:
            child.visible = child is page
        first.focus()            # here, in this call
```

Диалог терезесі немесе терезе пернетақтаны алдымен қай басқару элементі алатынын `first_focus` арқылы айтады,
белгілеуде немесе кілттік аргумент ретінде.

## Алып тастау

`parent.remove(child)` ішкі элементті және оның астындағының бәрін демонтаждайды (unmount), олардың `unmounting()`
әдісін орындайды, эффектілерін жояды және фокус солардың ішінде болса, оны алып тастайды. Виджетті кейін қайта
қосуға болады.

```python
from navkit.widget import Widget

root = Widget(width=80, height=24)
note = Widget(parent=root)
root.remove(note)
assert note.parent is None
root.add(note)                    # back again; mounted() runs again
```

## Терезелер мен диалог терезелерін жабу

```python
async def finish(dialog, window) -> None:
    dialog.close("done")          # execute() answers "done"
    dialog.close()                # ... or None, a cancel
    window.request_close()        # as the close icon: asks first if must_ask()
    window.close()                # at once
```

Диалог терезесін немесе терезені ешқашан ата-анасынан қолмен алып тастамаңыз: `close()` оны күтіп тұрғанға жауап
береді және келесі терезені белсендіреді.

## Диалог терезелерін өңдеуіштерден іске қосу

Диалог терезесін await ететін өңдеуіш бағдарламаны қатырады: ол диалог терезесін сызатын және оған пернелерді
жеткізетін циклді ұстап тұрады. Жұмысты `spawn` арқылы бастап, қайтыңыз:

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

`spawn` үшін іске қосылған қолданба қажет; ол қолданбаға тіркелмеген виджетте ерекше жағдай лақтырады.
