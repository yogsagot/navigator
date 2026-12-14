<!-- source: 2c764be8188a -->
# TabStrip

Μια σειρά καρτελών, μία για κάθε έγγραφο, η καθεμία με το δικό της σημάδι κλεισίματος: ό,τι δείχνει ένα παράθυρο
επεξεργαστή πάνω από το κείμενό του. Σε αντίθεση με ένα [TabView](tab-view.md), δεν κατέχει σελίδες. Κρατά λεζάντες
και λέει με συμβάντα τι ζήτησε το ποντίκι· το παράθυρο μέσα στο οποίο βρίσκεται εναλλάσσει, κλείνει και αναδιατάσσει
τα έγγραφά του.

![Ένα παράθυρο με μια σειρά τριών καρτελών, η δεύτερη σημειωμένη ως μη αποθηκευμένη](../../en/widgets/shots/tab-strip.svg)

## Σε σήμανση

Το `items` είναι μια πλειάδα (tuple) από `TabItem`, που ορίζεται από την Python· η σήμανση τοποθετεί τη λωρίδα και
χειρίζεται τα συμβάντα της.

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

## Σε Python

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

## Ιδιότητες

| Ιδιότητα | Προεπιλογή | Τι είναι |
|---|---|---|
| `items` | `()` | Οι καρτέλες, από αριστερά προς τα δεξιά, ως `TabItem`. Αντικαταστήστε την πλειάδα για να την αλλάξετε. |
| `current` | `-1` | Ο δείκτης της τρέχουσας καρτέλας· `-1` για καμία. |
| `first` | `0` | Η πρώτη ορατή καρτέλα, για μια σειρά πολύ μακριά για το πλάτος της. |

Ένα `TabItem` είναι `caption`, `marked` (μη αποθηκευμένο: ένα `☼` πριν από το όνομα) και `tooltip`.

Τμήματα: `::tab` (`:selected` στην τρέχουσα), `::close`, `::mark`, `::arrow`.

| Μέθοδος | Τι κάνει |
|---|---|
| `reveal(index)` | Κυλά ώστε η καρτέλα *index* να είναι ορατή |
| `scroll(delta)` | Μετακινεί τη σειρά κατά *delta* καρτέλες |
| `tab_at(x)` | Η καρτέλα κάτω από τη στήλη *x* |

## Συμβάντα

| Συμβάν | Πότε | Χειριστής |
|---|---|---|
| `TabSelected(index)` | Πατιέται μια καρτέλα | `on_tab_selected` |
| `TabClosing(index)` | Γίνεται κλικ στο `×` της | `on_tab_closing` |
| `TabMoved(old, new)` | Μια κρατημένη καρτέλα σύρεται πέρα από το μισό μιας γειτονικής | `on_tab_moved` |

Ένα δεξί κλικ ανοίγει ένα μενού με τα *Κλείσιμο*, *Κλείσιμο όλων* και *Κλείσιμο υπολοίπων*, που ζητούν τις εντολές
`CloseTab`, `CloseAllTabs` και `CloseOtherTabs` (`navml.widgets.tab_strip.commands`) από τη λωρίδα προς τα έξω: τις
χειρίζεται το παράθυρο. Η ροδέλα και τα βέλη κυλούν μια σειρά πολύ μακριά για το πλάτος.

## Δείτε επίσης

- [`TabStrip` στην αναφορά βιβλιοθήκης](../../../reference/navml/widgets/tab_strip/tab_strip.md#tabstrip)
- [TabView](tab-view.md), [WindowStrip](window-strip.md), [Window](window.md)
- [Συμβάντα, εντολές και πλήκτρα](../05-events-commands-keys.md)
