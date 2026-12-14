<!-- source: 4d80a046ef86 -->
# WindowList

Μια λίστα της οποίας οι γραμμές είναι παράθυρα: το `TWindowList` του DOS Navigator, η λίστα μέσα στη
[Διαχείριση παραθύρων](window-manager-dialog.md). Κάθε γραμμή είναι ο αριθμός του παραθύρου και το `list_name()` του·
ο δρομέας βρίσκεται στο παράθυρο πάνω στο οποίο θα γίνει η ενέργεια, οπότε δεν κρατιέται καμία παράλληλη λίστα σε
αντιστοιχία.

![Μια λίστα τριών παραθύρων σε διάλογο, το καθένα με τον αριθμό του](../../en/widgets/shots/window-list.svg)

## Σε σήμανση

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.window_list import WindowList

#: Pick one of the open windows.
PickWindowDialog(Dialog):
    modal_width: 40
    modal_height: 12
    title: "Go to window"

    WindowList:
        id: windows
        x: 2
        y: 2
        height: 5
        anchors:
            right: 2
        on_chosen: root.close(event.node)
```

Η λίστα γεμίζει από την Python: `dialog.windows.show(desktop.windows())`.

## Σε Python

<!-- shot: 46x14 -->
```python
from navml.widgets import Desktop, Window
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.window_list import WindowList


def example() -> Dialog:
    desktop = Desktop(width=80, height=23)
    for title in ("Notes", "Log", "Bookmarks"):
        desktop.open(Window(title=title, width=30, height=8))
    dialog = Dialog(title="Go to window", modal_width=40, modal_height=12)
    windows = WindowList(parent=dialog, x=2, y=2, width=36, height=5)
    windows.show(list(reversed(desktop.windows())))   # top first
    return dialog
```

Το `show(windows)` τα παραθέτει, ρωτώντας κάθε νέο παράθυρο για το `list_name()` του μία φορά· ένα παράθυρο του
οποίου το όνομα είναι κενό παραλείπεται. Το `selected` είναι το παράθυρο κάτω από τον δρομέα.

## Ιδιότητες

Το `WindowList` είναι ένα [ListViewer](list-viewer.md)· τα `items` του είναι τα παράθυρα.

| Ιδιότητα | Προεπιλογή | Τι είναι |
|---|---|---|
| `items` | `[]` | Τα παράθυρα της λίστας· ορίζονται μέσω του `show()`. |
| `cursor` | `0` | Η γραμμή στην οποία βρίσκεται ο δρομέας. |
| `selected` | | Το παράθυρο κάτω από τον δρομέα, ή None. |

## Συμβάντα και πλήκτρα

| Πλήκτρο | Τι κάνει |
|---|---|
| Up, Down, PgUp, PgDn, Home, End | Μετακινούν τον δρομέα |
| Enter, διπλό κλικ | Εκπέμπουν `ChosenEvent`, με `node` το παράθυρο |
| 1 .. 9 | Επιλέγουν αμέσως το παράθυρο με αυτόν τον αριθμό |

## Δείτε επίσης

- [`WindowList` στην αναφορά βιβλιοθήκης](../../../reference/navml/widgets/window_list/window_list.md#windowlist)
- [WindowManagerDialog](window-manager-dialog.md), [ListViewer](list-viewer.md), [Window](window.md)
- [Παράθυρα και μενού](../10-windows-and-menus.md)
