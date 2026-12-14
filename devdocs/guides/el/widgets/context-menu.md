<!-- source: cb0792a55b81 -->
# ContextMenu

Το δικό μενού ενός widget, που ανοίγει εκεί όπου ο χρήστης το δείχνει: με δεξί κλικ, με το πλήκτρο Menu ή με
Shift+F10. Απόκλιση: ο DOS Navigator και το Turbo Vision δεν είχαν κάτι τέτοιο. Δύο κομμάτια: το `ContextMenu`, ένα
[SubMenu](menu-bar.md#submenu-menuitem-και-menuline) δηλωμένο ως παιδί του widget στο οποίο ανήκει, που δεν μπαίνει
ποτέ στη γραμμή μενού· και το `ContextMenuHost`, το mixin που το ανοίγει σε ένα [PopupMenu](popup-menu.md) και εκτελεί
την εντολή που επιλέχθηκε από τον ξενιστή.

![Μια λίστα σε παράθυρο με το μενού περιβάλλοντος ανοιχτό πάνω από μια γραμμή](../../en/widgets/shots/context-menu.svg)

## Σε σήμανση

Ένα [Window](window.md) δεν χρειάζεται mixin: το `local_menu` του είναι το μενού που ανοίγει. Ονομάστε εκεί ένα παιδί
`ContextMenu`, ή ένα `SubMenu` που δείχνει και η γραμμή, ώστε τα δύο να είναι μία λίστα:

```nml
from navml.commands import CloseWindow, NextWindow, ZoomWindow
from navml.widgets.menu.context_menu import ContextMenu
from navml.widgets.menu.menu_item import MenuItem
from navml.widgets.menu.menu_line import MenuLine
from navml.widgets.window import Window

#: A window whose right click offers its own commands.
NotesWindow(Window):
    title: "Notes"
    local_menu: notes_menu

    ContextMenu:
        id: notes_menu
        MenuItem: text='~Z~oom', command=ZoomWindow
        MenuItem: text='~N~ext', command=NextWindow
        MenuLine:
        MenuItem: text='~C~lose', command=CloseWindow
```

Μια [InputLine](input-line.md) έχει δικά της *Αποκοπή*, *Αντιγραφή*, *Επικόλληση*, *Καθαρισμός* και *Επιλογή όλων*.

## Σε Python

Κάθε άλλο widget αναμειγνύει το `ContextMenuHost` και κρατά ένα παιδί `ContextMenu`:

<!-- shot: 46x12 -->
```python
from navml.widgets import ContextMenu, ContextMenuHost, ListViewer, Window
from navml.widgets.dialog.commands import ClipboardCopy, SelectAll


class FileList(ContextMenuHost, ListViewer):
    def __init__(self, **kwargs) -> None:
        super().__init__(**kwargs)
        menu = ContextMenu(parent=self)
        menu.add_item("~C~opy", ClipboardCopy, "Ctrl-Ins")
        menu.add_line()
        menu.add_item("Select ~a~ll", SelectAll)

    def prepare_context(self, x: int, y: int) -> None:
        index = self.index_at(x, y)          # move to the row clicked first
        if index is not None:
            self.cursor = index


def example() -> Window:
    window = Window(title="Files", x=2, y=1, width=36, height=10)
    files = FileList(parent=window, framed=False)
    files.pin_edges(left=1, right=1, top=1, bottom=1)
    files.items = ["notes.txt", "report.pdf", "photo.jpg", "backup.tar"]
    window.first_focus = files
    return window
```

Η επιλεγμένη εντολή εκτελείται από τον ξενιστή, όχι από ό,τι είχε το πληκτρολόγιο, οπότε της απαντούν οι χειριστές
`on_*` και τα `commands:` του ξενιστή.

## Τα άγκιστρα

Ένας ξενιστής μπορεί να τα παρακάμψει· το καθένα έχει προεπιλογή.

| Μέθοδος | Προεπιλογή | Τι είναι |
|---|---|---|
| `context_menu()` | το πρώτο ορατό παιδί `ContextMenu` | Το μενού που θα εμφανιστεί τώρα, ή None για κανένα. Παρακάμψτε το για να φτιάξετε ένα που εξαρτάται από ό,τι βρίσκεται κάτω από τον δείκτη. |
| `prepare_context(x, y)` | τίποτα | Μετακινεί τον δρομέα του ίδιου του ξενιστή στο σημείο του κλικ, πριν ανοίξει το πλαίσιο. |
| `context_point()` | κάτω από τον δρομέα κειμένου, αλλιώς `(1, 1)` | Πού ανοίγει το πλαίσιο το πληκτρολόγιο. |
| `context_focus` | `True` | Αν το άνοιγμα του μενού δίνει στον ξενιστή το πληκτρολόγιο. |

Ένας ξενιστής που δίνει άλλη σημασία στο δεξί κουμπί επιστρέφει None από το `context_menu()` για ένα κλικ.

Άλλος κώδικας προσθέτει καταχωρίσεις σε κάθε ξενιστή μιας κλάσης με το `contribute(HostClass, add)`, όπου το
`add(host, menu)` τις προσθέτει· αφαιρούνται ξανά όταν κλείσει το πλαίσιο, και το `withdraw()` αποσύρει τη συνεισφορά.

## Πλήκτρα

| Πλήκτρο | Τι κάνει |
|---|---|
| Δεξί κλικ | Προετοιμασία στο σημείο του δείκτη, μετά άνοιγμα του μενού εκεί |
| Menu, Shift+F10 | Η εντολή `ShowContextMenu`: το ανοίγει στο `context_point()` |

Μέσα στο πλαίσιο, τα πλήκτρα είναι αυτά ενός [PopupMenu](popup-menu.md), και επιλέγει και το δεξί κουμπί.

## Δείτε επίσης

- [`ContextMenu` στην αναφορά βιβλιοθήκης](../../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenu),
  [`ContextMenuHost`](../../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenuhost)
- [PopupMenu](popup-menu.md), [MenuBox](menu-box.md), [Window](window.md)
- [Παράθυρα και μενού](../10-windows-and-menus.md)
