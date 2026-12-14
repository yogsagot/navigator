<!-- source: ff1567019586 -->
# ChoiceLine

Ред у који се бира, никада не куца: његов текст може да дође само са сталног списка, који отвара дугме `▐↓▌` поред
њега. Изгледа и прима фокус као [InputLine](input-line.md), па грешка у куцању не може да се догоди. Већина дијалога
га користи кроз [ChoiceField](choice-field.md), који додаје натпис и дугме.

![Ред за избор који садржи „root“, са својим дугметом за отварање списка](../../en/widgets/shots/choice-line.svg)

## У означавању

Списак припада дугмету, `History` коме је дат `choices` и који је повезан са редом:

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

## У Python-у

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

`owner.drop()` отвара списак из кода; `owner.value` је избор.

## Својства

`ChoiceLine` не додаје ниједно својство својствима класе [InputLine](input-line.md): `value` је текст, један од
`choices` дугмета или оно чиме је постављен. Списак је `choices` повезаног `History`.

## Тастери

| Тастер | Шта ради |
|---|---|
| Сваки тастер осим доле наведених, укључујући Enter | Отвара списак; тастер који се исписује уједно почиње претрагу у њему, па `ro` долази до `root` |
| Tab, Shift+Tab, Esc, Alt+слово | Препуштени дијалогу |
| Up, Down | Препуштени дијалогу |

И клик отвара списак; лепљење се одбија. У отвореном списку Enter или двоклик узима ставку, а Esc оставља ред какав
је био.

## Видети такође

- [`ChoiceLine` у референтном приручнику библиотеке](../../../reference/navml/widgets/dialog/choice_line/choice_line.md#choiceline)
- [ChoiceField](choice-field.md), [HistoryList](history-list.md), [DropDown](drop-down.md)
- [Дијалози и контроле](../09-dialogs-and-controls.md)
