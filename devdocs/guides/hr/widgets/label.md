<!-- source: b17231b80132 -->
# Label

Natpis koji pripada kontroli pokraj sebe: Turbo Visionov `TLabel`. Njegovo označeno slovo, ili klik na njega, stavlja
tipkovnicu u kontrolu koju imenuje njegov `link`, a osvijetljen je dok ta kontrola ima tipkovnicu.

![Dva natpisa pokraj dva retka za unos u dijaloškom okviru](../../en/widgets/shots/label.svg)

## U označavanju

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

`link` prima `id` iz istog dokumenta. Natpis i njegov redak jedan uz drugi dovoljno su česti da imaju vlastiti
widget: [Field](field.md).

## U Pythonu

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

## Svojstva

| Svojstvo | Zadano | Što je |
|---|---|---|
| `text` | `""` | Natpis, s jednim nizom `~A~` koji označava slovo koje do njega dovodi. |
| `align` | `"left"` | `left`, `center` ili `right`. |
| `link` | `None` | Kontrola kojoj ovaj natpis pripada; u označavanju, `id` iz istog dokumenta. |

## Tipke

| Tipka | Što radi |
|---|---|
| Alt+slovo | Stavlja tipkovnicu u povezanu kontrolu, a slovo je ono koje označava `~` |

Klik na natpis čini isto. Sam natpis nikad ne uzima tipkovnicu.

## Vidi također

- [`Label` u referentnom priručniku knjižnice](../../../reference/navml/widgets/dialog/label/label.md#label)
- [Field](field.md), [StaticText](static-text.md), [InputLine](input-line.md)
- [Dijaloški okviri i kontrole](../09-dialogs-and-controls.md)
