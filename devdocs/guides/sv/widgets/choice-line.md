<!-- source: ff1567019586 -->
# ChoiceLine

En rad som man väljer till, aldrig skriver i: dess text kan bara komma från en fast lista, som knappen `▐↓▌` bredvid
den fäller ut. Den ser ut och tar fokus som en [InputLine](input-line.md), så ett stavfel kan inte hända. De flesta
dialogrutor använder den genom [ChoiceField](choice-field.md), som lägger till rubriken och knappen.

![En valrad med ”root”, med sin knapp för att fälla ut listan](../../en/widgets/shots/choice-line.svg)

## I märkspråket

Listan hör till knappen, en `History` som får `choices` och är länkad till raden:

```nml
from navml.widgets.dialog.choice_line import ChoiceLine
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.history import History
from navml.widgets.dialog.label import Label

#: Give a file to another user.
OwnerDialog(Dialog):
    modal_width: 40
    modal_height: 8
    title: "Owner"

    Label:
        x: 2
        y: 2
        width: 8
        text: "~O~wner"
        link: owner

    ChoiceLine:
        id: owner
        x: 11
        y: 2
        width: 24

    History:
        x: 35
        y: 2
        width: 3
        height: 1
        link: owner
        choices: ["root", "daemon", "www-data", "nobody"]
```

## I Python

<!-- shot: 46x10 -->
```python
from navml.widgets.dialog.choice_line import ChoiceLine
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.history import History
from navml.widgets.dialog.label import Label


def example() -> Dialog:
    dialog = Dialog(title="Owner", modal_width=40, modal_height=8)
    owner = ChoiceLine(parent=dialog, x=11, y=2, width=24, value="root")
    History(parent=dialog, x=35, y=2, width=3, height=1, link=owner,
            choices=["root", "daemon", "www-data", "nobody"])
    Label(parent=dialog, x=2, y=2, width=8, text="~O~wner", link=owner)
    return dialog
```

`owner.drop()` fäller ut listan från kod; `owner.value` är valet.

## Egenskaper

`ChoiceLine` lägger inte till någon egenskap till [InputLine](input-line.md):s: `value` är texten, ett av knappens
`choices` eller det den fick som startvärde. Listan är den länkade `History`:s `choices`.

## Tangenter

| Tangent | Vad den gör |
|---|---|
| Alla tangenter utom de nedan, Enter inräknad | Fäller ut listan; en skrivbar tangent startar också dess sökning, så `ro` hamnar på `root` |
| Tab, Shift+Tab, Esc, Alt+bokstav | Lämnas åt dialogrutan |
| Up, Down | Lämnas åt dialogrutan |

Ett klick fäller också ut listan; en inklistring avvisas. I den utfällda listan tar Enter eller ett dubbelklick
posten, och Esc lämnar raden som den var.

## Se även

- [`ChoiceLine` i biblioteksreferensen](../../../reference/navml/widgets/dialog/choice_line/choice_line.md#choiceline)
- [ChoiceField](choice-field.md), [HistoryList](history-list.md), [DropDown](drop-down.md)
- [Dialogrutor och kontroller](../09-dialogs-and-controls.md)
