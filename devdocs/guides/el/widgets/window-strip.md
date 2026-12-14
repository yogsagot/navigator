<!-- source: f217fd9d443a -->
# WindowStrip

Τα παράθυρα μιας [Desktop](desktop.md) σε μία γραμμή, κατά αριθμό, με σημειωμένο το πάνω· ένα κλικ σε ένα το φέρνει
μπροστά και η ροδέλα του ποντικιού περνά από το ένα στο άλλο. Ο Navigator τη βάζει στο δεξί άκρο της γραμμής μενού
του. Η λωρίδα παραθύρων δεν σχεδιάζει τίποτα όσο υπάρχουν λιγότερα από δύο παράθυρα, αφού ένα μόνο δεν κρύβεται ποτέ.

![Μια γραμμή μενού με τη λωρίδα παραθύρων στο δεξί άκρο της, πάνω από τρία παράθυρα](../../en/widgets/shots/window-strip.svg)

## Σε σήμανση

```nml
from navml.widgets.desktop import Desktop
from navml.widgets.menu.menu_bar import MenuBar
from navml.widgets.window_strip import WindowStrip

#: A menu bar over a desktop, the windows listed at the bar's right end.
Screen:
    Desktop:
        id: desktop
        y: 1
        anchors:
            left: 0
            right: 0
            bottom: 0

    MenuBar:
        id: menu
        y: 0
        height: 1
        anchors:
            left: 0
            right: 0

    WindowStrip:
        desktop: desktop
        labels: True
        align: "right"
        y: 0
        height: 1
        anchors:
            left: 10
            right: 1
```

Η λωρίδα έρχεται μετά τη γραμμή μενού, ώστε να σχεδιάζεται πάνω της.

## Σε Python

<!-- shot: 60x12 -->
```python
from navkit.widget import Widget
from navml.widgets import Desktop, Window
from navml.widgets.menu.menu_bar import MenuBar
from navml.widgets.window_strip import WindowStrip


def example() -> Widget:
    screen = Widget()
    desktop = Desktop(parent=screen)
    desktop.pin_rect(0, 1, 60, 11)
    for k, title in enumerate(("Notes", "Log", "Bookmarks")):
        desktop.open(Window(title=title, x=2 + 6 * k, y=1 + 2 * k, width=30, height=6))
    bar = MenuBar(parent=screen)
    bar.pin_rect(0, 0, 60, 1)
    bar.add_submenu("~F~ile")
    # Bound, not assigned: a plain parent lays an assigned rectangle out to its own size.
    strip = WindowStrip(parent=screen)
    strip.pin_rect(10, 0, 49, 1)
    strip.desktop = desktop
    strip.labels = True
    strip.align = "right"
    return screen
```

## Ιδιότητες

| Ιδιότητα | Προεπιλογή | Τι είναι |
|---|---|---|
| `desktop` | `None` | Η επιφάνεια εργασίας της οποίας τα παράθυρα παρατίθενται. |
| `labels` | `False` | Αν μια ετικέτα (chip) φέρει το `short_name()` του παραθύρου μετά τον αριθμό του. |
| `align` | `"left"` | Σε ποιο άκρο του πλάτους της μένουν οι ετικέτες: `"left"` ή `"right"`. |

Τα ονόματα που είναι πολύ μακριά για το πλάτος κόβονται ομοιόμορφα, μέχρι να μείνουν μόνο οι αριθμοί· ό,τι ακόμη δεν
χωρά μετριέται στο τέλος ως `+3`. Η συμβουλή μιας ετικέτας είναι ολόκληρο το όνομα του παραθύρου της και το πλήκτρο
που το φέρνει μπροστά.

Τα τμήματά της για ένα φύλλο στυλ: `WindowStrip::chip` και `WindowStrip::number`, το καθένα με `:selected` για το πάνω
παράθυρο.

## Συμβάντα και πλήκτρα

Δεν παίρνει πλήκτρα. Ένα κλικ σε μια ετικέτα ενεργοποιεί εκείνο το παράθυρο· η ροδέλα του ποντικιού πάνω από τη λωρίδα
φέρνει μπροστά τον επόμενο ή τον προηγούμενο αριθμό, κυκλικά από τον τελευταίο στον πρώτο.

## Δείτε επίσης

- [`WindowStrip` στην αναφορά βιβλιοθήκης](../../../reference/navml/widgets/window_strip/window_strip.md#windowstrip)
- [Desktop](desktop.md), [Window](window.md), [WindowList](window-list.md)
- [Παράθυρα και μενού](../10-windows-and-menus.md)
