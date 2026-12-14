<!-- source: ff1567019586 -->
# ChoiceLine

Rinda, kurā izvēlas, nevis raksta: tās teksts var nākt tikai no fiksēta saraksta, ko nolaiž blakus esošā poga `▐↓▌`. Tā izskatās un saņem fokusu kā [InputLine](input-line.md), tāpēc drukas kļūda nav iespējama. Lielākā daļa dialogu to izmanto caur [ChoiceField](choice-field.md), kas pievieno parakstu un pogu.

![Izvēles rinda ar vērtību "root" un tās nolaišanas pogu](../../en/widgets/shots/choice-line.svg)

## Iezīmēšanā

Saraksts pieder pogai: tas ir `History`, kam doti `choices` un kas piesaistīts rindai:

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

`owner.drop()` nolaiž sarakstu no koda; `owner.value` ir izvēlētā vērtība.

## Īpašības

`ChoiceLine` [InputLine](input-line.md) īpašībām nepievieno nevienu: `value` ir teksts, viena no pogas `choices` vai tas, ar ko rinda tika aizpildīta sākumā. Saraksts ir piesaistītā `History` `choices`.

## Taustiņi

| Taustiņš | Ko tas dara |
|---|---|
| Jebkurš taustiņš, izņemot zemāk minētos, ieskaitot Enter | Nolaiž sarakstu; drukājams taustiņš arī sāk tajā meklēšanu, tāpēc `ro` nonāk pie `root` |
| Tab, Shift+Tab, Esc, Alt+burts | Atstāti dialogam |
| Up, Down | Atstāti dialogam |

Arī klikšķis nolaiž sarakstu; ielīmēšana tiek atteikta. Nolaistajā sarakstā Enter vai dubultklikšķis paņem ierakstu, bet Esc atstāj rindu, kāda tā bija.

## Skatīt arī

- [`ChoiceLine` bibliotēkas rokasgrāmatā](../../../reference/navml/widgets/dialog/choice_line/choice_line.md#choiceline)
- [ChoiceField](choice-field.md), [HistoryList](history-list.md), [DropDown](drop-down.md)
- [Dialogi un vadīklas](../09-dialogs-and-controls.md)
