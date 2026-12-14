<!-- source: ff1567019586 -->
# ChoiceLine

Строка, в которой выбирают, а не печатают: её текст может прийти только из фиксированного списка, который раскрывает
кнопка `▐↓▌` рядом с ней. Выглядит она и получает фокус как [InputLine](input-line.md), так что опечатка невозможна.
Большинство диалогов используют её через [ChoiceField](choice-field.md), который добавляет подпись и кнопку.

![Строка выбора со значением «root» и её кнопкой раскрытия](../../en/widgets/shots/choice-line.svg)

## В разметке

Список принадлежит кнопке — `History` с заданным `choices`, связанному со строкой:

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

## На Python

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

`owner.drop()` раскрывает список из кода; `owner.value` — сделанный выбор.

## Свойства

`ChoiceLine` не добавляет свойств к свойствам [InputLine](input-line.md): `value` — это текст, один из `choices`
кнопки или то, чем строка была заполнена вначале. Список — это `choices` связанного `History`.

## Клавиши

| Клавиша | Что делает |
|---|---|
| Любая клавиша, кроме перечисленных ниже, включая Enter | Раскрывает список; печатная клавиша к тому же начинает в нём поиск, так что `ro` приводит к `root` |
| Tab, Shift+Tab, Esc, Alt+буква | Оставлены диалогу |
| Up, Down | Оставлены диалогу |

Щелчок тоже раскрывает список; вставка отклоняется. В раскрытом списке Enter или двойной щелчок берёт пункт, а Esc
оставляет строку такой, какой она была.

## См. также

- [`ChoiceLine` в справочнике по библиотеке](../../../reference/navml/widgets/dialog/choice_line/choice_line.md#choiceline)
- [ChoiceField](choice-field.md), [HistoryList](history-list.md), [DropDown](drop-down.md)
- [Диалоги и элементы управления](../09-dialogs-and-controls.md)
