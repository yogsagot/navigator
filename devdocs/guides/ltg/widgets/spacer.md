<!-- source: 150e2eb92d86 -->
# Spacer

Tukša vīta: lūgreiks, kas sovu laukumu aizpylda ar sovu fonu i nikuo cyta. Izkuortuojumā jis aizjam vītu, kas
palykuse, i atstum kaimiņus vīnu nu ūtra. Ite jis tur *Help* pogu rindys kreisajā pusē i *OK* i *Cancel* lobajā.

![Dialogs, kura pogys stuov atstatu: Help kreisajā pusē, OK i Cancel lobajā](../../en/widgets/shots/spacer.svg)

## Īzeimēšonā

Pogys prosa sovu plotumu (`basis`) i nikaidu daļu nu puorejuo (`grow: 0`); aizpyldeituojs nikuo nasoka, tuopēc jis aug.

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

## Python kodā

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

## Eipašeibys

Sovu nav. Jis teik zeimāts sova aprēķinuotuo stila fonā, tuopēc jū var nūkruosuot stilu lopys nūteikums voi
`inline_style`; izkuortuojumā jis pījam tūs pošus mājīņus `basis` i `grow`, kai kurs kotrs bārns (`grow` ir 1, ja
jis nasoka cytaiž).

`Spacer` ir raksteits tikai Python: parosta `Widget` apakšklase ar `render`, bez īzeimēšonys pusis. Tys ir vysmozuokais
pīvadums komponentam, kas ir tikai Python.

## Verīs ari

- [`Spacer` bibliotekys rūkysgruomotā](../../../reference/navml/widgets/spacer/spacer.md#spacer)
- [HorizontalLayout](horizontal-layout.md), [VerticalLayout](vertical-layout.md), [ButtonRow](button-row.md)
- [Komponenti](../08-components.md)
