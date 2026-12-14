<!-- source: 52603f794f43 -->
# WindowManagerDialog

*Παράθυρο > Λίστα* (Alt+0): η *Διαχείριση παραθύρων* του DOS Navigator. Εμφανίζει τα παράθυρα ενός
[Desktop](desktop.md), το πάνω πρώτο, σε μια [WindowList](window-list.md)· το OK απαντά με το παράθυρο κάτω από τον
δρομέα, το *Κλείσιμο* κλείνει εκείνο το παράθυρο και ο διάλογος μένει ανοιχτός όσο απομένουν παράθυρα.

![Ο διάλογος Windows Manager με τρία παράθυρα στη λίστα του](../../en/widgets/shots/window-manager-dialog.svg)

Η επιφάνεια εργασίας την ανοίγει η ίδια για την εντολή `WindowManager` (Alt+0, Win+0) και φέρνει μπροστά το παράθυρο
που επιλέχθηκε, οπότε μια εφαρμογή συνήθως δεν χρειάζεται τίποτα περισσότερο από το πλήκτρο.

## Σε σήμανση

Ένα έγγραφο παράγεται από αυτήν για να αλλάξει τι γράφει ή ποια σελίδα βοήθειας ζητά το κουμπί *Βοήθεια* της· στο μισό
γραμμένο με το χέρι η λίστα είναι το `windows` και τα κουμπιά τα `pick`, `shut`, `abandon` και `helper`:

```nml
from navml.widgets.window_manager import WindowManagerDialog

#: The Windows Manager, pointing F1 at the application's own page.
AppWindowManager(WindowManagerDialog):
    title: "Windows"
    help_topic: "windows.md"
```

## Σε Python

<!-- shot: 74x17 -->
```python
from navml.widgets import Desktop, Window
from navml.widgets.window_manager import WindowManagerDialog


def example() -> WindowManagerDialog:
    desktop = Desktop(width=80, height=23)
    for title in ("Notes", "Log", "Bookmarks"):
        desktop.open(Window(title=title, width=30, height=8))
    return WindowManagerDialog(desktop)
```

Εκτελέστε τη όπως κάθε διάλογο, από μια εργασία που ξεκινά ο χειριστής, ποτέ με await μέσα στον χειριστή:

```python
from navml.widgets.window_manager import WindowManagerDialog


async def pick_window(app, desktop) -> None:
    chosen = await WindowManagerDialog(desktop).execute(app)
    if chosen is not None:
        desktop.activate(chosen)
```

## Ιδιότητες

| Όνομα | Τι είναι |
|---|---|
| `desktop` | Η επιφάνεια εργασίας της οποίας τα παράθυρα εμφανίζονται· το όρισμα του κατασκευαστή. |
| `windows` | Η [WindowList](window-list.md). |
| `refresh()` | Εμφανίζει ξανά τα ορατά παράθυρα της επιφάνειας εργασίας, το πάνω πρώτο. |
| `accept()` | Το παράθυρο κάτω από τον δρομέα: η απάντηση του διαλόγου. |
| `close_selected()` | Κλείνει το παράθυρο κάτω από τον δρομέα, ρωτώντας πρώτα αν πρέπει. |

Είναι ένας [Dialog](dialog.md) 70 επί 14, με κάθε ορθογώνιο όπως στο πρωτότυπο. Το *Κλείσιμο* είναι γκριζαρισμένο όσο
το παράθυρο κάτω από τον δρομέα δεν είναι `closable`, και ο διάλογος κλείνει όταν κλείσει το τελευταίο παράθυρο.

## Πλήκτρα

| Πλήκτρο | Τι κάνει |
|---|---|
| Enter, Alt+K | Απαντά με το παράθυρο κάτω από τον δρομέα |
| Alt+L | Κλείνει εκείνο το παράθυρο |
| 1 .. 9 | Απαντά με το παράθυρο με αυτόν τον αριθμό |
| Esc | Ακύρωση |
| Alt+H | Βοήθεια: η εντολή `Help` της εφαρμογής |

## Δείτε επίσης

- [`WindowManagerDialog` στην αναφορά βιβλιοθήκης](../../../reference/navml/widgets/window_manager/window_manager.md#windowmanagerdialog)
- [WindowList](window-list.md), [Window](window.md), [Desktop](desktop.md), [Dialog](dialog.md)
- [Παράθυρα και μενού](../10-windows-and-menus.md)
