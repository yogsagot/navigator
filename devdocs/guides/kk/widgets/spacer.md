<!-- source: 150e2eb92d86 -->
# Spacer

Бос орын: өз аумағын өз фонымен толтыратын және басқа ештеңе істемейтін виджет. Орналасуда ол қалған орынды алып,
көршілерін бір-бірінен алшақтатады. Мұнда ол батырмалар қатарында *Help* батырмасын сол жақта, ал *OK* және
*Cancel* батырмаларын оң жақта ұстайды.

![Батырмалары алшақ тұрған диалог терезесі: Help сол жақта, OK және Cancel оң жақта](../../en/widgets/shots/spacer.svg)

## Белгілеуде

Батырмалар өз енін (`basis`) сұрайды және қалған орыннан үлес сұрамайды (`grow: 0`); бос орын ештеңе айтпайды,
сондықтан ол созылады.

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

## Python-да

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

## Қасиеттер

Өз қасиеттері жоқ. Ол өзінің шешілген стилінің фонымен сызылады, сондықтан оны стильдер кестесінің ережесі немесе
`inline_style` бояй алады; орналасуда ол кез келген еншілес виджет қабылдайтын `basis` және `grow` нұсқауларын
қабылдайды (өзгеше айтылмаса, `grow` 1-ге тең).

`Spacer` тек Python-да жазылған: `render`-і бар кәдімгі `Widget` ішкі класы, белгілеу жартысы жоқ. Бұл тек
Python-нан тұратын компоненттің ең шағын мысалы.

## Сондай-ақ қараңыз

- [`Spacer` кітапхана анықтамалығында](../../../reference/navml/widgets/spacer/spacer.md#spacer)
- [HorizontalLayout](horizontal-layout.md), [VerticalLayout](vertical-layout.md), [ButtonRow](button-row.md)
- [Компоненттер](../08-components.md)
