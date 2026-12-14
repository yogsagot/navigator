<!-- source: 61af99a2ba22 -->
# VerticalLayout

Παιδιά το ένα κάτω από το άλλο, από πάνω προς τα κάτω, το καθένα όσο πλατύ είναι η διάταξη. Η διάταξη υπολογίζει το
ύψος κάθε παιδιού, οπότε τα παιδιά της δεν παίρνουν `y`, `height` ή `anchors`: το καθένα ζητά χώρο με τις υποδείξεις
στυλ `basis` και `grow`. Μια διάταξη δεν σχεδιάζει τίποτα η ίδια.

![Μια στήλη από γραμμές εισαγωγής με ετικέτες και μια σειρά κουμπιών στο κάτω μέρος της](../../en/widgets/shots/vertical-layout.svg)

## Σε σήμανση

```nml
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label
from navml.widgets.layout.horizontal_layout import HorizontalLayout
from navml.widgets.layout.vertical_layout import VerticalLayout

#: A column of captions and lines, then a row of buttons kept at the foot.
ConnectDialog(Dialog):
    modal_width: 40
    modal_height: 12
    title: "Connect"
    buttons: "none"

    VerticalLayout:
        x: 2
        y: 1
        anchors:
            right: 2
            bottom: 1

        Label:
            text: "~H~ost"
            link: host
            style:
                basis: 1
                grow: 0

        InputLine:
            id: host
            style:
                basis: 1
                grow: 0

        Label:
            text: "~U~ser"
            link: user
            style:
                basis: 1
                grow: 0

        InputLine:
            id: user
            style:
                basis: 1
                grow: 0

        #: Nothing in it: it takes the rows left over.
        Label:

        HorizontalLayout:
            spacing: 2
            justify: "center"
            style:
                basis: 2
                grow: 0

            Button:
                text: "~C~onnect"
                default: True
                style:
                    basis: 12
                    grow: 0

            Button:
                text: "Cancel"
                style:
                    basis: 10
                    grow: 0
```

Κάθε παιδί έχει σταθερό basis και `grow: 0` εκτός από την κενή ετικέτα, που παίρνει ό,τι περισσεύει: κάντε τον
διάλογο ψηλότερο και τα κουμπιά μένουν στο κάτω μέρος. Μια διάταξη μέσα σε διάταξη είναι ο τρόπος να χτιστεί ένα
πλαίσιο από γραμμές και στήλες.

## Σε Python

<!-- shot: 46x14 -->
```python
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label
from navml.widgets.layout.horizontal_layout import HorizontalLayout
from navml.widgets.layout.vertical_layout import VerticalLayout

FIXED = {"basis": 1, "grow": 0}


def example() -> Dialog:
    dialog = Dialog(title="Connect", modal_width=40, modal_height=12, buttons="none")
    column = VerticalLayout(parent=dialog, x=2, y=1, width=36, height=9)
    for caption, value in (("~H~ost", "example.org"), ("~U~ser", "guest")):
        line = InputLine(value=value, inline_style=FIXED)
        Label(parent=column, text=caption, link=line, inline_style=FIXED)
        column.add(line)
    Label(parent=column)                                      # grows: the rest
    buttons = HorizontalLayout(parent=column, spacing=2, justify="center",
                               inline_style={"basis": 2, "grow": 0})
    Button("~C~onnect", parent=buttons, default=True, inline_style={"basis": 12, "grow": 0})
    Button("Cancel", parent=buttons, inline_style={"basis": 10, "grow": 0})
    return dialog
```

## Ιδιότητες

| Ιδιότητα | Προεπιλογή | Τι είναι |
|---|---|---|
| `spacing` | `0` | Κενές γραμμές ανάμεσα σε δύο ορατά παιδιά. |
| `justify` | `"start"` | `start`, `center` ή `end`: πού κάθονται τα παιδιά όταν κανένα δεν μεγαλώνει και δεν γεμίζουν τη στήλη. |

Κάθε παιδί φέρει δύο υποδείξεις στυλ, που τις διαβάζει η διάταξη:

| Υπόδειξη | Προεπιλογή | Τι είναι |
|---|---|---|
| `basis` | `0` | Οι γραμμές που ζητά το παιδί, που δίνονται πρώτα, με τη σειρά. |
| `grow` | `1` | Το βάρος του σε ό,τι περισσεύει αφού δοθεί κάθε basis· το `0` το κρατά στο basis του. |

Ένα κρυφό παιδί δεν παίρνει ούτε χώρο ούτε διάστημα, οπότε η απόκρυψή του κλείνει το κενό. Ένα παιδί που μένει χωρίς
γραμμές περιορίζεται σε καμία αντί να στριμώξει όσα προηγούνται.

## Δείτε επίσης

- [`VerticalLayout` στην αναφορά βιβλιοθήκης](../../../reference/navml/widgets/layout/vertical_layout/vertical_layout.md#verticallayout)
- [HorizontalLayout](horizontal-layout.md), [GridLayout](grid-layout.md), [DockLayout](dock-layout.md), [StackLayout](stack-layout.md)
- [Διάλογοι και στοιχεία ελέγχου](../09-dialogs-and-controls.md#διατάξεις)
