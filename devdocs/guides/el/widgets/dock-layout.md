<!-- source: c47ab470ac06 -->
# DockLayout

Παιδιά προσδεμένα στις άκρες, και ό,τι απομένει στη μέση γεμισμένο. Κάθε παιδί λέει πού με την υπόδειξη στυλ `dock`
και πόσο παχύ με το `basis` του. Η ίδια δεν σχεδιάζει τίποτα· εδώ κρατά δύο λίστες και δύο γραμμές κειμένου σε έναν
διάλογο.

![Ένας διάλογος με μια γραμμή προσδεμένη πάνω, μία κάτω, μια λίστα αριστερά και μια λίστα που γεμίζει τα υπόλοιπα](../../en/widgets/shots/dock-layout.svg)

## Σε σήμανση

Οι υποδείξεις μπαίνουν στο μπλοκ `style:` του παιδιού. Τα παιδιά των άκρων κόβουν τις λωρίδες τους από ό,τι απομένει
με τη σειρά που εμφανίζονται, οπότε το πρώτο `top` είναι το ψηλότερο και ένα `left` μετά από αυτό ξεκινά κάτω από
αυτό.

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.list_viewer import ListViewer
from navml.widgets.dialog.static_text import StaticText
from navml.widgets.layout.dock_layout import DockLayout

#: A browser: folders on the left, their files filling the rest.
BrowseDialog(Dialog):
    modal_width: 50
    modal_height: 15
    title: "Browse"
    buttons: "ok"

    DockLayout:
        x: 2
        y: 2
        width: 46
        height: 8

        StaticText:
            text: "/home/user"
            style:
                dock: top
                basis: 1

        StaticText:
            text: "3 folders, 4 files"
            style:
                dock: bottom
                basis: 1

        ListViewer:
            id: folders
            items: ["bin", "docs", "src"]
            style:
                dock: left
                basis: 14

        ListViewer:
            id: files
            items: ["LICENSE", "Makefile", "README.md", "setup.cfg"]
```

## Σε Python

Οι ίδιες υποδείξεις δίνονται με το `merge_style`, ως αντιστοίχιση ή ως συμβολοσειρά δηλώσεων:

<!-- shot: 56x17 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.list_viewer import ListViewer
from navml.widgets.dialog.static_text import StaticText
from navml.widgets.layout.dock_layout import DockLayout


def example() -> Dialog:
    dialog = Dialog(title="Browse", buttons="ok", modal_width=50, modal_height=15)
    dock = DockLayout(parent=dialog, x=2, y=2, width=46, height=8)
    path = StaticText(parent=dock, text="/home/user")
    path.merge_style({"dock": "top", "basis": 1})
    count = StaticText(parent=dock, text="3 folders, 4 files")
    count.merge_style("dock: bottom; basis: 1")
    folders = ListViewer(parent=dock, items=["bin", "docs", "src"])
    folders.merge_style({"dock": "left", "basis": 14})
    ListViewer(parent=dock, items=["LICENSE", "Makefile", "README.md", "setup.cfg"])  # fills the rest
    return dialog
```

## Υποδείξεις, διαβασμένες από κάθε παιδί

| Υπόδειξη | Προεπιλογή | Τι είναι |
|---|---|---|
| `dock` | `fill` | `top`, `bottom`, `left`, `right`, `fill` ή `none`. |
| `basis` | `0` | Το πάχος του παιδιού κατά μήκος της άκρης του: γραμμές για `top` και `bottom`, στήλες για `left` και `right`. |

- Κάθε παιδί `fill` παίρνει **το ίδιο** ορθογώνιο που απομένει, οπότε πολλά τέτοια παιδιά είναι στρώσεις, τα
  μεταγενέστερα σχεδιασμένα πάνω από τα προγενέστερα· τοποθετούνται μετά από κάθε άκρη, όπου κι αν βρίσκονται ανάμεσα
  στα παιδιά.
- Το `none` αφήνει τη γεωμετρία του παιδιού ως έχει: για κάτι που αιωρείται πάνω από τα υπόλοιπα.
- Ένα κρυμμένο παιδί δεν παίρνει λωρίδα, και τα άλλα παίρνουν τον χώρο του.

Η διάταξη δεν έχει δικές της ιδιότητες.

## Δείτε επίσης

- [`DockLayout` στην αναφορά βιβλιοθήκης](../../../reference/navml/widgets/layout/dock_layout/dock_layout.md#docklayout)
- [StackLayout](stack-layout.md), [HorizontalLayout](horizontal-layout.md), [VerticalLayout](vertical-layout.md),
  [GridLayout](grid-layout.md)
- [Διάλογοι και στοιχεία ελέγχου](../09-dialogs-and-controls.md#διατάξεις)
