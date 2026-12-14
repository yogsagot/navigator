<!-- source: 5cc31465d886 -->
# ChoiceField

En rubrik, en [ChoiceLine](choice-line.md) och knappen `▐↓▌` som fäller ut dess val, på en rad: ett
[Field](field.md) vars värde bara kan vara ett ur en fast lista. Enbart märkspråk, en `HorizontalLayout` med tre barn.

![Två valfält i en dialogruta, ägaren ”root” och gruppen ”staff”](../../en/widgets/shots/choice-field.svg)

## I märkspråket

```nml
from navml.widgets.dialog.choice_field import ChoiceField
from navml.widgets.dialog.dialog import Dialog

#: Give a file to another user and group.
OwnerDialog(Dialog):
    modal_width: 44
    modal_height: 10
    title: "Owner"

    ChoiceField:
        id: owner
        y: 2
        anchors:
            left: 2
            right: 2
        label_text: "~O~wner"
        label_width: 8
        choices: ["root", "daemon", "www-data", "nobody"]

    ChoiceField:
        id: group
        y: 4
        anchors:
            left: 2
            right: 2
        label_text: "~G~roup"
        label_width: 8
        choices: ["root", "staff", "users"]
```

## I Python

<!-- shot: 50x12 -->
```python
from navml.widgets.dialog.choice_field import ChoiceField
from navml.widgets.dialog.dialog import Dialog


def example() -> Dialog:
    dialog = Dialog(title="Owner", modal_width=44, modal_height=10)
    owner = ChoiceField(parent=dialog, x=2, y=2, width=40, label_text="~O~wner", label_width=8)
    owner.choices = ["root", "daemon", "www-data", "nobody"]
    owner.value = "root"
    group = ChoiceField(parent=dialog, x=2, y=4, width=40, label_text="~G~roup", label_width=8)
    group.choices = ["root", "staff", "users"]
    group.value = "staff"
    return dialog
```

`value` och `choices` är alias för radens och knappens, så en anropare behöver aldrig gå in i fältet:
`dialog.owner.value`. Ett alias når sitt mål först när fältet har byggt sina barn, så sätt dem efter att du har skapat
det, inte som nyckelordsargument till konstruktorn.

## Egenskaper

| Egenskap | Standard | Vad det är |
|---|---|---|
| `label_text` | `""` | Rubriken, med en `~A~`-bokstav som ger raden fokus. |
| `label_width` | `12` | Kolumnerna rubriken tar före raden. |
| `value` | `""` | Texten på raden: ett av `choices`, eller det den fick som startvärde. |
| `choices` | `[]` | Det som knappen fäller ut. |
| `key` | `""` | Vad den redigerar, med namn, för en sida som ger sina fält startvärden och samlar in dem. |

Den är en rad hög; skriv inte `height: 1` under den. Barnen är `caption`, `entry` och `history`.

## Tangenter

Som hos [ChoiceLine](choice-line.md): varje tangent utom Tab, Shift+Tab, Esc, Up, Down och Alt+bokstav fäller ut
listan, och en skrivbar tangent söker i den. Alt och rubrikens bokstav sätter tangentbordet på raden.

## Se även

- [`ChoiceField` i biblioteksreferensen](../../../reference/navml/widgets/dialog/choice_field/choice_field.md#choicefield)
- [ChoiceLine](choice-line.md), [Field](field.md), [DropDown](drop-down.md)
- [Dialogrutor och kontroller](../09-dialogs-and-controls.md)
