<!-- source: 9c2100ae9b4a -->
# Tooltip

Кутията, в която се показва `tooltip` на уиджет: navkit поставя такава до показалеца на мишката, когато мишката е
спряла върху уиджет, който има подсказка, и я маха при следващото въвеждане. Shift+F11 показва подсказката на мястото,
където е клавиатурата, за терминал, който не съобщава за спрял показалец, и за всеки, който не посяга към мишката. Вие
давате текста; приложението прави кутията.

![Диалогов прозорец с фокус върху второто квадратче за отметка и неговата подсказка, показана под него](../../en/widgets/shots/tooltip.svg)

## В маркирането

`tooltip` е свойство на всеки уиджет, така че е един ред, където и да е деклариран уиджетът:

```nml
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog

#: Copy's options, each explained by a tooltip.
CopyOptions(Dialog):
    modal_width: 40
    modal_height: 9
    title: "Copy"
    buttons: "ok"

    CheckBoxes:
        x: 3
        y: 2
        width: 34
        height: 2
        items: ["~K~eep dates", "Copy ~a~ccess rights"]
        tooltips: ["The copy gets the original's times", "Owner, group and mode as the original's"]
        tooltip: "How the copies are made"
```

Клъстерът приема по една подсказка за елемент (`tooltips`); елемент без подсказка показва собствения `tooltip` на
клъстера. Уиджет без подсказка показва това, което казва най-близкият предшественик, който има такава.

## В Python

<!-- shot: 60x11 -->
```python
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog


def example() -> Dialog:
    dialog = Dialog(title="Copy", buttons="ok", modal_width=40, modal_height=9)
    options = CheckBoxes(parent=dialog, x=3, y=2, width=34, height=2,
                         items=["~K~eep dates", "Copy ~a~ccess rights"])
    options.tooltips = ["The copy gets the original's times", "Owner, group and mode as the original's"]
    options.tooltip = "How the copies are made"
    return dialog
```

Изображението е Shift+F11, натиснат върху второто квадратче за отметка: `app.show_focus_tooltip()` прави същото от
кода. Уиджет, който рисува няколко неща, отговаря според мястото, като предефинира `tooltip_at(x, y)`, и казва къде
сред тях е клавиатурата с `tooltip_anchor()`:

```python
from navkit.widget import Widget


class Ruler(Widget):
    def tooltip_at(self, x: int, y: int) -> str:
        return f"Column {x + 1}"

    def tooltip_anchor(self) -> tuple[int, int]:
        return (0, 0)
```

## Клавиши в подсказка

Обикновен низ се показва такъв, какъвто е, с тилдите и всичко, така че пътят никога не се нуждае от екраниране. За да
отделите клавиш с цвета `key` на подсказката, изградете текста с `with_keys`, който го прави `Markup`:

```python
from navkit.tooltip import lines, plain, with_keys

text = with_keys("Close the window", "Ctrl-F4")
assert plain(text) == "Close the window (Ctrl-F4)"
both = lines(text, "Nothing to close")      # a line each
assert plain(both) == "Close the window (Ctrl-F4)\nNothing to close"
```

## Свойства

| Във всеки уиджет | Какво е |
|---|---|
| `tooltip` | Това, което показва мишката, спряла върху него; `""` за никаква подсказка. |
| `tooltip_passes` | Дали, без собствена подсказка, оставя предшествениците си да отговорят. `False` за лентата за превъртане на списък. |
| `tooltip_at(x, y)` | Подсказката в точка в собствените му координати: `tooltip`, освен ако не е предефиниран. |
| `tooltip_anchor()` | Къде в него е клавиатурата, за Shift+F11: текстовият курсор, иначе ъгълът. |

| В приложението | Какво е |
|---|---|
| `tooltip_delay` | Милисекунди, през които показалецът стои, преди кутията да се покаже. |
| `show_focus_tooltip()` | Показва подсказката на клавиатурата веднага; `False`, където няма такава. |

Самият уиджет `Tooltip` има `text` (по един ред на `\n`) и `anchor`, клетката на показалеца. Поставя се една клетка
под и вдясно от котвата или вляво от нея или над нея, където иначе би минал ръба, и пренася редове, по-широки от
екрана. Частта му `::key` оцветява клавишите, назовани в `Markup`.

## Вижте също

- [`Tooltip` в справочника на библиотеката](../../../reference/navkit/tooltip.md#tooltip)
- [Toast](toast.md), кутия, която си отива сама
- [Widget](widget.md), където е деклариран `tooltip`
