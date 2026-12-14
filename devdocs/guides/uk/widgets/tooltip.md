<!-- source: 9c2100ae9b4a -->
# Tooltip

Вікно, у якому показується `tooltip` віджета: navkit виводить його біля вказівника миші, коли миша затрималася над віджетом, що має підказку, і прибирає за наступного введення. Shift+F11 показує підказку того місця, де стоїть клавіатура, — для термінала, який не повідомляє про нерухомий вказівник, і для тих, хто не тягнеться до миші. Ви даєте текст; вікно створює застосунок.

![Діалог, у якому фокус на другому прапорці, а під ним показано його підказку](../../en/widgets/shots/tooltip.svg)

## У розмітці

`tooltip` — властивість кожного віджета, тож це один рядок там, де оголошено віджет:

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

Кластер приймає по підказці на пункт (`tooltips`); пункт без неї показує власний `tooltip` кластера. Віджет без підказки показує те, що каже найближчий предок, який її має.

## У Python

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

На малюнку — Shift+F11, натиснута на другому прапорці: `app.show_focus_tooltip()` робить те саме з коду. Віджет, що малює кілька речей, відповідає залежно від місця, перевизначаючи `tooltip_at(x, y)`, і через `tooltip_anchor()` повідомляє, де серед них стоїть клавіатура:

```python
from navkit.widget import Widget


class Ruler(Widget):
    def tooltip_at(self, x: int, y: int) -> str:
        return f"Column {x + 1}"

    def tooltip_anchor(self) -> tuple[int, int]:
        return (0, 0)
```

## Клавіші в підказці

Звичайний рядок показується як є, разом із тильдами, тож шлях ніколи не потребує екранування. Щоб виділити клавішу кольором `key` підказки, складіть текст за допомогою `with_keys`, який робить його `Markup`:

```python
from navkit.tooltip import lines, plain, with_keys

text = with_keys("Close the window", "Ctrl-F4")
assert plain(text) == "Close the window (Ctrl-F4)"
both = lines(text, "Nothing to close")      # a line each
assert plain(both) == "Close the window (Ctrl-F4)\nNothing to close"
```

## Властивості

| У будь-якому віджеті | Що це |
|---|---|
| `tooltip` | Що показує миша, затримана над ним; `""` — нічого. |
| `tooltip_passes` | Чи дозволяє він, не маючи власної підказки, відповісти предкам. `False` у смузі прокручування списку. |
| `tooltip_at(x, y)` | Підказка в точці його власних координат: `tooltip`, якщо не перевизначено. |
| `tooltip_anchor()` | Де в ньому стоїть клавіатура, для Shift+F11: курсор введення, інакше кут. |

| У застосунку | Що це |
|---|---|
| `tooltip_delay` | Скільки мілісекунд вказівник має затриматися, перш ніж з'явиться вікно. |
| `show_focus_tooltip()` | Негайно показує підказку місця, де стоїть клавіатура; `False`, якщо її там немає. |

Сам віджет `Tooltip` має `text` (рядки через `\n`) і `anchor` — клітинку вказівника. Він розміщує себе на клітинку нижче й правіше від прив'язки, або лівіше чи вище від неї, якщо інакше вийшов би за край, і переносить рядки, ширші за екран. Його частина `::key` розфарбовує клавіші, названі в `Markup`.

## Див. також

- [`Tooltip` у довіднику бібліотеки](../../../reference/navkit/tooltip.md#tooltip)
- [Toast](toast.md) — вікно, яке зникає саме
- [Widget](widget.md), де оголошено `tooltip`
