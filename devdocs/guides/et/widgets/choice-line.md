<!-- source: ff1567019586 -->
# ChoiceLine

Rida, millesse valitakse, mitte ei trükita: selle tekst saab tulla ainult fikseeritud loendist, mille avab kõrvalolev
nupp `▐↓▌`. See näeb välja ja võtab fookuse nagu [InputLine](input-line.md), nii et trükiviga ei saa tekkida. Enamik
dialoogiaknaid kasutab seda klassi [ChoiceField](choice-field.md) kaudu, mis lisab pealdise ja nupu.

![Valikurida väärtusega „root“ ja selle loendi avamise nupp](../../en/widgets/shots/choice-line.svg)

## Märgistuses

Loend kuulub nupule: see on `History`, millele on antud `choices` ja mis on rea külge seotud:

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

## Pythonis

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

`owner.drop()` avab loendi koodist; `owner.value` on valik.

## Omadused

`ChoiceLine` ei lisa klassi [InputLine](input-line.md) omadustele ühtki: `value` on tekst, üks nupu `choices`-ist
või see, millega see algväärtustati. Loend on seotud `History` `choices`.

## Klahvid

| Klahv | Mida see teeb |
|---|---|
| Iga klahv peale allpool toodute, ka Enter | Avab loendi; trükitav klahv alustab ka selles otsingut, nii et `ro` viib reale `root` |
| Tab, Shift+Tab, Esc, Alt+täht | Jäetakse dialoogiaknale |
| Up, Down | Jäetakse dialoogiaknale |

Ka klõps avab loendi; kleepimisest keeldutakse. Avatud loendis võtab Enter või topeltklõps kirje ja Esc jätab rea
selliseks, nagu see oli.

## Vaata ka

- [`ChoiceLine` teegi teatmikus](../../../reference/navml/widgets/dialog/choice_line/choice_line.md#choiceline)
- [ChoiceField](choice-field.md), [HistoryList](history-list.md), [DropDown](drop-down.md)
- [Dialoogiaknad ja juhtelemendid](../09-dialogs-and-controls.md)
