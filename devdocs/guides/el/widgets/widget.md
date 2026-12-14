<!-- source: c7cb46934b2d -->
# Widget

Η βασική κλάση του navkit, που είναι ό,τι βρίσκεται στην οθόνη: ένα ορθογώνιο μέσα στον γονέα του, με παιδιά, ένα
στυλ από το φύλλο στυλ και ένα `render` που το σχεδιάζει. Ένα δικό σας widget είναι μια υποκλάση που δηλώνει την
κατάστασή της ως πεδία `reactive` και τα σχεδιάζει· οτιδήποτε αλλάζει κάποιο από αυτά το επανασχεδιάζει.

![Τρεις μετρητές στάθμης σχεδιασμένοι από ένα δικό τους widget: CPU, Memory και Disk](../../en/widgets/shots/widget.svg)

## Σε σήμανση

Ένα έγγραφο του οποίου η ρίζα δεν έχει βάση, `Name:`, παράγεται από το `Widget`. Η σήμανση χτίζει ένα widget από
άλλα· ένα widget που σχεδιάζει τον εαυτό του το κάνει στο `render` του μισού του που είναι γραμμένο με το χέρι.

```nml
from navml.widgets.dialog.static_text import StaticText

#: A status line: a message on the left, the time on the right.
StatusLine:
    class default_height: 1

    #: What it says.
    property message: ""
    #: The time, as it is shown.
    property clock: "12:00"

    style:
        fg: black
        bg: cyan

    StaticText:
        x: 1
        width: max(0, parent.width - 8)
        height: 1
        text: root.message

    StaticText:
        x: max(0, parent.width - 6)
        width: 5
        height: 1
        text: root.clock
```

## Σε Python

<!-- shot: 32x3 -->
```python
from navkit.reactive import reactive
from navkit.screen import Surface
from navkit.widget import Widget


class Level(Widget):
    """A caption and how full something is, as a bar."""

    caption: str = reactive("")
    value: int = reactive(0)          # out of 100

    #: The filled part of the bar, for a sheet to colour apart.
    parts = ("bar",)
    #: One row, unless whoever places it says more.
    default_height = 1

    def render(self, surface: Surface) -> None:
        room = max(0, self.width - 14)
        filled = room * min(100, max(0, self.value)) // 100
        surface.fill(0, 0, self.width, self.height, " ", self.style)
        surface.draw_text(0, 0, self.caption, self.style, 8)
        surface.fill(8, 0, filled, 1, "█", self.part_style("bar"))
        surface.fill(8 + filled, 0, room - filled, 1, "·", self.style)
        surface.draw_text(self.width - 5, 0, f"{self.value:3d}%", self.style)


def example() -> Widget:
    board = Widget()
    for row, (caption, value) in enumerate((("CPU", 37), ("Memory", 64), ("Disk", 91))):
        level = Level(parent=board)
        level.caption, level.value = caption, value
        level.pin_rect(0, row, 32, 1)
    return board
```

Μια απλή υποκλάση του `Widget` δέχεται μόνο τα ορίσματα-λέξεις-κλειδιά της βάσης (γεωμετρία, `parent`,
`inline_style`): τα δικά της αντιδραστικά πεδία ανατίθενται αφού κατασκευαστεί. Ένα συστατικό σήμανσης, και ένα
[Control](control.md), δέχονται και τα δικά τους ως ορίσματα-λέξεις-κλειδιά. Ένα απλό `Widget` διατάσσει τα παιδιά
του στο δικό του μέγεθος εκτός αν μια πλευρά είναι συνδεδεμένη: το `pin_rect` συνδέει και τις τέσσερις.

Ένα φύλλο στυλ δίνει στυλ στη νέα κλάση με το όνομά της, και στα τμήματά της μετά το `::`:

```nss
Level            { fg: white; bg: blue }
Level::bar       { fg: yellow }
```

Το κείμενο σχεδιάζεται με `draw_text` ή `draw_runs`, ποτέ ένα κελί τη φορά, ώστε τα εβραϊκά και τα αραβικά να
βγαίνουν με τη σωστή σειρά.

## Τι χρησιμοποιεί μια υποκλάση

| Όνομα | Τι είναι |
|---|---|
| `x`, `y`, `width`, `height` | Η θέση του μέσα στον γονέα. Συνδέστε τα (`bind(lambda w: ...)`, `pin_rect`, `pin_edges`, `fill_parent`) για να διατηρηθούν. |
| `visible` | Αν το ίδιο και τα παιδιά του σχεδιάζονται και είναι προσβάσιμα. |
| `can_focus` | Αν παίρνει το πληκτρολόγιο· το `focus()` του το δίνει. |
| `tooltip` | Αυτό που δείχνει το ποντίκι όταν σταθεί πάνω του· `tooltip_at(x, y)` για ένα widget που σχεδιάζει πολλά πράγματα. |
| `inline_style`, `merge_style()` | Οι δικές του δηλώσεις, πάνω από εκείνες του φύλλου. Το `style` υπολογίζεται από τα δύο. |
| `parts`, `part_style(name, **states)` | Τα κομμάτια που σχεδιάζει με δική τους εμφάνιση, και πώς φαίνεται το καθένα σε μια κατάσταση. |
| `default_height` | Το ύψος του όταν δεν δίνεται κανένα. |
| `render(surface)` | Το σχεδιάζει, στις δικές του συντεταγμένες. |
| `mounted()`, `unmounting()` | Όταν μπαίνει σε ένα ζωντανό δέντρο και όταν το αφήνει: εδώ ξεκινούν και σταματούν τα εφέ και τα χρονόμετρα. |
| `on_key`, `on_mouse_click`, `on_<event>` | Χειριστές, όλοι `async`· το `True` σημαίνει ότι το χειρίστηκαν. |
| `keys` | Ένας πίνακας πλήκτρων, `{"ctrl+s": Save}`. |
| `add(child)`, `remove(child)` | Τα παιδιά του. |
| `emit(event)` | Εκπέμπει ένα συμβάν προς το ίδιο και τους προγόνους του. |

## Δείτε επίσης

- [`Widget` στην αναφορά βιβλιοθήκης](../../../reference/navkit/widget.md#widget)
- [Control](control.md), η βάση για ό,τι μπορεί να πάρει την εστίαση σε έναν διάλογο
- [Widget από την Python](../11-widgets-from-python.md) και [Φύλλα στυλ](../06-stylesheets.md)
