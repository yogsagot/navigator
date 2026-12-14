<!-- source: ca34f140d756 -->
# MenuBar

Η σειρά των μενού κατά μήκος της κορυφής της οθόνης: το `TMenuBar` του Turbo Vision. Το F10 ή το Alt+γράμμα ανοίγει ένα
μενού. Τα μενού του είναι [SubMenu](#submenu-menuitem-και-menuline)· το καθένα κρατά στοιχεία, διαχωριστικά και
περαιτέρω υπομενού.

![Μια γραμμή μενού με ανοιχτό το μενού File](../../en/widgets/shots/menu-bar.svg)

## Σε σήμανση

Τα μενού γράφονται ως δέντρο. Η ενσωματωμένη μορφή κρατά κάθε καταχώριση σε μία γραμμή:

```nml
from navml.commands import CascadeWindows, CloseWindow, NextWindow, TileWindows, ZoomWindow
from navml.widgets.menu.menu_bar import MenuBar
from navml.widgets.menu.menu_item import MenuItem
from navml.widgets.menu.menu_line import MenuLine
from navml.widgets.menu.sub_menu import SubMenu

#: The application's menu.
MainMenu(MenuBar):
    SubMenu: text='~F~ile'
        id: file
        MenuItem: text='~O~pen...', key='F3'
        MenuItem: text='~S~ave', key='F2'
        MenuLine:
        MenuItem: text='E~x~it', key='Alt-X'
    SubMenu: text='~W~indow'
        id: window
        tooltip: "Arrange and switch windows"
        MenuItem: text='~Z~oom', command=ZoomWindow
        MenuItem: text='~N~ext', command=NextWindow
        MenuLine:
        MenuItem: text='~T~ile', command=TileWindows
        MenuItem: text='C~a~scade', command=CascadeWindows
        MenuLine:
        MenuItem: text='~C~lose', command=CloseWindow
```

Δώστε σε κάθε υπομενού ένα `id`: έτσι το βρίσκει η Python (`main_menu.window`).
Τα στοιχεία του File δεν ονομάζουν ακόμη εντολή, γι' αυτό εμφανίζονται γκριζαρισμένα: δώστε στο καθένα το `command=`
μιας εντολής που χειρίζεται η εφαρμογή σας, όπως κάνει το παράδειγμα σε Python παρακάτω.

## Σε Python

Τα `MenuBar` και `SubMenu` μοιράζονται τις ίδιες μεθόδους για τη δημιουργία και την αλλαγή μενού. Ένα σημείο αναφοράς
(`before=`, `after=`) είναι μια καταχώριση, η αγγλική λεζάντα της χωρίς τα tilde ή μια εντολή.

<!-- shot: 60x10 -->
```python
from navkit.commands import Command
from navml.commands import NextWindow, ZoomWindow
from navml.widgets.menu.menu_bar import MenuBar


class Open(Command):
    title = "Open"


class Save(Command):
    title = "Save"


class SaveAs(Command):
    title = "Save as"


class Exit(Command):
    title = "Exit"


def example() -> MenuBar:
    bar = MenuBar(width=60, height=1)
    file = bar.add_submenu("~F~ile")
    file.add_item("~O~pen...", Open, key="F3")
    file.add_item("~S~ave", Save, key="F2")
    file.add_line()
    file.add_item("E~x~it", Exit, key="Alt-X")
    file.add_item("Save ~a~s...", SaveAs, after="Save")
    window = bar.add_submenu("~W~indow")
    window.add_item("~Z~oom", ZoomWindow)
    window.add_item("~N~ext", NextWindow)
    return bar
```

Ένα στοιχείο είναι ενεργό όσο κάτι στην εφαρμογή μπορεί να εκτελέσει την εντολή του: ένα μπλοκ `commands:` ή ένας
χειριστής `on_<command>` στο εστιασμένο widget ή σε κάποιον από τους γονείς του.

Οι καταχωρίσεις μπορούν να αλλάξουν όσο τρέχει η εφαρμογή:

```python
from navml.widgets.menu.menu_bar import MenuBar

bar = MenuBar()
file = bar.add_submenu("~F~ile")
file.add_item("~O~pen", key="F3")
file.add_item("~Q~uit")
file.entry("Open").disabled = True    # greyed whatever its command says
file.entry("Quit").hidden = True      # left out of the box
file.remove_entry("Open")
```

## SubMenu, MenuItem και MenuLine

| Widget | Τι είναι | Οι γραμμές του |
|---|---|---|
| `SubMenu` | Ένα πλαίσιο μενού, στη γραμμή ή μέσα σε άλλο μενού | `text`, `id`, `tooltip`, `help_topic`· `after`/`before` όταν ένα παράθυρο το προσθέτει στη γραμμή |
| `MenuItem` | Μία καταχώριση που ζητά μια εντολή | `text`, `command`, `key`, `tooltip`, `help_topic`, `ticked` |
| `MenuLine` | Ένα διαχωριστικό | καμία |

- Ένα στοιχείο του οποίου την εντολή τίποτα δεν μπορεί να εκτελέσει αυτή τη στιγμή είναι γκριζαρισμένο· ένα στοιχείο
  χωρίς `command` είναι πάντα γκριζαρισμένο σε μια γραμμή μενού (ένα [PopupMenu](popup-menu.md) απαντά με αυτό).
- Το `key` εμφανίζεται μόνο όσο κανένας πίνακας πλήκτρων δεν αντιστοιχίζει την εντολή· ένα αντιστοιχισμένο πλήκτρο
  διαβάζεται από την αντιστοίχιση.
- Ένα ✓ δίπλα σε ένα στοιχείο είναι το `checks()` της εντολής· το `ticked: True` το σημειώνει ούτως ή άλλως.

## Πλήκτρα

| Πλήκτρο | Τι κάνει |
|---|---|
| F10 | Ανοίγει το πρώτο μενού |
| Alt+γράμμα | Ανοίγει το μενού του οποίου η λεζάντα σημειώνει αυτό το γράμμα |
| Left, Right | Το γειτονικό μενού |
| Up, Down, Home, End | Κίνηση στο ανοιχτό μενού |
| Enter, γράμμα | Εκτελεί το τονισμένο ή το σημειωμένο στοιχείο |
| Esc | Κλείνει το μενού |

## Δείτε επίσης

- [`MenuBar` στην αναφορά βιβλιοθήκης](../../../reference/navml/widgets/menu/menu_bar/menu_bar.md#menubar)
- [MenuBox](menu-box.md), [PopupMenu](popup-menu.md), [ContextMenu](context-menu.md)
- [Παράθυρα και μενού](../10-windows-and-menus.md)
