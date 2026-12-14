<!-- source: ff1567019586 -->
# ChoiceLine

En linje man velger inn i, aldri skriver i: teksten kan bare komme fra en fast liste, som `▐↓▌`-knappen ved siden av
folder ut. Den ser ut og tar fokus som en [InputLine](input-line.md), så en skrivefeil kan ikke oppstå. De fleste
dialogbokser bruker den gjennom [ChoiceField](choice-field.md), som legger til teksten og knappen.

![En valglinje som inneholder "root", med utfoldingsknappen sin](../../en/widgets/shots/choice-line.svg)

## I markering

Listen hører til knappen, en `History` som får `choices` og er koblet til linjen:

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

`owner.drop()` folder ut listen fra kode; `owner.value` er valget.

## Egenskaper

`ChoiceLine` legger ingen egenskap til [InputLine](input-line.md) sine: `value` er teksten, en av knappens `choices`
eller det den ble satt til fra starten. Listen er den koblede `History` sine `choices`.

## Taster

| Tast | Hva den gjør |
|---|---|
| Enhver tast unntatt de nedenfor, Enter medregnet | Folder ut listen; en skrivbar tast starter også søket i den, så `ro` havner på `root` |
| Tab, Shift+Tab, Esc, Alt+bokstav | Overlates til dialogboksen |
| Up, Down | Overlates til dialogboksen |

Et klikk folder også ut listen; innliming avvises. I den utfoldede listen tar Enter eller et dobbeltklikk oppføringen,
og Esc lar linjen være som den var.

## Se også

- [`ChoiceLine` i bibliotekreferansen](../../../reference/navml/widgets/dialog/choice_line/choice_line.md#choiceline)
- [ChoiceField](choice-field.md), [HistoryList](history-list.md), [DropDown](drop-down.md)
- [Dialogbokser og kontroller](../09-dialogs-and-controls.md)
