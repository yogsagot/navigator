<!-- source: 2c764be8188a -->
# TabStrip

ჩანართების მწკრივი, თითო ჩანართი თითო დოკუმენტზე, თითოეული საკუთარი დახურვის ნიშნით: ის, რასაც რედაქტორის ფანჯარა
თავისი ტექსტის ზემოთ აჩვენებს. [TabView](tab-view.md)-სგან განსხვავებით, მას გვერდები არ ეკუთვნის. ის წარწერებს
შეიცავს და იმას, რაც მაუსმა მოითხოვა, მოვლენების სახით ამბობს; ფანჯარა, რომელშიც ის დგას, თავის დოკუმენტებს
გადართავს, ხურავს და ალაგებს.

![ფანჯარა სამი ჩანართის მწკრივით, მეორე შეუნახავად მონიშნული](../../en/widgets/shots/tab-strip.svg)

## მარკირებაში

`items` არის `TabItem`-ების კორტეჟი, Python-იდან მინიჭებული; მარკირება ზოლს ათავსებს და მის მოვლენებს ამუშავებს.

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

## Python-ში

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

## თვისებები

| თვისება | ნაგულისხმევი | რა არის |
|---|---|---|
| `items` | `()` | ჩანართები, მარცხნიდან მარჯვნივ, `TabItem`-ების სახით. შესაცვლელად კორტეჟი ჩაანაცვლეთ. |
| `current` | `-1` | მიმდინარე ჩანართის ინდექსი; `-1`, თუ არცერთი. |
| `first` | `0` | პირველი ხილული ჩანართი, მწკრივისთვის, რომელიც თავის სიგანეზე გრძელია. |

`TabItem` შედგება `caption`-ის, `marked`-ის (შეუნახავი: `☼` სახელის წინ) და `tooltip`-ისგან.

ნაწილები: `::tab` (`:selected` მიმდინარეზე), `::close`, `::mark`, `::arrow`.

| მეთოდი | რას აკეთებს |
|---|---|
| `reveal(index)` | გადახვევს ისე, რომ ჩანართი *index* ხილული იყოს |
| `scroll(delta)` | მწკრივს *delta* ჩანართით გადაწევს |
| `tab_at(x)` | ჩანართი სვეტის *x* ქვეშ |

## მოვლენები

| მოვლენა | როდის | დამმუშავებელი |
|---|---|---|
| `TabSelected(index)` | ჩანართს აჭერენ | `on_tab_selected` |
| `TabClosing(index)` | მის `×`-ზე აწკაპუნებენ | `on_tab_closing` |
| `TabMoved(old, new)` | დაჭერილი ჩანართი მეზობლის ნახევარზე მეტად გადაათრიეს | `on_tab_moved` |

მარჯვენა ღილაკით დაწკაპუნება ხსნის მენიუს პუნქტებით *დახურვა*, *ყველას დახურვა* და *სხვების დახურვა*, რომლებიც
ზოლიდან გარეთ ითხოვენ ბრძანებებს `CloseTab`, `CloseAllTabs` და `CloseOtherTabs` (`navml.widgets.tab_strip.commands`):
მათ ფანჯარა ამუშავებს. მაუსის ბორბალი და ისრები გადახვევენ მწკრივს, რომელიც სიგანეზე გრძელია.

## იხილეთ აგრეთვე

- [`TabStrip` ბიბლიოთეკის ცნობარში](../../../reference/navml/widgets/tab_strip/tab_strip.md#tabstrip)
- [TabView](tab-view.md), [WindowStrip](window-strip.md), [Window](window.md)
- [მოვლენები, ბრძანებები და ღილაკები](../05-events-commands-keys.md)
