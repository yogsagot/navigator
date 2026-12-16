<!-- source: 2c764be8188a -->
# TabStrip

Өтмөктөрдүн катары, ар бир документке бирден, ар биринин өз жабуу белгиси менен: редактор терезеси өз текстинин үстүндө көрсөткөн нерсе. [TabView](tab-view.md) виджетинен айырмаланып, ал эч кандай барактарга ээ эмес. Ал аталыштарды кармайт жана чычкан эмне сураганын окуялар аркылуу айтат; ал турган терезе өз документтерин которот, жабат жана иретин өзгөртөт.

![Үч өтмөктөн турган катары бар терезе, экинчиси сакталбаган деп белгиленген](../../en/widgets/shots/tab-strip.svg)

## Белгилөөдө

`items` -- Python'дон коюлган `TabItem` жазууларынын кортежи; белгилөө тилкени жайгаштырат жана анын окуяларын иштетет.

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

## Python'до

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

## Касиеттер

| Касиет | Демейки | Эмне |
|---|---|---|
| `items` | `()` | Өтмөктөр, солдон оңго, `TabItem` түрүндө. Өзгөртүү үчүн кортежди алмаштырыңыз. |
| `current` | `-1` | Учурдагы өтмөктүн индекси; эч бири болбосо `-1`. |
| `first` | `0` | Көрүнүп турган биринчи өтмөк, өз кеңдигине батпаган узун катар үчүн. |

`TabItem` -- бул `caption`, `marked` (сакталбаган: аттын алдында `☼`) жана `tooltip`.

Бөлүктөр: `::tab` (учурдагысында `:selected`), `::close`, `::mark`, `::arrow`.

| Метод | Эмне кылат |
|---|---|
| `reveal(index)` | *index* өтмөгү көрүнгүдөй жылдырат |
| `scroll(delta)` | Катарды *delta* өтмөккө жылдырат |
| `tab_at(x)` | *x* мамычасынын астындагы өтмөк |

## Окуялар

| Окуя | Качан | Иштеткич |
|---|---|---|
| `TabSelected(index)` | Өтмөк басылганда | `on_tab_selected` |
| `TabClosing(index)` | Анын `×` белгиси чыкылдатылганда | `on_tab_closing` |
| `TabMoved(old, new)` | Кармалган өтмөк кошунасынын жарымынан ары сүйрөлгөндө | `on_tab_moved` |

Оң баскыч менен чыкылдатуу *Жабуу*, *Баарын жабуу* жана *Калгандарын жабуу* пункттары бар менюну ачат, алар `CloseTab`, `CloseAllTabs` жана `CloseOtherTabs` буйруктарын (`navml.widgets.tab_strip.commands`) тилкеден сыртка карай сурашат: аларды терезе иштетет. Дөңгөлөк жана жебелер кеңдигине батпаган узун катарды жылдырат.

## Ошондой эле караңыз

- [`TabStrip` китепкананын маалымдамасында](../../../reference/navml/widgets/tab_strip/tab_strip.md#tabstrip)
- [TabView](tab-view.md), [WindowStrip](window-strip.md), [Window](window.md)
- [Окуялар, буйруктар жана баскычтар](../05-events-commands-keys.md)
