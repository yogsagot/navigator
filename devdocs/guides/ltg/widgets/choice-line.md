<!-- source: ff1567019586 -->
# ChoiceLine

Rinda, kurā izvielej, a nikod narokstoj: juos teksts var nuokt viņ nu nūteikta saroksta, kū izmat `▐↓▌` poga blokus. Jei izaver i dabon fokusu kai [InputLine](input-line.md), tuo ka puorsarakstejums nav īspiejams. Vairums dialogu jū lītoj caur [ChoiceField](choice-field.md), kas pīlik parakstu i pogu.

![Izvieles rinda ar „root” i juos izmešonys pogu](../../en/widgets/shots/choice-line.svg)

## Īzeimēšonā

Saroksts pīdar pogai, `History`, kuram dūti `choices` i kurs pīsaisteits rindai:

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

## Python kodā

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

`owner.drop()` izmat sarokstu nu koda; `owner.value` ir izviele.

## Eipašeibys

`ChoiceLine` napīlik nivīnys eipašeibys [InputLine](input-line.md) eipašeibom: `value` ir teksts, vīns nu pogys `choices` voi tys, ar kū jei īstateita. Saroksts ir pīsaisteituo `History` `choices`.

## Tausteni

| Tausteņs | Kū dora |
|---|---|
| Kurs kotrs tausteņs, izjamūt zamuok nūsauktūs, ari Enter | Izmat sarokstu; drukuojams tausteņs ari suoc juo meklēšonu, tuo ka `ro` nūnuok iz `root` |
| Tab, Shift+Tab, Esc, Alt+burts | Atstuoti dialogam |
| Up, Down | Atstuoti dialogam |

Klikšķs ari izmat sarokstu; īlīmēšona teik atraideita. Izmastajā sarokstā Enter voi dubultklikšķs pajem īrokstu, a Esc atstuoj rindu taidu, kaida jei beja.

## Verīs ari

- [`ChoiceLine` bibliotekys rūkysgruomotā](../../../reference/navml/widgets/dialog/choice_line/choice_line.md#choiceline)
- [ChoiceField](choice-field.md), [HistoryList](history-list.md), [DropDown](drop-down.md)
- [Dialogi i vadeiklys](../09-dialogs-and-controls.md)
