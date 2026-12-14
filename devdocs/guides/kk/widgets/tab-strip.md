<!-- source: 2c764be8188a -->
# TabStrip

Қойындылар қатары, әр құжатқа бір қойынды, әрқайсысының өз жабу белгісі бар: редактор терезесі өз мәтінінің
үстінде көрсететін нәрсе. [TabView](tab-view.md)-ден айырмашылығы, оның беттері жоқ. Ол жазуларды ұстайды және
тінтуірдің не сұрағанын оқиғалар арқылы айтады; ол тұрған терезе өз құжаттарын ауыстырады, жабады және ретін
өзгертеді.

![Үш қойындыдан тұратын қатары бар терезе, екіншісі сақталмаған деп белгіленген](../../en/widgets/shots/tab-strip.svg)

## Белгілеуде

`items` -- Python-нан орнатылатын `TabItem`-дер кортежі; белгілеу жолақты орналастырады және оның оқиғаларын
өңдейді.

```nml
from navml.widgets.tab_strip import TabStrip
from navml.widgets.window import Window

#: Several documents, a tab each.
DocumentsWindow(Window):
    title: "Documents"

    TabStrip:
        id: tabs
        x: 1
        y: 1
        height: 1
        anchors:
            right: 1
```

```python
# documents_window.py
from navml.widgets.tab_strip import TabClosing, TabItem, TabMoved, TabSelected
from navml.widgets.window import Window


class DocumentsWindow(Window):
    def show(self, names: list[str]) -> None:
        self.tabs.items = tuple(TabItem(name) for name in names)
        self.tabs.current = 0

    async def on_tabs_tab_selected(self, event: TabSelected) -> bool:
        self.tabs.current = event.index         # the strip only asks; the window decides
        return True

    async def on_tabs_tab_closing(self, event: TabClosing) -> bool:
        items = list(self.tabs.items)
        del items[event.index]
        self.tabs.items = tuple(items)          # a new tuple: a changed one would not count
        self.tabs.current = min(self.tabs.current, len(items) - 1)
        return True

    async def on_tabs_tab_moved(self, event: TabMoved) -> bool:
        items = list(self.tabs.items)
        items.insert(event.new, items.pop(event.old))
        self.tabs.items = tuple(items)
        self.tabs.current = event.new
        return True
```

## Python-да

<!-- shot: 52x7 -->
```python
from navml.widgets.tab_strip import TabItem, TabStrip
from navml.widgets.window import Window


def example() -> Window:
    window = Window(x=1, y=0, width=50, height=6, title="Documents")
    strip = TabStrip(parent=window, x=1, y=1, width=48, height=1)
    strip.items = (
        TabItem("main.py"),
        TabItem("README.md", marked=True, tooltip="Not saved"),
        TabItem("setup.cfg"),
    )
    strip.current = 1
    return window
```

## Қасиеттер

| Қасиет | Әдепкі | Бұл не |
|---|---|---|
| `items` | `()` | `TabItem` түріндегі қойындылар, солдан оңға. Өзгерту үшін кортежді ауыстырыңыз. |
| `current` | `-1` | Ағымдағы қойындының индексі; ешқайсысы болмаса `-1`. |
| `first` | `0` | Көрінетін бірінші қойынды, еніне сыймайтын ұзын қатар үшін. |

`TabItem` -- `caption`, `marked` (сақталмаған: атаудың алдында `☼`) және `tooltip`.

Бөліктер: `::tab` (ағымдағысында `:selected`), `::close`, `::mark`, `::arrow`.

| Әдіс | Не істейді |
|---|---|
| `reveal(index)` | *index* қойындысы көрінетіндей айналдырады |
| `scroll(delta)` | Қатарды *delta* қойындыға жылжытады |
| `tab_at(x)` | *x* бағанының астындағы қойынды |

## Оқиғалар

| Оқиға | Қашан | Өңдеуіш |
|---|---|---|
| `TabSelected(index)` | Қойынды басылды | `on_tab_selected` |
| `TabClosing(index)` | Оның `×` белгісі шертілді | `on_tab_closing` |
| `TabMoved(old, new)` | Ұсталған қойынды көршісінің жартысынан әрі сүйрелді | `on_tab_moved` |

Оң жақ шерту *Жабу*, *Барлығын жабу* және *Қалғанын жабу* пункттері бар мәзірді ашады, олар
`CloseTab`, `CloseAllTabs` және `CloseOtherTabs` пәрмендерін (`navml.widgets.tab_strip.commands`) жолақтан сыртқа
қарай сұрайды: оларды терезе өңдейді. Дөңгелек пен көрсеткілер еніне сыймайтын ұзын қатарды айналдырады.

## Сондай-ақ қараңыз

- [`TabStrip` кітапхана анықтамалығында](../../../reference/navml/widgets/tab_strip/tab_strip.md#tabstrip)
- [TabView](tab-view.md), [WindowStrip](window-strip.md), [Window](window.md)
- [Оқиғалар, пәрмендер және пернелер](../05-events-commands-keys.md)
