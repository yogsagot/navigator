<!-- source: 7ab097e11283 -->
# Window

Ένα παράθυρο με περίγραμμα πάνω σε μια [Desktop](desktop.md), που ο χρήστης μπορεί να σύρει, να αλλάξει το μέγεθός
του, να μεγεθύνει και να κλείσει: το `TWindow` του Turbo Vision. Τα παράθυρα επικαλύπτονται· το πάνω πάνω είναι το
ενεργό και έχει το πληκτρολόγιο.

![Ένα παράθυρο με τίτλο "Bookmarks" που περιέχει μια λίστα](../../en/widgets/shots/window.svg)

## Σε σήμανση

```nml
from navml.commands import CloseWindow
from navml.widgets.dialog.list_viewer import ListViewer
from navml.widgets.window import Window

#: A list of bookmarks, in a window of its own.
BookmarkWindow(Window):
    title: "Bookmarks"
    help_topic: "bookmarks.md"
    x = 10
    y = 3
    width = 40
    height = 12
    min_width: 24
    first_focus: list

    keys:
        escape: CloseWindow

    ListViewer:
        id: list
        framed: False
        anchors:
            fill: 1
```

Το ορθογώνιο είναι κατάσταση: ένα σύρσιμο, μια αλλαγή μεγέθους και μια μεγέθυνση αναθέτουν τιμές στα `x`, `y`,
`width` και `height`, γι' αυτό δώστε τους αρχικές τιμές με `=`, ποτέ σύνδεση.

## Σε Python

<!-- shot: 50x12 -->
```python
from navml.widgets.dialog.list_viewer import ListViewer
from navml.widgets.window import Window


def example() -> Window:
    window = Window(title="Bookmarks", x=5, y=1, width=40, height=10, min_width=24)
    places = ListViewer(parent=window, framed=False)
    places.pin_edges(left=1, right=1, top=1, bottom=1)   # markup's `anchors: fill: 1`
    places.items = ["/home/user", "/etc", "/var/log", "/srv/backup", "/tmp"]
    window.first_focus = places
    return window
```

Ένα παράθυρο εμφανίζεται ανοίγοντάς το σε μια επιφάνεια εργασίας, που το αριθμεί, το βάζει πάνω πάνω και του δίνει το
πληκτρολόγιο:

```python
from navml.widgets import Desktop, Window

desktop = Desktop()
notes = desktop.open(Window(title="Notes", x=2, y=1, width=30, height=10))
notes.move_to(4, 2)       # kept on the desktop
notes.resize_to(36, 12)   # kept above min_width and min_height
notes.toggle_zoom()       # fill the desktop, or go back
notes.close()             # off the desktop; the next one is activated
```

## Ιδιότητες

| Ιδιότητα | Προεπιλογή | Τι είναι |
|---|---|---|
| `title` | `""` | Εμφανίζεται κεντραρισμένος στην πάνω άκρη. |
| `number` | `0` | Η θέση του στα Win+1 .. Win+9 και στη λωρίδα παραθύρων· το δίνει η επιφάνεια εργασίας. |
| `closable` | `True` | Αν σχεδιάζεται το εικονίδιο `[■]` και το κλείνει. |
| `zoomable` | `True` | Αν σχεδιάζεται το εικονίδιο `[↑]` και αν ένα διπλό κλικ στον τίτλο το μεγεθύνει. |
| `resizable` | `True` | Αν η κάτω δεξιά γωνία είναι λαβή αλλαγής μεγέθους. |
| `tileable` | `True` | Αν το τακτοποιούν τα *Παράθυρο > Παράθεση* και *Διαδοχή*. |
| `min_width`, `min_height` | `16`, `6` | Το μικρότερο μέγεθος στο οποίο μπορεί να το φέρει μια αλλαγή μεγέθους. |
| `zoomed` | `False` | Αν γεμίζει όλη την επιφάνεια εργασίας· εναλλάσσεται με το `toggle_zoom()`, ποτέ συνδεδεμένο. |
| `first_focus` | `None` | Το στοιχείο ελέγχου στο οποίο πηγαίνει το πληκτρολόγιο κάθε φορά που γίνεται ενεργό. |
| `local_menu` | `None` | Το μενού που ανοίγει από πάνω του ένα δεξί κλικ ή το Shift+F10· δείτε το [ContextMenu](context-menu.md). |
| `help_topic` | `""` | Τι δείχνει το F1 όσο είναι ενεργό. |

Ένα παράθυρο που έχει κάτι να χάσει απαντά `True` από το `must_ask()` και ρωτά στο `ask_to_close()`· το εικονίδιο
κλεισίματος, το Ctrl+F4, το *Κλείσιμο όλων* και η έξοδος περνούν από αυτά.

## Πλήκτρα

Τα πλήκτρα της επιφάνειας εργασίας ενεργούν στο ενεργό παράθυρο:

| Πλήκτρο | Τι κάνει |
|---|---|
| Ctrl+F5 | Μέγεθος και θέση: τα βέλη μετακινούν, τα Shift+βέλη αλλάζουν μέγεθος, το Enter κρατά, το Esc αναιρεί |
| Alt+Z | Μεγέθυνση, ή επιστροφή |
| F9, Shift+F9 | Το επόμενο ή το προηγούμενο παράθυρο |
| Ctrl+F4 | Κλείσιμο |
| Alt+0 | Η λίστα παραθύρων ([WindowManagerDialog](window-manager-dialog.md)) |
| Alt+Shift+F1 .. F9 | Το παράθυρο με αυτόν τον αριθμό |

Ένα σύρσιμο στον τίτλο το μετακινεί, ένα σύρσιμο στη λαβή αλλάζει το μέγεθός του, ένα κλικ στο `[■]` το κλείνει.

## Δείτε επίσης

- [`Window` στην αναφορά βιβλιοθήκης](../../../reference/navml/widgets/window/window.md#window)
- [Desktop](desktop.md), [WindowStrip](window-strip.md), [WindowManagerDialog](window-manager-dialog.md)
- [Παράθυρα και μενού](../10-windows-and-menus.md)
