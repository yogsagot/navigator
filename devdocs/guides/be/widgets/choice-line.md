<!-- source: ff1567019586 -->
# ChoiceLine

Радок, у які выбіраюць, а не пішуць: яго тэкст можа прыйсці толькі з фіксаванага спіса, які разгортвае кнопка `▐↓▌` побач з ім. Ён выглядае і бярэ фокус як [InputLine](input-line.md), таму памылка друку немагчымая. Большасць дыялогаў карыстаецца ім праз [ChoiceField](choice-field.md), які дадае подпіс і кнопку.

![Радок выбару са значэннем «root» і яго кнопкай разгортвання](../../en/widgets/shots/choice-line.svg)

## У разметцы

Спіс належыць кнопцы — `History` з зададзенымі `choices`, звязанаму з радком:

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

## У Python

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

`owner.drop()` разгортвае спіс з кода; `owner.value` — зроблены выбар.

## Уласцівасці

`ChoiceLine` не дадае ніводнай уласцівасці да ўласцівасцей [InputLine](input-line.md): `value` — гэта тэкст, адзін з `choices` кнопкі або тое, чым яго запоўнілі напачатку. Спіс — гэта `choices` звязанага `History`.

## Клавішы

| Клавіша | Што яна робіць |
|---|---|
| Любая клавіша, акрамя пералічаных ніжэй, у тым ліку Enter | Разгортвае спіс; друкавальная клавіша да таго ж пачынае ў ім пошук, так што `ro` трапляе на `root` |
| Tab, Shift+Tab, Esc, Alt+літара | Застаюцца дыялогу |
| Up, Down | Застаюцца дыялогу |

Пстрычка таксама разгортвае спіс; устаўка адхіляецца. У разгорнутым спісе Enter або падвойная пстрычка бярэ пункт, а Esc пакідае радок такім, якім ён быў.

## Глядзіце таксама

- [`ChoiceLine` у даведніку па бібліятэцы](../../../reference/navml/widgets/dialog/choice_line/choice_line.md#choiceline)
- [ChoiceField](choice-field.md), [HistoryList](history-list.md), [DropDown](drop-down.md)
- [Дыялогі і элементы кіравання](../09-dialogs-and-controls.md)
