<!-- source: ff1567019586 -->
# ChoiceLine

Ичине терилбей, тандалып алынуучу сап: анын тексти белгилүү бир тизмеден гана келет, ал тизмени жанындагы `▐↓▌`
баскычы ачат. Ал [InputLine](input-line.md) сыяктуу көрүнөт жана фокусту ошондой алат, ошондуктан ката терүү мүмкүн
эмес. Көпчүлүк диалогдор аны аталышты жана баскычты кошкон [ChoiceField](choice-field.md) аркылуу колдонушат.

![Ичинде «root» бар тандоо сабы жана анын тизмени ачуучу баскычы](../../en/widgets/shots/choice-line.svg)

## Белгилөөдө

Тизме баскычка таандык: `choices` берилген жана сапка байланышкан `History`:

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

## Python'до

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

`owner.drop()` тизмени коддон ачат; `owner.value` — тандоо.

## Касиеттер

`ChoiceLine` [InputLine](input-line.md)'дын касиеттерине эч бир касиет кошпойт: `value` — текст, баскычтын `choices`'
тизмесиндеги бири же ага алгач берилген маани. Тизме — байланышкан `History`'нин `choices`'у.

## Баскычтар

| Баскыч | Эмне кылат |
|---|---|
| Төмөнкүлөрдөн башка каалаган баскыч, Enter да | Тизмени ачат; басылып чыгуучу баскыч анын издөөсүн да баштайт, ошондуктан `ro` `root`'ко түшөт |
| Tab, Shift+Tab, Esc, Alt+тамга | Диалогго калтырылат |
| Up, Down | Диалогго калтырылат |

Чыкылдатуу да тизмени ачат; чаптоо четке кагылат. Ачылган тизмеде Enter же кош чыкылдатуу жазууну алат, ал эми Esc
сапты мурункудай калтырат.

## Ошондой эле караңыз

- [`ChoiceLine` китепкананын маалымдамасында](../../../reference/navml/widgets/dialog/choice_line/choice_line.md#choiceline)
- [ChoiceField](choice-field.md), [HistoryList](history-list.md), [DropDown](drop-down.md)
- [Диалогдор жана башкаруу элементтери](../09-dialogs-and-controls.md)
