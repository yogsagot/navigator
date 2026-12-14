<!-- source: b17231b80132 -->
# Label

Een opschrift dat bij het besturingselement ernaast hoort: Turbo Vision's `TLabel`. Zijn gemarkeerde letter, of een
klik erop, zet het toetsenbord in het besturingselement dat zijn `link` noemt, en het licht op zolang dat
besturingselement het toetsenbord heeft.

![Twee labels naast twee invoerregels in een dialoogvenster](../../en/widgets/shots/label.svg)

## In opmaak

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label

#: Ask for a user and a host.
LoginDialog(Dialog):
    modal_width: 40
    modal_height: 10
    title: "Log in"

    Label:
        x: 2
        y: 2
        width: 8
        text: "~U~ser"
        link: user

    InputLine:
        id: user
        x: 11
        y: 2
        anchors:
            right: 2

    Label:
        x: 2
        y: 4
        width: 8
        text: "~H~ost"
        link: host

    InputLine:
        id: host
        x: 11
        y: 4
        anchors:
            right: 2
```

`link` neemt een `id` uit hetzelfde document. Een opschrift en zijn regel naast elkaar is gewoon genoeg om een eigen
widget te hebben: [Field](field.md).

## In Python

<!-- shot: 46x12 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label


def example() -> Dialog:
    dialog = Dialog(title="Log in", modal_width=40, modal_height=10)
    user = InputLine(parent=dialog, x=11, y=2, width=27, value="juris")
    host = InputLine(parent=dialog, x=11, y=4, width=27)
    Label(parent=dialog, x=2, y=2, width=8, text="~U~ser", link=user)
    Label(parent=dialog, x=2, y=4, width=8, text="~H~ost", link=host)
    return dialog
```

## Eigenschappen

| Eigenschap | Standaard | Wat het is |
|---|---|---|
| `text` | `""` | Het opschrift, met één `~A~`-reeks die de letter markeert waarmee het bereikt wordt. |
| `align` | `"left"` | `left`, `center` of `right`. |
| `link` | `None` | Het besturingselement waar dit opschrift bij hoort; in opmaak een `id` uit hetzelfde document. |

## Toetsen

| Toets | Wat het doet |
|---|---|
| Alt+letter | Zet het toetsenbord in het gekoppelde besturingselement, waarbij de letter die is die `~` markeert |

Een klik op het label doet hetzelfde. Het label zelf neemt nooit het toetsenbord.

## Zie ook

- [`Label` in de bibliotheekreferentie](../../../reference/navml/widgets/dialog/label/label.md#label)
- [Field](field.md), [StaticText](static-text.md), [InputLine](input-line.md)
- [Dialoogvensters en besturingselementen](../09-dialogs-and-controls.md)
