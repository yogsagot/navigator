<!-- source: ff1567019586 -->
# ChoiceLine

Ішіне теріп жазылмайтын, тек таңдалатын жол: оның мәтіні тек тұрақты тізімнен келеді, ал ол тізімді жанындағы `▐↓▌` батырмасы ашады. Ол [InputLine](input-line.md) сияқты көрінеді және фокусты солай алады, сондықтан қате теру мүмкін емес. Диалог терезелерінің көбі оны жазу мен батырманы қосатын [ChoiceField](choice-field.md) арқылы пайдаланады.

![«root» мәні бар таңдау жолы және оның тізімді ашатын батырмасы](../../en/widgets/shots/choice-line.svg)

## Белгілеуде

Тізім батырмаға тиесілі: ол -- `choices` берілген және жолға байланыстырылған `History`:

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

## Python-да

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

`owner.drop()` тізімді кодтан ашады; `owner.value` -- таңдалған мән.

## Қасиеттер

`ChoiceLine` [InputLine](input-line.md) қасиеттеріне ешбір қасиет қоспайды: `value` -- мәтін, батырманың `choices` тізімінің бірі немесе бастапқыда берілген мән. Тізім -- байланыстырылған `History`-дің `choices`-і.

## Пернелер

| Перне | Не істейді |
|---|---|
| Төмендегілерден басқа кез келген перне, Enter де | Тізімді ашады; басылатын таңба пернесі тізімдегі іздеуді де бастайды, сондықтан `ro` теру `root`-қа апарады |
| Tab, Shift+Tab, Esc, Alt+әріп | Диалог терезесіне қалдырылады |
| Up, Down | Диалог терезесіне қалдырылады |

Шерту де тізімді ашады; қою (paste) қабылданбайды. Ашылған тізімде Enter немесе қос шерту жазбаны алады, ал Esc жолды бұрынғы күйінде қалдырады.

## Сондай-ақ қараңыз

- [`ChoiceLine` кітапхана анықтамалығында](../../../reference/navml/widgets/dialog/choice_line/choice_line.md#choiceline)
- [ChoiceField](choice-field.md), [HistoryList](history-list.md), [DropDown](drop-down.md)
- [Диалог терезелері және басқару элементтері](../09-dialogs-and-controls.md)
