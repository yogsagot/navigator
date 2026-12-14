<!-- source: ff1567019586 -->
# ChoiceLine

Riadok, do ktorého sa vyberá, nikdy nepíše: jeho text môže pochádzať len z pevného zoznamu, ktorý rozbalí tlačidlo
`▐↓▌` vedľa neho. Vyzerá a preberá fokus ako [InputLine](input-line.md), takže preklep nemôže nastať. Väčšina
dialógových okien ho používa cez [ChoiceField](choice-field.md), ktorý pridáva popis a tlačidlo.

![Riadok výberu s hodnotou „root“ a jeho tlačidlom na rozbalenie](../../en/widgets/shots/choice-line.svg)

## V značkovaní

Zoznam patrí tlačidlu, objektu `History` s `choices` prepojenému s riadkom:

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

## V Pythone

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

`owner.drop()` rozbalí zoznam z kódu; `owner.value` je výber.

## Vlastnosti

`ChoiceLine` nepridáva k vlastnostiam [InputLine](input-line.md) žiadnu: `value` je text, jedna z hodnôt `choices`
tlačidla alebo to, čím bol naplnený na začiatku. Zoznam tvoria `choices` prepojeného objektu `History`.

## Klávesy

| Kláves | Čo robí |
|---|---|
| Akýkoľvek kláves okrem nižšie uvedených, vrátane Enter | Rozbalí zoznam; tlačiteľný kláves v ňom zároveň spustí hľadanie, takže `ro` skončí na `root` |
| Tab, Shift+Tab, Esc, Alt+písmeno | Ponechané dialógovému oknu |
| Up, Down | Ponechané dialógovému oknu |

Kliknutie zoznam tiež rozbalí; vloženie je odmietnuté. V rozbalenom zozname Enter alebo dvojité kliknutie prevezme
položku a Esc nechá riadok tak, ako bol.

## Pozri tiež

- [`ChoiceLine` v referenčnej príručke knižnice](../../../reference/navml/widgets/dialog/choice_line/choice_line.md#choiceline)
- [ChoiceField](choice-field.md), [HistoryList](history-list.md), [DropDown](drop-down.md)
- [Dialógové okná a ovládacie prvky](../09-dialogs-and-controls.md)
