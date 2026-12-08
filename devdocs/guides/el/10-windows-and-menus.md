<!-- source: 805c5d2b0d41 -->
# Παράθυρα και μενού

Τα παράθυρα βρίσκονται σε ένα [`Desktop`](../../reference/navml/widgets/desktop/desktop.md#desktop) και
επικαλύπτονται· το καθένα είναι ένα [`Window`](../../reference/navml/widgets/window/window.md#window) που ο χρήστης
μπορεί να σύρει, να αλλάξει μέγεθος, να μεγιστοποιήσει και να κλείσει. Τα μενού είναι δέντρα από αόρατα widget
στοιχείων που τα εμφανίζει ένα [`MenuBar`](../../reference/navml/widgets/menu/menu_bar/menu_bar.md#menubar) ή ένα
[`PopupMenu`](../../reference/navml/widgets/menu/popup_menu/popup_menu.md#popupmenu).

## Ένα παράθυρο σε σήμανση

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
    height = 15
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

- **Το ορθογώνιο είναι κατάσταση.** Η μεταφορά, η αλλαγή μεγέθους και η μεγιστοποίηση αναθέτουν τα `x`, `y`, `width`
  και `height`, οπότε δώστε τους αρχικές τιμές με `=`, ποτέ με σύνδεση.
- Το `first_focus` ονομάζει το στοιχείο ελέγχου στο οποίο πηγαίνει το πληκτρολόγιο κάθε φορά που το παράθυρο γίνεται
  ενεργό.
- Τα `zoomable`, `resizable`, `closable` και `tileable` (όλα ενεργά από προεπιλογή) απενεργοποιούν τα αντίστοιχα
  μέρη του πλαισίου του παραθύρου.
- Το `zoomed = True` το ανοίγει να γεμίζει την επιφάνεια εργασίας.

## Άνοιγμα, μεταφορά μπροστά και κλείσιμο

```python
from navml.widgets import Desktop, Window

desktop = Desktop()
notes = desktop.open(Window(title="Notes", x=2, y=1, width=30, height=10))
log = desktop.open(Window(title="Log", x=10, y=4, width=30, height=10))

desktop.active_window          # log: the last opened is on top
desktop.activate(notes)        # bring notes forward with its keyboard
desktop.windows()              # bottom to top
desktop.window_numbered(1)     # notes: Win+1 / Alt+Shift+F1
notes.close()                  # off the desktop; the next one is activated
```

| Κλήση | Τι κάνει |
|---|---|
| [`Desktop.open(window)`](../../reference/navml/widgets/desktop/desktop.md#desktopopen) | το προσθέτει στην κορυφή, το αριθμεί, του δίνει το πληκτρολόγιο |
| [`Desktop.activate(window)`](../../reference/navml/widgets/desktop/desktop.md#desktopactivate) | το φέρνει μπροστά και επιστρέφει το πληκτρολόγιο στο στοιχείο ελέγχου που το είχε |
| [`Window.move_to(x, y)`](../../reference/navml/widgets/window/window.md#windowmove_to), [`resize_to(w, h)`](../../reference/navml/widgets/window/window.md#windowresize_to), [`locate(x, y, w, h)`](../../reference/navml/widgets/window/window.md#windowlocate) | το τοποθετεί, μέσα στην επιφάνεια εργασίας και όχι κάτω από το ελάχιστο μέγεθός του |
| [`Window.toggle_zoom()`](../../reference/navml/widgets/window/window.md#windowtoggle_zoom) | γεμίζει την επιφάνεια εργασίας ή επιστρέφει |
| [`Window.begin_move()`](../../reference/navml/widgets/window/window.md#windowbegin_move) | Ctrl+F5: τα βέλη μετακινούν, τα Shift+βέλη αλλάζουν μέγεθος, το Enter κρατά, το Esc αναιρεί |
| [`Desktop.tile()`](../../reference/navml/widgets/desktop/desktop.md#desktoptile), [`cascade()`](../../reference/navml/widgets/desktop/desktop.md#desktopcascade), [`close_all()`](../../reference/navml/widgets/desktop/desktop.md#desktopclose_all) | *Παράθυρο > Παράθεση*, *Διαδοχή*, *Κλείσιμο όλων* |
| [`Window.request_close()`](../../reference/navml/widgets/window/window.md#windowrequest_close) | κλείνει όπως ζήτησε ο χρήστης: ρωτά πρώτα αν το παράθυρο πρέπει |
| [`Window.close()`](../../reference/navml/widgets/window/window.md#windowclose) | κλείνει τώρα, χωρίς ερωτήσεις |

Το `Desktop.open_windows` είναι μια αντιδραστική πλειάδα (tuple) των παραθύρων, που αντικαθίσταται όταν ένα ανοίγει
ή κλείνει· συνδεθείτε σε αυτήν για να τα εμφανίσετε όλα. Το *Παράθυρο > Λίστα* (Alt+0) είναι η εντολή
`WindowManager`, την οποία εκτελεί η επιφάνεια εργασίας· απαριθμεί κάθε παράθυρο με τη
[`list_name()`](../../reference/navml/widgets/window/window.md#windowlist_name), την οποία ένα παράθυρο μπορεί να
υπερκαλύψει.

Τα πλήκτρα της ίδιας της επιφάνειας εργασίας: Ctrl+F5 μέγεθος/μετακίνηση, Alt+Z μεγιστοποίηση, F9/Shift+F9
επόμενο/προηγούμενο, Ctrl+F4 κλείσιμο, Alt+0 η λίστα.

## Ερώτηση πριν από το κλείσιμο

Ένα παράθυρο που έχει κάτι να χάσει το δηλώνει στη
[`must_ask()`](../../reference/navml/widgets/window/window.md#windowmust_ask), που είναι σύγχρονη, και ρωτά στην
[`ask_to_close()`](../../reference/navml/widgets/window/window.md#windowask_to_close), που μπορεί να εμφανίσει
διάλογο. Το εικονίδιο κλεισίματος, το Ctrl+F4, το *Κλείσιμο όλων* και η έξοδος από το πρόγραμμα περνούν όλα από
αυτές.

<!-- test -->
```python
from navkit.application import Application
from navkit.events import KeyEvent
from navkit.widget import Widget
from navml.widgets import Desktop, Dialog, Window
from navigator.testing import FakeTerminal, Until, run_app


class Notes(Window):
    def __init__(self, **kwargs) -> None:
        super().__init__(**kwargs)
        self.changed = True

    def must_ask(self) -> bool:
        return self.changed

    async def ask_to_close(self) -> bool:
        answer = await Dialog(
            title=self.title, prompt="Discard the changes?", buttons="yes-no"
        ).execute(self.application)
        return answer is True


root = Widget()
desktop = Desktop(parent=root)
desktop.fill_parent()
app = Application(root, terminal=FakeTerminal(80, 24))

notes = desktop.open(Notes(title="One", x=2, y=1, width=30, height=10))
other = desktop.open(Window(title="Two", x=10, y=4, width=30, height=10))
assert [w.number for w in desktop.windows()] == [1, 2]

desktop.tile()                       # one above the other
assert (notes.y, other.y) == (0, 12)

desktop.activate(notes)
run_app(app, [
    KeyEvent(key="f4", ctrl=True),   # Ctrl+F4: close the active window
    Until(lambda app: isinstance(app.modal, Dialog)),
    KeyEvent(key="enter"),           # Yes
    Until(lambda app: notes not in desktop.windows()),
])
assert desktop.active_window is other and other.number == 1
```

## Η γραμμή μενού σε σήμανση

Τα μενού γράφονται ως δέντρο. Το `SubMenu` ανοίγει ένα πλαίσιο, το `MenuItem` ζητά μια εντολή, το `MenuLine` είναι
διαχωριστικό. Η μορφή σε μία γραμμή κρατά κάθε στοιχείο σε μία γραμμή:

```nml
from navml.commands import CascadeWindows, CloseWindow, NextWindow, TileWindows, WindowManager, ZoomWindow
from navml.widgets.menu.menu_bar import MenuBar
from navml.widgets.menu.menu_item import MenuItem
from navml.widgets.menu.menu_line import MenuLine
from navml.widgets.menu.sub_menu import SubMenu

#: The application's menu.
MainMenu(MenuBar):
    SubMenu: text='~W~indow'
        id: window
        tooltip: "Arrange and switch windows"
        MenuItem: text='~Z~oom', command=ZoomWindow
        MenuItem: text='~N~ext', command=NextWindow
        MenuLine:
        MenuItem: text='~T~ile', command=TileWindows
        MenuItem: text='C~a~scade', command=CascadeWindows
        SubMenu: text='~M~ore'
            id: window_more
            MenuItem: text='~L~ist...', command=WindowManager, key='Alt-0'
        MenuLine:
        MenuItem: text='~C~lose', command=CloseWindow
            tooltip: "Close the active window"
```

- Ένα στοιχείο του οποίου την εντολή δεν μπορεί να εκτελέσει τίποτα αυτή τη στιγμή είναι γκριζαρισμένο· ένα στοιχείο
  χωρίς `command` είναι πάντα γκριζαρισμένο.
- Το `key` εμφανίζεται μόνο όσο κανένας πίνακας πλήκτρων δεν δεσμεύει την εντολή· ένα δεσμευμένο πλήκτρο διαβάζεται
  από την αντιστοίχιση.
- Το `tooltip` εμφανίζεται πάνω από το ανοιχτό μενού· το `help_topic` είναι ό,τι δείχνει το F1 όσο το στοιχείο είναι
  επισημασμένο.
- Ένα ✓ δίπλα σε ένα στοιχείο είναι η `checks()` της εντολής (μια γραμμή `checked:` σε ένα μπλοκ `commands:`)· το
  `ticked: True` το σημειώνει έτσι κι αλλιώς.
- Δώστε σε κάθε υπομενού ένα `id`: έτσι το βρίσκει η Python (`main_menu.window`).

## Το δικό του μενού ενός παραθύρου

Ένα παιδί `SubMenu` ενός παραθύρου μπαίνει στη γραμμή όσο αυτό το παράθυρο είναι ενεργό, στη θέση που ορίζουν τα
`after`/`before` (μια αγγλική λεζάντα της γραμμής). Το `local_menu` κάνει το ίδιο μενού μενού του δεξιού κλικ και
του Shift+F10:

```nml
from navml.commands import CloseWindow, ZoomWindow
from navml.widgets.menu.menu_item import MenuItem
from navml.widgets.menu.menu_line import MenuLine
from navml.widgets.menu.sub_menu import SubMenu
from navml.widgets.window import Window

GameWindow(Window):
    title: "Game"
    local_menu: game_menu

    SubMenu: text='~G~ame', after='File'
        id: game_menu
        tooltip: "This window's commands"
        MenuItem: text='~Z~oom', command=ZoomWindow
        MenuLine:
        MenuItem: text='~C~lose', command=CloseWindow
```

Η γραμμή εμφανίζει τέτοια μενού όταν το
[`context`](../../reference/navml/widgets/menu/menu_bar/menu_bar.md#menubarcontext) της είναι το παράθυρο· ο
Navigator το συνδέει με το ενεργό παράθυρο της επιφάνειας εργασίας.

## Μενού από την Python

Τα `MenuBar` και `SubMenu` μοιράζονται τις μεθόδους του
[`MenuContainer`](../../reference/navml/widgets/menu/sub_menu/sub_menu.md#menucontainer). Ένα σημείο αναφοράς
(`before=`, `after=`, `remove_entry`) είναι ένα στοιχείο, η αγγλική του λεζάντα χωρίς τα `~`, ή μια
εντολή.

<!-- test -->
```python
from navkit.commands import Command
from navml.widgets import MenuBar


class Greet(Command):
    title = "Greet"


bar = MenuBar()
file = bar.add_submenu("~F~ile")
file.add_item("~O~pen", key="F3")
file.add_line()
file.add_item("~Q~uit")
file.add_item("~G~reet", Greet, before="Quit")

assert [getattr(e, "text", "---") for e in file.entries()] == ["~O~pen", "---", "~G~reet", "~Q~uit"]
assert bar.item_for(Greet).text == "~G~reet"
assert [e.text for e in bar.path_to(Greet)] == ["~F~ile", "~G~reet"]

file.entry("Open").disabled = True    # greyed whatever its command says
file.entry("Quit").hidden = True      # left out of the box
file.move_entry(Greet, after="Open")
file.remove_entry(Greet)
```

## Αναδυόμενα μενού

Ένα [`PopupMenu`](../../reference/navml/widgets/menu/popup_menu/popup_menu.md#popupmenu) εμφανίζει ένα `SubMenu`
οπουδήποτε και απαντά με το `MenuItem` που επιλέχθηκε, ή `None`. Όπως ένας διάλογος, ξεκινά με `spawn` και εκεί
γίνεται το await.

<!-- test -->
```python
from navkit.application import Application
from navkit.events import KeyEvent
from navkit.widget import Widget
from navml.widgets import PopupMenu, SubMenu
from navigator.testing import FakeTerminal, Until, run_app

sort = SubMenu()
for caption in ("By ~n~ame", "By ~s~ize", "By ~d~ate"):
    sort.add_item(caption)       # no command: a choice, never greyed

chosen = []


async def pick(app: Application) -> None:
    item = await PopupMenu(sort, 5, 2, title="Sort").execute(app)
    chosen.append(item.text if item is not None else None)


app = Application(Widget(), terminal=FakeTerminal(60, 16))
run_app(app, [
    lambda app: app.spawn(pick(app)),
    KeyEvent(key="s", char="s"),
    Until(lambda app: chosen),
])
assert chosen == ["By ~s~ize"]
```

## Μενού περιβάλλοντος

Ένα δεξί κλικ, το πλήκτρο Menu ή το Shift+F10 ανοίγει το μενού περιβάλλοντος ενός widget. Ένα παράθυρο το παίρνει
από το `local_menu`. Κάθε άλλο widget αναμειγνύει το
[`ContextMenuHost`](../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenuhost) και κρατά ένα
παιδί [`ContextMenu`](../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenu), το οποίο δεν
μπαίνει ποτέ στη γραμμή:

```python
from navml.widgets import ContextMenu, ContextMenuHost, ListViewer
from navml.widgets.dialog.commands import ClipboardCopy


class FileList(ContextMenuHost, ListViewer):
    def __init__(self, **kwargs) -> None:
        super().__init__(**kwargs)
        menu = ContextMenu(parent=self)
        menu.add_item("~C~opy", ClipboardCopy)

    def prepare_context(self, x: int, y: int) -> None:
        index = self.index_at(x, y)          # move to the row clicked first
        if index is not None:
            self.cursor = index
```

Η εντολή που επιλέχθηκε εκτελείται από τον host, όχι από ό,τι είχε το πληκτρολόγιο. Υπερκαλύψτε τη
[`context_menu()`](../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenuhostcontext_menu) για να
φτιάξετε ένα μενού που εξαρτάται από ό,τι βρίσκεται κάτω από τον δείκτη.

## Η παλέτα εντολών

Το Alt+Shift+P ανοίγει την παλέτα εντολών του Navigator: κάθε ενεργό ή γκριζαρισμένο `MenuItem` με εντολή, από το
σημείο όπου βρισκόταν το πληκτρολόγιο, συν κάθε εντολή με τίτλο που δεσμεύει εκεί ένας πίνακας πλήκτρων. Μια νέα
εντολή δεν χρειάζεται τίποτα επιπλέον για να εμφανιστεί: αρκεί ένα στοιχείο μενού ή μια αντιστοίχιση πλήκτρων με
`title`.
