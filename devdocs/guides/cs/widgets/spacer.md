<!-- source: 150e2eb92d86 -->
# Spacer

Prázdné místo: widget, který svou plochu vyplní pozadím a ničím jiným. V rozvržení zabere zbývající místo a odtlačí
sousedy od sebe. Zde drží *Help* vlevo v řadě tlačítek a *OK* a *Cancel* vpravo.

![Dialogové okno, jehož tlačítka stojí od sebe: Help vlevo, OK a Cancel vpravo](../../en/widgets/shots/spacer.svg)

## Ve značkování

Tlačítka žádají o svou šířku (`basis`) a o žádný podíl ze zbytku (`grow: 0`); spacer neříká nic, takže roste.

```nml
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText
from navml.widgets.layout.horizontal_layout import HorizontalLayout
from navml.widgets.spacer import Spacer

#: Buttons of its own, apart.
SaveDialog(Dialog):
    modal_width: 50
    modal_height: 8
    title: "Save"
    buttons: "none"

    StaticText:
        x: 2
        y: 2
        width: 46
        text: "Save the changes to readme.txt?"

    HorizontalLayout:
        x: 2
        y: 4
        width: 46
        height: 2
        spacing: 1

        Button:
            text: "~H~elp"
            style:
                basis: 10
                grow: 0
        Spacer:
        Button:
            text: "~O~K"
            default: True
            style:
                basis: 10
                grow: 0
        Button:
            text: "~C~ancel"
            style:
                basis: 10
                grow: 0
```

## V Pythonu

<!-- shot: 56x10 -->
```python
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText
from navml.widgets.layout.horizontal_layout import HorizontalLayout
from navml.widgets.spacer import Spacer


def example() -> Dialog:
    dialog = Dialog(title="Save", buttons="none", modal_width=50, modal_height=8)
    StaticText(parent=dialog, x=2, y=2, width=46, text="Save the changes to readme.txt?")
    row = HorizontalLayout(parent=dialog, x=2, y=4, width=46, height=2, spacing=1)
    for caption in ("~H~elp", None, "~O~K", "~C~ancel"):
        if caption is None:
            Spacer(parent=row)                       # grows: the room between
        else:
            button = Button(caption, parent=row, default=caption == "~O~K")
            button.merge_style({"basis": 10, "grow": 0})
    return dialog
```

## Vlastnosti

Žádné vlastní. Vykresluje se pozadím svého vyhodnoceného stylu, takže ho může obarvit pravidlo šablony stylů nebo
`inline_style`; v rozvržení přijímá pokyny `basis` a `grow` jako každý potomek (`grow` je 1, pokud neuvádí jinak).

`Spacer` je napsaný jen v Pythonu: obyčejná podtřída `Widget` s metodou `render`, bez poloviny ve značkování. Je to
nejmenší příklad komponenty, která je jen v Pythonu.

## Viz také

- [`Spacer` v referenční příručce knihovny](../../../reference/navml/widgets/spacer/spacer.md#spacer)
- [HorizontalLayout](horizontal-layout.md), [VerticalLayout](vertical-layout.md), [ButtonRow](button-row.md)
- [Komponenty](../08-components.md)
