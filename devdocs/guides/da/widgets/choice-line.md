<!-- source: ff1567019586 -->
# ChoiceLine

En linje, man vælger i, aldrig skriver i: dens tekst kan kun komme fra en fast liste, som knappen `▐↓▌` ved siden af
folder ud. Den ser ud og tager fokus som en [InputLine](input-line.md), så en tastefejl kan ikke ske. De fleste
dialogbokse bruger den gennem [ChoiceField](choice-field.md), der tilføjer teksten og knappen.

![En valglinje med "root", med sin udfoldningsknap](../../en/widgets/shots/choice-line.svg)

## I markup

Listen hører til knappen, en `History`, der får `choices` og kædes sammen med linjen:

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

`owner.drop()` folder listen ud fra kode; `owner.value` er valget.

## Egenskaber

`ChoiceLine` føjer ingen egenskab til [InputLine](input-line.md)s: `value` er teksten, en af knappens `choices` eller
det, den blev sat til fra starten. Listen er den tilknyttede `History`s `choices`.

## Taster

| Tast | Hvad den gør |
|---|---|
| Enhver tast undtagen dem herunder, Enter medregnet | Fold listen ud; en tast, der kan skrives, starter også dens søgning, så `ro` lander på `root` |
| Tab, Shift+Tab, Esc, Alt+bogstav | Overladt til dialogboksen |
| Up, Down | Overladt til dialogboksen |

Et klik folder også listen ud; en indsættelse afvises. I den udfoldede liste tager Enter eller et dobbeltklik
elementet, og Esc efterlader linjen, som den var.

## Se også

- [`ChoiceLine` i biblioteksreferencen](../../../reference/navml/widgets/dialog/choice_line/choice_line.md#choiceline)
- [ChoiceField](choice-field.md), [HistoryList](history-list.md), [DropDown](drop-down.md)
- [Dialogbokse og kontrolelementer](../09-dialogs-and-controls.md)
