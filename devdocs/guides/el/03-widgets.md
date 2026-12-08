<!-- source: 80b88576cd08 -->
# Widget

Ένα [`Widget`](../../reference/navkit/widget.md#widget) είναι ένα ορθογώνιο σε ένα δέντρο. Σχεδιάζει τα δικά του
κελιά, μπορεί να πάρει το πληκτρολόγιο και δέχεται τα συμβάντα ποντικιού που απευθύνονται σε αυτό. Ό,τι βρίσκεται
στην οθόνη, από το περίγραμμα μιας γραμμής σε ένα πλαίσιο αρχείων ως ολόκληρη την επιφάνεια εργασίας, είναι widget.

## Γεωμετρία

Τα `x`, `y`, `width` και `height` είναι αντιδραστικά και **σχετικά με τον γονέα**. Η ρίζα βρίσκεται στην αρχή των
συντεταγμένων της οθόνης.

```python
from navkit.widget import Widget

box = Widget(x=2, y=1, width=30, height=8, name="box")
```

Η εφαρμογή καλεί τη [`layout(width, height)`](../../reference/navkit/widget.md#widgetlayout) στη ρίζα σε κάθε αλλαγή
μεγέθους. Από προεπιλογή ένα widget παίρνει ολόκληρη την περιοχή και τη δίνει στα παιδιά του, παρακάμπτοντας κάθε
πλευρά που έχει σύνδεση. Γι' αυτό **ένα widget που τοποθετείται από την Python συνδέει τις πλευρές του** αντί να
τους αναθέτει τιμές, αλλιώς η πρώτη διάταξη το κάνει όσο μεγάλο είναι ο γονέας του:

```python
from navkit.reactive import bind

popup.pin_rect(10, 3, 40, 12)            # fixed rectangle
overlay.fill_parent()                    # follows the parent's size
status.height = bind(lambda w: 1)        # a size of its own ...
status.pin_edges(left=0, right=0, bottom=0)  # ... and insets from the parent's edges
```

Οι [`pin_rect()`](../../reference/navkit/widget.md#widgetpin_rect),
[`fill_parent()`](../../reference/navkit/widget.md#widgetfill_parent) και
[`pin_edges()`](../../reference/navkit/widget.md#widgetpin_edges) είναι συντομεύσεις για
[συνδέσεις](04-reactive.md)· οποιοδήποτε άλλο σχήμα είναι ένα δικό σας `bind()`:

```python
sidebar.width = bind(lambda w: w.parent.width // 3)
```

Στη σήμανση, η γεωμετρία γράφεται ως ιδιότητες και `anchors:`, και είναι όλη συνδεδεμένη.

## Σχεδίαση

Η [`render(surface)`](../../reference/navkit/widget.md#widgetrender) σχεδιάζει το widget αλλά όχι τα παιδιά του. Η
[`Surface`](../../reference/navkit/screen.md#surface) καλύπτει ακριβώς το widget, οπότε σχεδιάζετε από το `0, 0`·
τίποτα έξω από αυτό δεν είναι προσβάσιμο.

```python
from navkit.screen import DOUBLE_BOX


class Frame(Widget):
    parts = ("title",)

    def render(self, surface):
        surface.draw_box(0, 0, self.width, self.height, self.style, charset=DOUBLE_BOX, fill=" ")
        caption = " Files "
        surface.draw_text((self.width - len(caption)) // 2, 0, caption, self.part_style("title"))
```

- Η [`fill(x, y, w, h, char, style)`](../../reference/navkit/screen.md#surfacefill) γεμίζει ένα ορθογώνιο.
- Η [`draw_text(x, y, text, style, max_width)`](../../reference/navkit/screen.md#surfacedraw_text) σχεδιάζει μία
  συμβολοσειρά και επιστρέφει τα κελιά που χρησιμοποίησε.
- Η [`draw_runs(x, y, runs, max_width)`](../../reference/navkit/screen.md#surfacedraw_runs) σχεδιάζει μία
  συμβολοσειρά σε πολλά στυλ, δοσμένη ως ζεύγη `(text, style)`.
- Η [`draw_box(x, y, w, h, style, charset=, fill=)`](../../reference/navkit/screen.md#surfacedraw_box) σχεδιάζει ένα
  περίγραμμα.

**Σχεδιάζετε κείμενο με `draw_text`/`draw_runs`, ποτέ ένα κελί τη φορά.** Αυτές διατάσσουν τα εβραϊκά και τα
αραβικά, τους πλατιούς χαρακτήρες και τα συνδυαστικά σημάδια, και αντικατοπτρίζονται σε οθόνη από δεξιά προς τα
αριστερά. Μια λεζάντα με τονισμένο γράμμα είναι μία κλήση `draw_runs`:

```python
surface.draw_runs(1, 0, [("~", normal), ("C", hot), ("opy", normal)])
```

Τα χρώματα έρχονται από το φύλλο στυλ: `self.style` για το widget, `self.part_style("row", selected=True)` για ένα
επώνυμο τμήμα που σχεδιάζει (δείτε τα [Φύλλα στυλ](06-stylesheets.md)). Η
[`render_after()`](../../reference/navkit/widget.md#widgetrender_after) σχεδιάζει πάνω από τα παιδιά, για διακόσμηση
που πρέπει να βρίσκεται από πάνω.

## Το δέντρο

Η [`add(child)`](../../reference/navkit/widget.md#widgetadd) προσθέτει το παιδί στο τέλος και το επιστρέφει· το
τελευταίο παιδί βρίσκεται από πάνω. Η [`remove(child)`](../../reference/navkit/widget.md#widgetremove) το αποσπά μαζί
με ό,τι βρίσκεται κάτω από αυτό. Τα `parent` και `children` είναι ό,τι λένε τα ονόματά τους.

```python
window = desktop.add(Window())
desktop.raise_child(window)   # reorder; never remove and re-add to raise
desktop.remove(window)
```

Ένα παιδί μπορεί επίσης να πάρει τον γονέα του στον κατασκευαστή: `Label(parent=dialog)`.

## Κύκλος ζωής: `mounted()` και `unmounting()`

Ένα widget είναι *προσαρτημένο* όσο βρίσκεται στο δέντρο μιας εφαρμογής
([`is_mounted`](../../reference/navkit/widget.md#widgetis_mounted)). Η
[`mounted()`](../../reference/navkit/widget.md#widgetmounted) καλείται μόλις εισέλθει (πρώτα οι γονείς)· η
[`unmounting()`](../../reference/navkit/widget.md#widgetunmounting) λίγο πριν αποχωρήσει (πρώτα τα παιδιά). Και οι
δύο είναι απλές σύγχρονες μέθοδοι.

```python
class Clock(Widget):
    def mounted(self):
        # The application, the stylesheet and the size are all there now.
        self._timer = self.application.call_every(1, self._tick)

    def unmounting(self):
        # Release what the reactive layer does not own: timers, processes, files.
        self._timer.cancel()

    async def _tick(self):
        self.invalidate()
```

Και τα εφέ δημιουργούνται στη `mounted()`· η `remove()` τα καταργεί (δείτε τις
[Αντιδραστικές τιμές](04-reactive.md)).

## Εστίαση

Τα πλήκτρα πηγαίνουν στο [`Application.focused`](../../reference/navkit/application.md#applicationfocused). Ένα
widget που τα θέλει ορίζει `can_focus = True` και παίρνει το πληκτρολόγιο με τη
[`focus()`](../../reference/navkit/widget.md#widgetfocus). Η
[`focus_next()`](../../reference/navkit/app/focus.md#focusfocus_next) προχωρά κατά τη σειρά Tab (τα ορατά widget που
δέχονται εστίαση, με τη σειρά του δέντρου).

Ένα πλήκτρο πηγαίνει πρώτα στο widget με την εστίαση, μετά σε καθέναν από τους προγόνους του, μέχρι κάποιος
χειριστής να επιστρέψει `True`. Όταν τίποτα δεν έχει την εστίαση, φτάνει μόνο στη ρίζα.

```python
field = dialog.add(InputLine())
field.can_focus = True        # InputLine already does this
field.focus()                 # False if it cannot take focus now
assert field.focused          # computed; also the :focused state in a stylesheet
```

Ορίζετε το `can_focus` στην `__init__` ή στη σήμανση, ποτέ ως απλό χαρακτηριστικό της κλάσης: αυτό θα έκρυβε το
αντιδραστικό.

## Πλήκτρα και ποντίκι

Η `on_key` παίρνει ένα [`KeyEvent`](../../reference/navkit/events.md#keyevent): το `name` είναι ολόκληρο το πλήκτρο
(`"ctrl+shift+f6"`), η `matches()` το συγκρίνει με προδιαγραφές, το `char` είναι το κείμενο που πληκτρολογήθηκε, το
`is_printable` λέει αν πρέπει να εισαχθεί.

```python
async def on_key(self, event):
    if event.matches("ctrl+y"):
        self.delete_line()
    elif event.is_printable:
        self.insert(event.char)
    else:
        return False  # not ours: let the ancestors have it
    return True
```

Η `on_mouse_click` παίρνει ένα [`MouseClickEvent`](../../reference/navkit/events.md#mouseclickevent) **στις
συντεταγμένες του ίδιου του widget**. Είναι κάθε αναφορά του ποντικιού, μαζί με τις κινήσεις και τον τροχό, οπότε
ελέγξτε τα `action` και `button`. Ένα διπλό κλικ φτάνει ως `DoubleClickEvent` (`on_double_click`) μετά το πάτημά
του· μια επικόλληση ως `PasteEvent` (`on_paste`), που προσφέρεται στη διαδρομή εστίασης όπως ένα πλήκτρο.

```python
async def on_mouse_click(self, event):
    if event.button == "left" and event.action == "press":
        self.cursor = event.y
        return True
    if event.is_wheel:
        self.scroll(-3 if event.button == "wheel_up" else 3)
        return True
    return False
```

Τα πλήκτρα που αντιστοιχίζονται σε εντολές είναι καλύτερο εργαλείο από μια μακριά `on_key`· δείτε τα
[Συμβάντα, εντολές και πλήκτρα](05-events-commands-keys.md).

## Αποκλειστικά (modal) widget και επικαλύψεις

Η [`Application.overlay(widget)`](../../reference/navkit/app/focus.md#focusoverlay) προσθέτει ένα widget ως το
τελευταίο παιδί της ρίζας, πάνω από όλα τα άλλα. Ένα widget με `modal = True` παίρνει όλη την είσοδο όσο είναι
προσαρτημένο: η εστίαση μένει μέσα του, τα κλικ έξω από αυτό δεν φτάνουν πουθενά και ο πίνακας πλήκτρων της ίδιας
της εφαρμογής παραμερίζει. Η αφαίρεσή του επιστρέφει την εστίαση.

<!-- test -->
```python
from navkit.application import Application
from navkit.events import KeyEvent
from navkit.widget import Widget
from navigator.testing import FakeTerminal, run_app


class Popup(Widget):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.modal = True
        self.can_focus = True

    def render(self, surface):
        surface.draw_box(0, 0, self.width, self.height, self.style, fill=" ")
        surface.draw_text(2, 1, "Esc closes", self.style)

    async def on_key(self, event):
        if event.matches("escape"):
            self.parent.remove(self)
        return True  # a modal keeps every key


class Screen(Widget):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.can_focus = True
        self.seen = []

    async def on_key(self, event):
        self.seen.append(event.name)
        if event.matches("f2"):
            popup = Popup()
            popup.pin_rect(5, 2, 20, 3)  # bound, or it would fill the screen
            self.application.overlay(popup)
        return True


screen = Screen()
app = Application(screen, terminal=FakeTerminal(40, 10))
screen.focus()
modals = []
run_app(app, [
    KeyEvent("f2"),
    lambda app: modals.append(app.modal),
    KeyEvent("a", "a"),          # goes to the popup, not to the screen
    KeyEvent("escape"),
    KeyEvent("b", "b"),          # back to the screen
])
assert isinstance(modals[0], Popup)
assert screen.seen == ["f2", "b"]
assert app.focused is screen and app.modal is None
```

Οι διάλογοι, τα παράθυρα και τα μενού είναι χτισμένα πάνω σε αυτό· η `Dialog.execute()` του navml επικαλύπτει τον
εαυτό της και απαντά όταν κλείνει ([Διάλογοι και στοιχεία ελέγχου](09-dialogs-and-controls.md)). Η γεωμετρία ενός
διαλόγου πρέπει να είναι συνδεδεμένη για τον ίδιο λόγο με του αναδυόμενου widget εδώ.

## Ο δρομέας

Ο δρομέας του τερματικού εμφανίζεται μόνο εκεί όπου τον ζητά ένα widget της διαδρομής εστίασης. Η
[`cursor_position()`](../../reference/navkit/widget.md#widgetcursor_position) επιστρέφει `(x, y)` στις συντεταγμένες
του ίδιου του widget, ή `None`. Το σχήμα του είναι η ιδιότητα στυλ
[`caret`](../../reference/navkit/widget.md#widgetcaret).

<!-- test -->
```python
from navkit.application import Application
from navkit.events import KeyEvent
from navkit.reactive import reactive
from navkit.widget import Widget
from navigator.testing import FakeTerminal, run_app


class Line(Widget):
    text: str = reactive("")

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.can_focus = True

    def render(self, surface):
        surface.fill(0, 0, self.width, 1, " ", self.style)
        surface.draw_text(0, 0, self.text, self.style)

    def cursor_position(self):
        return (len(self.text), 0)

    async def on_key(self, event):
        if event.is_printable:
            self.text += event.char
            return True
        if event.matches("backspace"):
            self.text = self.text[:-1]
            return True
        return False


line = Line()
app = Application(line, terminal=FakeTerminal(20, 1))
line.focus()
run_app(app, [KeyEvent("h", "h"), KeyEvent("i", "i"), KeyEvent("x", "x"), KeyEvent("backspace")])
assert line.text == "hi"
assert line.cursor_position() == (2, 0)
```
