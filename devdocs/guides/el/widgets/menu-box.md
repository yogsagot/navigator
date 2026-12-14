<!-- source: ca7062c22550 -->
# MenuBox

Ένα ανοιχτό μενού: μια στήλη καταχωρίσεων με περίγραμμα, με μία από αυτές επιλεγμένη, σχεδιασμένη όπως τη σχεδιάζει το
`TMenuBox.Draw` του Turbo Vision. Μια [MenuBar](menu-bar.md) ανοίγει ένα κάτω από τη λεζάντα της και ένα
[PopupMenu](popup-menu.md) ανοίγει ένα οπουδήποτε· ένα `MenuBox` είναι αυτό που σχεδιάζουν, και δεν δέχεται δικά του
πλήκτρα.

![Ένα πλαίσιο μενού με τίτλο "Edit", με τη δεύτερη καταχώριση επιλεγμένη και μία γκριζαρισμένη](../../en/widgets/shots/menu-box.svg)

Μια εφαρμογή σπάνια φτιάχνει μόνη της ένα πλαίσιο: γράφει το [SubMenu](menu-bar.md#submenu-menuitem-και-menuline) και
αφήνει μια γραμμή μενού ή ένα αναδυόμενο μενού να το ανοίξει. Φτιάξτε ένα απευθείας για να σχεδιάσετε ένα μενού που δεν
παίρνει το πληκτρολόγιο, όπως μια προεπισκόπηση.

## Σε σήμανση

Αυτό που δείχνει ένα πλαίσιο είναι οι καταχωρίσεις ενός `SubMenu`· το ίδιο το πλαίσιο το φτιάχνει όποιος το ανοίγει:

```nml
from navml.widgets.dialog.commands import ClipboardCopy, ClipboardCut, ClipboardPaste
from navml.widgets.menu.menu_item import MenuItem
from navml.widgets.menu.menu_line import MenuLine
from navml.widgets.menu.sub_menu import SubMenu

#: The entries an Edit box shows.
EditMenu(SubMenu):
    text: "~E~dit"
    MenuItem: text='Cu~t~', command=ClipboardCut
    MenuItem: text='~C~opy', command=ClipboardCopy
    MenuItem: text='~P~aste', command=ClipboardPaste
```

## Σε Python

<!-- shot: 32x10 -->
```python
from navml.widgets.dialog.commands import ClipboardCopy, ClipboardCut, ClipboardPaste, SelectAll
from navml.widgets.menu.menu_box import MenuBox
from navml.widgets.menu.sub_menu import SubMenu


def example() -> MenuBox:
    menu = SubMenu(text="~E~dit")
    menu.add_item("Cu~t~", ClipboardCut, key="Shift-Del")
    menu.add_item("~C~opy", ClipboardCopy, key="Ctrl-Ins")
    menu.add_item("~P~aste", ClipboardPaste, key="Shift-Ins").disabled = True
    menu.add_line()
    menu.add_item("Select ~a~ll", SelectAll)
    box = MenuBox(menu, title="Edit")
    width, height = MenuBox.measure(menu, title="Edit")
    box.pin_rect(2, 1, width, height)    # a box keeps the size it is opened with
    box.current = 1
    return box
```

Το `MenuBox.measure(menu)` είναι το `(width, height)` που παίρνει ένα πλαίσιο για το *menu*: η πλατύτερη καταχώριση
συν έξι, το πλήκτρο της και δύο κενά, ποτέ κάτω από δέκα· μία γραμμή ανά καταχώριση και δύο για το περίγραμμα. Ένα
πλαίσιο που ανοίγει μικρότερο από αυτό κυλά, με `▲` και `▼` στο περίγραμμά του όπου κρύβονται καταχωρίσεις.

## Ιδιότητες

| Όνομα | Προεπιλογή | Τι είναι |
|---|---|---|
| `menu` | `None` | Το `SubMenu` που εμφανίζεται· το πρώτο όρισμα του κατασκευαστή. |
| `current` | `-1` | Η επιλεγμένη καταχώριση, δείκτης στο `entries()`· -1 για καμία. |
| `title` | `""` | Μια λεζάντα κεντραρισμένη στο πάνω περίγραμμα· το πλαίσιο πλαταίνει για να τη χωρέσει. |
| `footer` | `""` | Μια λεζάντα κεντραρισμένη στο κάτω περίγραμμα. |
| `behind` | `None` | Το widget από τη σκοπιά του οποίου κρίνεται ποιες καταχωρίσεις είναι ενεργές. |
| `shadow` | `True` | Ρίχνει τη σκιά του Turbo Vision. |

Μια καταχώριση είναι γκριζαρισμένη όταν είναι `disabled` ή όταν τίποτα δεν μπορεί να εκτελέσει την εντολή της από το
`behind`· ένας διακόπτης που είναι ενεργός σημειώνεται με `√`. Τα τμήματά του για ένα φύλλο στυλ: `MenuBox::item` και
`MenuBox::hotkey`, το καθένα με `:selected` και `:disabled`.

## Πλήκτρα

Κανένα: η γραμμή μενού ή το αναδυόμενο μενού που το άνοιξε μετακινεί το `current` και επιλέγει. Τα `step(delta)`,
`move(delta)` και `page(delta)` είναι ο τρόπος με τον οποίο το μετακινούν, παραλείποντας τα διαχωριστικά.

## Δείτε επίσης

- [`MenuBox` στην αναφορά βιβλιοθήκης](../../../reference/navml/widgets/menu/menu_box/menu_box.md#menubox)
- [MenuBar](menu-bar.md), [PopupMenu](popup-menu.md), [ContextMenu](context-menu.md)
- [Παράθυρα και μενού](../10-windows-and-menus.md)
