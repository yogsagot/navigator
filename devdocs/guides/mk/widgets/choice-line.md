<!-- source: ff1567019586 -->
# ChoiceLine

Линија во која се избира, а никогаш не се пишува: нејзиниот текст може да дојде само од фиксна листа, што ја спушта
копчето `▐↓▌` покрај неа. Изгледа и го прима фокусот како [InputLine](input-line.md), па грешка при пишување не може да
се случи. Повеќето дијалози ја користат преку [ChoiceField](choice-field.md), што ги додава натписот и копчето.

![Линија за избор што содржи „root“, со своето копче за спуштање](../../en/widgets/shots/choice-line.svg)

## Во јазикот за означување

Листата му припаѓа на копчето, `History` со зададени `choices` и поврзан со линијата:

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

## Во Python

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

`owner.drop()` ја спушта листата од кодот; `owner.value` е изборот.

## Својства

`ChoiceLine` не додава ниедно својство на оние на [InputLine](input-line.md): `value` е текстот, еден од `choices` на
копчето или она со што била иницијализирана. Листата е `choices` на поврзаниот `History`.

## Тастери

| Тастер | Што прави |
|---|---|
| Секој тастер освен долунаведените, вклучително Enter | Ја спушта листата; тастер што печати знак го започнува и нејзиното пребарување, па `ro` доаѓа на `root` |
| Tab, Shift+Tab, Esc, Alt+буква | Му се оставаат на дијалогот |
| Up, Down | Му се оставаат на дијалогот |

И клик ја спушта листата; вметнувањето се одбива. Во спуштената листа, Enter или двоен клик го зема записот, а Esc ја
остава линијата каква што беше.

## Видете исто така

- [`ChoiceLine` во референцата за библиотеката](../../../reference/navml/widgets/dialog/choice_line/choice_line.md#choiceline)
- [ChoiceField](choice-field.md), [HistoryList](history-list.md), [DropDown](drop-down.md)
- [Дијалози и контроли](../09-dialogs-and-controls.md)
