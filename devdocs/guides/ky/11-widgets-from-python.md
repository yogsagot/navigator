<!-- source: 5d5c54aadec6 -->
# Виджеттер Python'до

Белгилөө жасай алган нерсенин баарын Python'до жасоого болот: белгилөө болгону Python кодун түзөт. Бул баракта
виджеттер коддо түзүлөт, өзгөртүлөт, байланыштырылат, табылат, фокус алат жана алынып салынат, акырында көп ката
кетирилүүчү эрежелер келтирилет.

## Түзүү

Ар бир [`Widget`](../../reference/navkit/widget.md#widget) өзүнүн геометриясын жана `parent` маанисин аталган
аргументтер катары алат. Компонент ошондой эле өзү жарыялаган ар бир касиетти алат:

```python
from navkit.widget import Widget
from navml.widgets import Button, Dialog, Field, Label

root = Widget(width=80, height=24)
panel = Widget(parent=root, x=0, y=1, width=40, height=20)   # added to root
dialog = Dialog(title="Connect", buttons="ok-cancel", modal_width=50, modal_height=9)
host = Field(parent=dialog, x=2, y=2, width=46, label_text="~H~ost", label_width=8)
ok = Button("~G~o", parent=dialog, x=2, y=5, width=11, height=2, default=True)
```

Компоненттин белгилөөсү түзгөн ар бир бала виджет конструктордон кийин эле даяр: `dialog.ok`, `dialog.cancel`,
`host.entry`.

## Кошуу жана жайгаштыруу

`parent.add(child)` (же конструктордогу `parent=`) виджетти тиркейт. Экранда турган виджетке кошулса, ал дароо
жайгаштырылат жана орнотулат.

Жөнөкөй `Widget` ата-эне виджет өз балдарын, алардын бир тарабы **байланыштырылбаса**, өз өлчөмүнө жайгаштырат.
Бала виджетти өзүңүз жайгаштыруу үчүн аны байланыштырыңыз:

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

Белгилөө компонентинин (`Dialog`, `Window`) балдары аларга берилгенди сакташат: компонент эч качан өз балдарын
жайгаштырбайт.

## Өз виджетиңиз, экрансыз иштетилген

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

- Ар бир `on_*` иштеткичи `async def`; синхрондуу иштеткич класс түзүлгөндө четке кагылат.
- Иштеткич окуяны иштетип бүтсө, True кайтарат.
- Каалаган жерде жазылган реактивдүү атрибут аны окуган нерсенин баарын кайра тартат.

## Касиеттерди өзгөртүү

Реактивдүү атрибутка маани ыйгарыңыз, аны окуган нерсенин баары ага ылайыкташат. Эки нерсе четке кагылат же байкалбай
калат:

- **Тирүү байланыштын үстүнөн маани ыйгаруу өзгөчө кырдаал чыгарат.** Адегенде `unbind()` менен байланышты үзүңүз.
- **Коллекция өзгөрдү деп эсептелиши үчүн аны ичинен өзгөртпөй, алмаштыруу керек**: `w.items = [*w.items, "new"]`,
  эч качан `w.items.append("new")` эмес.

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

`unbind()` атрибутту сап менен эмес, анын жарыяланышы менен атайт (`Widget.width`, `Label.text`).

**Жол берүүчү** (yielding) байланыштыруу — бул жөнөкөй ыйгаруу четке кагылбай, аны алмаштыра турган демейки маани.
Белгилөөнүн которулган аталыштары ушундай байланыштырылат, ошондуктан `dialog.ok.text = "~S~ave"` `text: "O~K~"`
үстүнөн иштейт:

```python
from navkit.i18n import tr
from navkit.reactive import bind
from navml.widgets import Label

caption = Label()
caption.text = bind(lambda _o: tr("~N~ame"), yielding=True)   # follows the language
caption.text = "~T~itle"                                    # allowed: replaces it
```

Виджеттин көрүнүшү `inline_style` же `merge_style()` менен жазылат; анын `style` касиети эсептелүүчү маани, ага маани
ыйгарууга болбойт.

## Эффекттер `mounted()` ичинде болот

[`effect`](../../reference/navkit/reactive.md#effect) функцияны дароо жана ал окуган нерсе өзгөргөн сайын кайра
иштетет. Виджетти алып салуу анын эффекттерин жок кылат, ошондуктан алынып, кайра коюла турган виджет (ар бир
диалог, ар бир терезе) аларды ар бир тиркелгенде иштей турган
[`mounted()`](../../reference/navkit/widget.md#widgetmounted) ичинде жарыялайт. Реактивдүү графтан тышкаркы нерсени
(таймерди, процессти) [`unmounting()`](../../reference/navkit/widget.md#widgetunmounting) ичинде бошотуңуз.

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

Иштеп жаткан циклден тышкары, өзгөртүү менен эффекттин натыйжасын окуунун ортосунда `navigator.testing` модулундагы
`settle()` функциясын чакырыңыз.

## Виджеттерди табуу

Суроо тили жок; дарак — жөнөкөй атрибуттар.

```python
def find_all(widget, kind):
    """Every widget of class *kind* under *widget*."""
    for child in widget.children:
        if isinstance(child, kind):
            yield child
        yield from find_all(child, kind)
```

| Эмнеге жетүү | Эмнени колдонуу |
|---|---|
| белгилөөнүн бала виджети | анын `id` атрибут катары: `dialog.ok`, `field.entry` |
| дарак | `widget.children`, `widget.parent` |
| тиркеме | `widget.application` (тиркелгенге чейин None) |
| клавиатурага ээ виджет | `app.focused` |
| эң үстүдөгү диалог же меню | `app.modal` |
| терезелер | `desktop.windows()`, `desktop.active_window` |
| диалогдун башкаруу элементтери | `dialog.controls()` |

`Widget.name` — стилдер таблицасындагы `#name` селектору дал келтире турган нерсе; ал id эмес.

## Фокус

[`focus()`](../../reference/navkit/widget.md#widgetfocus) виджетке клавиатураны берет жана бере алганын же албаганын
кайтарат: виджетте `can_focus` болушу, ал көрүнүп турушу, өчүрүлбөгөн, тиркелген жана эң үстүдө диалог болсо, анын
ичинде болушу керек. `app.focus_next()` жана `app.focus_next(reverse=True)` — бул Tab жана Shift+Tab.

**Фокусту көрсөтүлгөн нерсени өзгөрткөн ошол эле чакырууда жылдырыңыз**, эч качан эффекттен эмес, анткени эффект
окуялардын бүт пакетинен кийин гана иштейт:

```python
from navkit.widget import Widget


class Pages(Widget):
    def show_page(self, page: Widget, first: Widget) -> None:
        for child in self.children:
            child.visible = child is page
        first.focus()            # here, in this call
```

Диалог же терезе клавиатураны биринчи кайсы башкаруу элементи аларын `first_focus` менен — белгилөөдө же аталган
аргумент катары — айтат.

## Алып салуу

`parent.remove(child)` бала виджетти жана анын астындагы баарын алып салат, алардын `unmounting()` методун иштетет,
эффекттерин жок кылат жана фокус алардын ичинде болсо, аны алып салат. Виджетти кийинчерээк кайра кошууга болот.

```python
from navkit.widget import Widget

root = Widget(width=80, height=24)
note = Widget(parent=root)
root.remove(note)
assert note.parent is None
root.add(note)                    # back again; mounted() runs again
```

## Терезелерди жана диалогдорду жабуу

```python
async def finish(dialog, window) -> None:
    dialog.close("done")          # execute() answers "done"
    dialog.close()                # ... or None, a cancel
    window.request_close()        # as the close icon: asks first if must_ask()
    window.close()                # at once
```

Диалогду же терезени эч качан ата-энесинен кол менен алып салбаңыз: `close()` ошондой эле аны күтүп жаткан кодго
жооп берет жана кийинки терезени активдүү кылат.

## Иштеткичтерден диалогдорду баштоо

Диалогду күткөн иштеткич программаны тоңдуруп салат: ал диалогду тарта турган жана анын баскычтарын жеткире турган
циклди кармап турат. Ишти `spawn` менен баштап, кайтыңыз:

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

`spawn` иштеп жаткан тиркемени талап кылат; тиркемеге тиркелбеген виджетте ал өзгөчө кырдаал чыгарат.
