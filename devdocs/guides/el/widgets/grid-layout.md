<!-- source: 579f523063ca -->
# GridLayout

Παιδιά σε ίσα κελιά, σε σταθερό αριθμό στηλών, που γεμίζουν γραμμή προς γραμμή. Δεν σχεδιάζει τίποτα η ίδια: μόνο
τοποθετεί τα παιδιά της, γι' αυτό εμφανίζεται εδώ να κρατά ένα αριθμητικό πληκτρολόγιο από κουμπιά σε έναν διάλογο.

![Ένας διάλογος με εννέα κουμπιά σε πλέγμα τρία επί τρία](../../en/widgets/shots/grid-layout.svg)

## Σε σήμανση

Τα παιδιά δεν παίρνουν `x`, `y` ή μέγεθος: η διάταξη δίνει στο καθένα ένα κελί. Η ίδια η διάταξη τοποθετείται όπως κάθε
άλλο παιδί του διαλόγου.

```nml
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.layout.grid_layout import GridLayout

#: A keypad.
KeypadDialog(Dialog):
    modal_width: 34
    modal_height: 14
    title: "Keypad"
    buttons: "ok"

    GridLayout:
        id: keys
        x: 2
        y: 2
        width: 30
        height: 8
        columns: 3
        spacing: 1

        Button:
            text: "~7~"
        Button:
            text: "~8~"
        Button:
            text: "~9~"
        Button:
            text: "~4~"
        Button:
            text: "~5~"
        Button:
            text: "~6~"
        Button:
            text: "~1~"
        Button:
            text: "~2~"
        Button:
            text: "~3~"
```

## Σε Python

<!-- shot: 40x16 -->
```python
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.layout.grid_layout import GridLayout


def example() -> Dialog:
    dialog = Dialog(title="Keypad", buttons="ok", modal_width=34, modal_height=14)
    keys = GridLayout(parent=dialog, x=2, y=2, width=30, height=8, columns=3, spacing=1)
    for digit in "789456123":
        Button(f"~{digit}~", parent=keys)
    return dialog
```

Ένα παιδί που προστίθεται αργότερα (`keys.add(...)`) ή που κρύβεται (`button.visible = False`) αναδιατάσσει τα
υπόλοιπα: ένα κρυμμένο παιδί δεν παίρνει κελί.

## Ιδιότητες

| Ιδιότητα | Προεπιλογή | Τι είναι |
|---|---|---|
| `columns` | `1` | Πόσα κελιά ανά γραμμή. Οι γραμμές είναι όσες χρειάζονται τα ορατά παιδιά. |
| `spacing` | `0` | Κενά κελιά ανάμεσα σε δύο στήλες και ανάμεσα σε δύο γραμμές. |

Κάθε στήλη είναι εξίσου πλατιά με κάθε άλλη και κάθε γραμμή εξίσου ψηλή· τα κελιά που περισσεύουν από τη διαίρεση
πηγαίνουν στις τελευταίες στήλες και γραμμές. Δεν υπάρχουν συγχωνεύσεις κελιών ούτε μεγέθη ανά στήλη, και οι υποδείξεις
`basis` και `grow` των παιδιών αγνοούνται.

## Δείτε επίσης

- [`GridLayout` στην αναφορά βιβλιοθήκης](../../../reference/navml/widgets/layout/grid_layout/grid_layout.md#gridlayout)
- [HorizontalLayout](horizontal-layout.md), [VerticalLayout](vertical-layout.md), [DockLayout](dock-layout.md),
  [StackLayout](stack-layout.md)
- [Διάλογοι και στοιχεία ελέγχου](../09-dialogs-and-controls.md#διατάξεις)
