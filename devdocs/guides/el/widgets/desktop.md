<!-- source: 1c0cf3dcafd1 -->
# Desktop

Η στρώση πάνω στην οποία ζουν τα παράθυρα: το `TDeskTop` του Turbo Vision, χωρίς το φόντο του. Κρατά τη σειρά των
παραθύρων (το πάνω έχει το πληκτρολόγιο), τα αριθμεί από 1 έως 9 και εκτελεί τις εντολές παραθύρων: μεγέθυνση,
επόμενο, κλείσιμο, παράθεση, διαδοχή, λίστα. Μια επιφάνεια εργασίας δεν σχεδιάζει τίποτα η ίδια, οπότε ό,τι βρίσκεται
πίσω της φαίνεται ανάμεσα στα παράθυρα· εδώ αυτό είναι το μοτίβο επιφάνειας εργασίας του DOS Navigator.

![Δύο επικαλυπτόμενα παράθυρα σε μια επιφάνεια εργασίας, το δεύτερο από πάνω και ενεργό](../../en/widgets/shots/desktop.svg)

## Σε σήμανση

Τα παράθυρα που δηλώνονται ως παιδιά μιας επιφάνειας εργασίας βρίσκονται πάνω της από την αρχή, αριθμημένα με τη
σειρά· το τελευταίο είναι από πάνω. Τα ορθογώνιά τους είναι κατάσταση που αλλάζει ο χρήστης, οπότε δίνονται με `=`,
ποτέ δεν συνδέονται.

```nml
from navml.widgets.desktop import Desktop
from navml.widgets.dialog.list_viewer import ListViewer
from navml.widgets.window import Window

#: Two windows to start with.
Workspace(Desktop):
    Window:
        id: folders
        title: "Folders"
        x = 2
        y = 1
        width = 26
        height = 9

        ListViewer:
            items: ["bin", "docs", "src", "tests"]
            framed: False
            anchors:
                fill: 1

    Window:
        id: notes
        title: "Notes"
        x = 18
        y = 4
        width = 34
        height = 10

        ListViewer:
            items: ["Release on Friday", "Answer the mail", "Back up /srv"]
            framed: False
            anchors:
                fill: 1
```

Τοποθετήστε την επιφάνεια εργασίας εκεί όπου μπορούν να πάνε τα παράθυρα, συνήθως γεμίζοντας τη ζώνη ανάμεσα σε μια
γραμμή μενού και μια γραμμή πλήκτρων· το μέγεθός της το συνδέει όποιος την τοποθετεί, και κάθε παράθυρο τραβιέται
πίσω πάνω της όταν μικραίνει.

## Σε Python

Το `open()` προσθέτει ένα παράθυρο από πάνω, το αριθμεί και του δίνει το πληκτρολόγιο:

<!-- shot: 56x16 -->
```python
from navml.widgets.desktop import Desktop
from navml.widgets.dialog.list_viewer import ListViewer
from navml.widgets.window import Window


def example() -> Desktop:
    desktop = Desktop(width=56, height=16)
    for title, x, y, items in (("Folders", 2, 1, ["bin", "docs", "src", "tests"]),
                               ("Notes", 18, 4, ["Release on Friday", "Answer the mail", "Back up /srv"])):
        window = Window(title=title, x=x, y=y, width=34 if title == "Notes" else 26, height=10)
        lines = ListViewer(parent=window, items=items, framed=False)
        lines.pin_edges(left=1, top=1, right=1, bottom=1)
        desktop.open(window)
    return desktop
```

Έπειτα, με την εφαρμογή σε εκτέλεση:

```python
from navml.widgets.desktop import Desktop
from navml.widgets.window import Window

desktop = Desktop()
notes = desktop.open(Window(title="Notes", x=2, y=1, width=30, height=10))
log = desktop.open(Window(title="Log", x=10, y=4, width=30, height=10))
desktop.active_window          # log: the last opened is on top
desktop.activate(notes)        # bring it forward, with the control that had its keyboard
desktop.window_numbered(1)     # notes: Win+1, or Alt+Shift+F1
desktop.tile()                 # Window > Tile; also cascade() and close_all()
```

## Ιδιότητες και μέθοδοι

| Όνομα | Τι είναι |
|---|---|
| `active_window` | Το πάνω παράθυρο, που έχει το πληκτρολόγιο· `None` σε άδεια επιφάνεια εργασίας. Αντιδραστική τιμή. |
| `open_windows` | Τα παράθυρα με τη σειρά που ήρθαν, μια πλειάδα που αντικαθίσταται όταν ένα ανοίγει ή κλείνει. Αντιδραστική τιμή: συνδεθείτε σε αυτή για να τα παραθέσετε σε λίστα. |
| `open(window)` | Βάζει ένα παράθυρο από πάνω, το αριθμεί και του δίνει το πληκτρολόγιο. |
| `activate(window)` | Ανεβάζει ένα παράθυρο και του επιστρέφει το στοιχείο ελέγχου που είχε τελευταίο το πληκτρολόγιό του. |
| `close_window(window)` | Αφαιρεί ένα παράθυρο· ενεργοποιείται το επόμενο και οι αριθμοί κλείνουν το κενό. |
| `windows()` | Τα παράθυρα, από κάτω προς τα πάνω. |
| `window_numbered(n)` | Το παράθυρο με αριθμό *n*, αν υπάρχει. |
| `next_window()`, `previous_window()` | Ενεργοποιεί το επόμενο ή το προηγούμενο παράθυρο. |
| `tile()`, `cascade()`, `close_all()` | Τα *Παράθυρο > Παράθεση*, *Διαδοχή* και *Κλείσιμο όλων* του DOS Navigator. |

## Συμβάντα και πλήκτρα

| Συμβάν | Πότε |
|---|---|
| `OpenedEvent` | Άνοιξε ένα παράθυρο ενώ η εφαρμογή εκτελείται. |
| `EmptiedEvent` | Έκλεισε το τελευταίο παράθυρο. |

| Πλήκτρο | Τι κάνει |
|---|---|
| Ctrl+F5 | Αλλαγή μεγέθους ή μετακίνηση του ενεργού παραθύρου |
| Alt+Z | Μεγέθυνση του ενεργού παραθύρου |
| F9, Shift+F9 | Το επόμενο ή το προηγούμενο παράθυρο |
| Ctrl+F4 | Κλείσιμο του ενεργού παραθύρου |
| Alt+0, Win+0 | Η λίστα παραθύρων |
| Win+1 .. Win+9, Alt+Shift+F1 .. F9 | Το παράθυρο με αυτόν τον αριθμό |

Τα πλήκτρα φτάνουν στην επιφάνεια εργασίας μετά από τα παιδιά του ενεργού παραθύρου, οπότε ένα παράθυρο μπορεί να
κρατήσει κάποιο για τον εαυτό του.

## Δείτε επίσης

- [`Desktop` στην αναφορά βιβλιοθήκης](../../../reference/navml/widgets/desktop/desktop.md#desktop)
- [Window](window.md), [WindowList](window-list.md), [WindowStrip](window-strip.md),
  [WindowManagerDialog](window-manager-dialog.md)
- [Παράθυρα και μενού](../10-windows-and-menus.md)
