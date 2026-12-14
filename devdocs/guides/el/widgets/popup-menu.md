<!-- source: 2dc25dfcc489 -->
# PopupMenu

Ένα πλαίσιο μενού που ανοίγει μόνο του, οπουδήποτε, και απαντά με την καταχώριση που επιλέχθηκε: το `TMenuPopup` του
Turbo Vision, αυτό που εκτελούσε το DOS Navigator για να προσφέρει τα γράμματα μονάδων πάνω από ένα πλαίσιο. Εκτελείται
όπως ένας διάλογος: το `execute()` επιστρέφει το `MenuItem` που επιλέχθηκε, ή None για Esc.

![Ένα αναδυόμενο μενού με τίτλο "Go to" και το υπομενού του Recent ανοιχτό δίπλα του](../../en/widgets/shots/popup-menu.svg)

Οι καταχωρίσεις του δεν χρειάζονται εντολή: το αναδυόμενο μενού απαντά με το στοιχείο και ο καλών ενεργεί με βάση αυτό.
Ένα στοιχείο που ονομάζει εντολή είναι γκριζαρισμένο όσο τίποτα δεν μπορεί να την εκτελέσει.

## Σε σήμανση

Οι καταχωρίσεις είναι ένα `SubMenu`, δηλωμένο όπως κάθε μενού· το αναδυόμενο μενού φτιάχνεται και εκτελείται από την
Python:

```nml
from navml.widgets.menu.menu_item import MenuItem
from navml.widgets.menu.menu_line import MenuLine
from navml.widgets.menu.sub_menu import SubMenu

#: Where Go to can take a panel.
GoToMenu(SubMenu):
    text: "Go to"
    footer: "Ins add"
    MenuItem: text='~1~ /home/user'
    MenuItem: text='~2~ /etc'
    MenuItem: text='~3~ /var/log'
    MenuLine:
    SubMenu: text='~R~ecent'
        id: recent
        MenuItem: text='/srv/backup'
        MenuItem: text='/tmp'
```

## Σε Python

<!-- shot: 50x12 -->
```python
from navml.widgets.menu.popup_menu import PopupMenu
from navml.widgets.menu.sub_menu import SubMenu


def example() -> PopupMenu:
    menu = SubMenu()
    for key, path in enumerate(("/home/user", "/etc", "/var/log"), 1):
        menu.add_item(f"~{key}~ {path}")
    menu.add_line()
    recent = menu.add_submenu("~R~ecent")
    recent.add_item("/srv/backup")
    recent.add_item("/tmp")
    # The box's corner at 4, 1; Recent (entry 4) opened, its first entry selected.
    return PopupMenu(menu, 4, 1, title="Go to", submenu=(4, 0))
```

Εκτελέστε το από μια εργασία που ξεκινά ο χειριστής, ποτέ με await μέσα στον χειριστή, και διαβάστε την απάντηση:

```python
from navml.widgets.menu.popup_menu import PopupMenu


async def go_to(app, menu, panel) -> None:
    popup = PopupMenu(menu, 4, 1, title="Go to", keys=("insert",))
    chosen = await popup.execute(app)
    if popup.pressed == "insert":
        ...                                    # Ins closed it on popup.selected
    elif chosen is not None:
        panel.path = chosen.text.split(" ", 1)[-1]
```

## Ιδιότητες

Όλες είναι του κατασκευαστή: `PopupMenu(menu, x, y, *, ...)`.

| Όρισμα | Προεπιλογή | Τι είναι |
|---|---|---|
| `menu` | ένα κενό `SubMenu` | Οι καταχωρίσεις. |
| `x`, `y` | `0`, `0` | Η πάνω αριστερή γωνία του πλαισίου στην οθόνη· μετακινείται πίσω μέσα σε αυτήν αν δεν χωρά. |
| `current` | `-1` | Η καταχώριση που είναι επιλεγμένη όταν ανοίγει· -1 για την πρώτη που μπορεί να είναι. |
| `title`, `footer` | `""` | Λεζάντες στο πάνω και στο κάτω περίγραμμα του πλαισίου. |
| `behind` | `None` | Το widget από τη σκοπιά του οποίου κρίνεται αν η εντολή μιας καταχώρισης είναι ενεργή. |
| `keys` | `()` | Πλήκτρα που κλείνουν το πλαίσιο στην επιλεγμένη καταχώριση· το `pressed` λέει ποιο, το `selected` πού. |
| `buttons` | `("left",)` | Τα κουμπιά του ποντικιού που επιλέγουν· ένα μενού περιβάλλοντος προσθέτει το `"right"`. |
| `submenu` | `None` | `(index, current)`: ένα υπομενού του πρώτου πλαισίου που ανοίγει αμέσως, και η καταχώρισή του που επιλέγεται. |
| `hints` | `()` | Τι γράφει η γραμμή πλήκτρων όσο είναι ανοιχτό, ως ζεύγη `(label, caption)`. |
| `help_topic` | `""` | Τι δείχνει το F1 όταν η επιλεγμένη καταχώριση δεν ονομάζει θέμα. |

Αφού κλείσει, το `selected` είναι ο δείκτης της καταχώρισης που ήταν επιλεγμένη και το `pressed` το πλήκτρο από τα
`keys` που το έκλεισε, ή None. Ένα πλαίσιο ψηλότερο από την οθόνη κόβεται στο ύψος της και κυλά.

## Πλήκτρα

| Πλήκτρο | Τι κάνει |
|---|---|
| Up, Down, Home, End | Κίνηση, με παράλειψη των διαχωριστικών και αναδίπλωση από την άκρη στην άλλη |
| PgUp, PgDn | Όσο το ύψος ενός πλαισίου, όταν κυλά |
| Enter, το σημειωμένο γράμμα | Επιλογή· ένα υπομενού ανοίγει δίπλα στην καταχώρισή του |
| Right, Left | Ανοίγει το επιλεγμένο υπομενού· κλείνει το πάνω πλαίσιο |
| Esc | Κλείνει το πάνω πλαίσιο· το τελευταίο απαντά None |
| F1 | Βοήθεια: το `help_topic` της επιλεγμένης καταχώρισης |

Ένα κλικ επιλέγει αυτό πάνω στο οποίο αφήνεται το κουμπί· ένα πάτημα έξω από κάθε πλαίσιο κλείνει το αναδυόμενο μενού.

## Δείτε επίσης

- [`PopupMenu` στην αναφορά βιβλιοθήκης](../../../reference/navml/widgets/menu/popup_menu/popup_menu.md#popupmenu)
- [MenuBox](menu-box.md), [ContextMenu](context-menu.md), [MenuBar](menu-bar.md)
- [Παράθυρα και μενού](../10-windows-and-menus.md)
