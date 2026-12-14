<!-- source: 2c764be8188a -->
# TabStrip

שורה של לשוניות, לשונית לכל מסמך, לכל אחת סימן סגירה משלה: מה שחלון עורך מציג מעל הטקסט שלו. בניגוד ל-[TabView](tab-view.md), אין לה דפים משלה. היא מחזיקה כותרות ומודיעה באירועים מה העכבר ביקש; החלון שהיא יושבת בו מחליף, סוגר ומסדר מחדש את המסמכים שלו.

![חלון עם שורה של שלוש לשוניות, השנייה מסומנת כלא שמורה](../../en/widgets/shots/tab-strip.svg)

## בסימון

`items` הוא tuple של `TabItem`ים, שנקבע מ-Python; הסימון ממקם את הרצועה ומטפל באירועים שלה.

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

## ב-Python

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

## מאפיינים

| מאפיין | ברירת מחדל | מה הוא |
|---|---|---|
| `items` | `()` | הלשוניות, משמאל לימין, כ-`TabItem`ים. החליפו את ה-tuple כדי לשנות אותו. |
| `current` | `-1` | האינדקס של הלשונית הנוכחית; `-1` כשאין. |
| `first` | `0` | הלשונית הראשונה שבתצוגה, לשורה ארוכה מדי לרוחב שלה. |

`TabItem` הוא `caption`, `marked` (לא שמור: `☼` לפני השם) ו-`tooltip`.

חלקים: `::tab` (`:selected` על הנוכחית), `::close`, `::mark`, `::arrow`.

| מתודה | מה היא עושה |
|---|---|
| `reveal(index)` | גוללת כך שהלשונית *index* תהיה בתצוגה |
| `scroll(delta)` | מזיזה את השורה ב-*delta* לשוניות |
| `tab_at(x)` | הלשונית שמתחת לעמודה *x* |

## אירועים

| אירוע | מתי | מטפל |
|---|---|---|
| `TabSelected(index)` | לוחצים על לשונית | `on_tab_selected` |
| `TabClosing(index)` | לוחצים על ה-`×` שלה | `on_tab_closing` |
| `TabMoved(old, new)` | לשונית מוחזקת נגררת מעבר לחצי של שכנה | `on_tab_moved` |

לחיצה ימנית פותחת תפריט של *סגור*, *סגור הכול* ו-*סגור את השאר*, שמבקשים את הפקודות `CloseTab`, `CloseAllTabs` ו-`CloseOtherTabs` (`navml.widgets.tab_strip.commands`) מהרצועה והלאה החוצה: החלון מטפל בהן. הגלגלת והחצים גוללים שורה ארוכה מדי לרוחב.

## ראו גם

- [`TabStrip` בתיעוד הספרייה](../../../reference/navml/widgets/tab_strip/tab_strip.md#tabstrip)
- [TabView](tab-view.md), [WindowStrip](window-strip.md), [Window](window.md)
- [אירועים, פקודות ומקשים](../05-events-commands-keys.md)
