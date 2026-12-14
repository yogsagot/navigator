<!-- source: c05477d6bb32 -->
# Button

Нажимаемый прямоугольник с подписью по центру и тенью из полублоков: `TButton` из Turbo Vision в том виде, в каком его
рисует DOS Navigator. `►` и `◄` отмечают кнопку, которую нажала бы Enter. Нажатая кнопка запрашивает свою команду
`command` или выпускает щелчок.

![Диалог с кнопкой «Обзор» рядом с полем, над кнопками OK и Отмена](../../en/widgets/shots/button.svg)

## В разметке

```nml
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.field import Field

#: Pick a directory to copy into.
TargetDialog(Dialog):
    modal_width: 50
    modal_height: 10
    title: "Copy"

    Field:
        id: target
        y: 2
        anchors:
            left: 2
            right: 2
        label_text: "~T~o"
        label_width: 4

    Button:
        id: browse
        x: 2
        y: 4
        width: 14
        height: 2
        text: "~B~rowse..."
        on_click: root.close("browse")
```

Кнопка занимает две строки (лицевую сторону и тень) и на один столбец шире своей лицевой стороны. `on_click:` — это
однострочный обработчик; если строки нет, щелчок по дочернему элементу с `id` доходит до части на Python как
`on_<id>_click`:

```python
from navkit.events import Event
from navml.widgets.dialog.dialog import Dialog


class TargetDialog(Dialog):
    async def on_browse_click(self, event: Event) -> bool:
        self.target.value = "/srv/backup/"
        return True
```

## На Python

<!-- shot: 56x12 -->
```python
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.field import Field


def example() -> Dialog:
    dialog = Dialog(title="Copy", modal_width=50, modal_height=10)
    target = Field(parent=dialog, x=2, y=2, width=46, label_text="~T~o", label_width=4)
    target.value = "/srv/backup/"
    Button("~B~rowse...", parent=dialog, x=2, y=4, width=14, height=2)
    return dialog
```

Кнопка, которая не выпускает щелчок, а выполняет команду, получает её через `command=`: класс или экземпляр команды,
запрашиваемый так же, как его запросила бы клавиша или пункт меню.

## Свойства

| Свойство | По умолчанию | Что это |
|---|---|---|
| `text` | `""` | Подпись, в которой один отрезок `~A~` отмечает букву, нажимающую кнопку. |
| `default` | `False` | Нажимает ли Enter эту кнопку из любого места диалога. Одна на диалог. |
| `command` | `None` | Класс или экземпляр команды, запрашиваемый при нажатии; `None` вместо этого выпускает щелчок. |
| `flat` | `False` | Рисуется без тени, лицевая сторона заполняет прямоугольник: маленькая кнопка в одну строку рядом со строкой ввода. |
| `down` | `False` | Рисуется ли она нажатой: удерживаемой под мышью или клавишей Space. |

## События и клавиши

| Событие | Когда |
|---|---|
| `ClickEvent` (`on_click`) | Нажата клавишей Enter, Space, своей Alt+буква или щелчком, и у неё нет `command` |

| Клавиша | Что делает |
|---|---|
| Enter, Space | Нажать её; Space щёлкает, когда её отпускают |
| Alt+буква | Перевести на неё клавиатуру и нажать, из любого места диалога |
| Left, Up, Right, Down | Клавиатура переходит к соседней кнопке ряда |

Щелчок происходит, когда кнопку мыши отпускают над ней. Её всплывающая подсказка называет клавиши, которые её нажимают.

## См. также

- [`Button` в справочнике по библиотеке](../../../reference/navml/widgets/dialog/button/button.md#button)
- [ButtonRow](button-row.md), [Dialog](dialog.md)
- [Диалоги и элементы управления](../09-dialogs-and-controls.md), [События, команды и клавиши](../05-events-commands-keys.md)
