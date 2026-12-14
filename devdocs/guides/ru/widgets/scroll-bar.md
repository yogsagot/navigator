<!-- source: ced21dbcbf18 -->
# ScrollBar

Полоса со стрелкой на каждом конце и бегунком, который показывает, где стоит представление внутри чего-то длиннее
его самого: `TScrollBar` из Turbo Vision. Это элемент для мыши, клавиатуру он никогда не получает; клавиши у
представления рядом с ним. У [ListViewer](list-viewer.md) она уже есть; эта страница -- для вашего собственного
представления.

![Вертикальная и горизонтальная полосы прокрутки в диалоге](../../en/widgets/shots/scroll-bar.svg)

## В разметке

**Полоса прокрутки отправляет событие, а не перемещается сама.** Щелчок, перетаскивание или колесо порождают
`ScrollEvent` с запрошенным значением; решает владелец, и он перемещает полосу (и своё представление), присваивая
`value`:

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.scroll_bar import ScrollBar

#: A page of a long text, and the bar beside it.
PageDialog(Dialog):
    modal_width: 40
    modal_height: 12
    title: "Page"

    ScrollBar:
        id: bar
        y: 1
        width: 1
        height: 7
        anchors:
            right: 1
        maximum: 100
        page: 10
        on_scroll: bar.value = event.value
```

Привязанное `value` (`value: parent.top`) -- обычный вариант: тогда обработчик перемещает то, к чему оно привязано.

## На Python

<!-- shot: 44x14 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.scroll_bar import ScrollBar, ScrollEvent


def example() -> Dialog:
    dialog = Dialog(title="Page", modal_width=40, modal_height=12)
    down = ScrollBar(parent=dialog, x=37, y=1, width=1, height=7, maximum=100, value=40, page=10)
    ScrollBar(parent=dialog, x=2, y=5, width=30, height=1, orientation="horizontal", maximum=100, value=75, page=10)

    async def scrolled(event: ScrollEvent) -> bool:
        down.value = event.value      # the owner decides; the bar does not move itself
        return True

    down.on_scroll = scrolled
    return dialog
```

`await bar.scroll_to(value)` запрашивает то же из кода: отправляет событие и ничего не перемещает.

## Свойства

| Свойство | По умолчанию | Что это |
|---|---|---|
| `orientation` | `"vertical"` | `vertical` или `horizontal`. |
| `value` | `0` | Где начинается представление, от 0 до `maximum`. |
| `maximum` | `0` | Наибольшее `value`. Ноль: прокручивать нечего, дорожка во всю длину и без бегунка. |
| `page` | `1` | На сколько перемещает щелчок по дорожке и какой длины рисуется бегунок. |
| `step` | `1` | На сколько перемещает щелчок по стрелке. |

| Свойство стиля | По умолчанию | Что это |
|---|---|---|
| `chars` | терминала | Из каких символов рисуются стрелки, дорожка и бегунок. |

Её части -- `arrow` и `thumb`, чтобы таблица стилей могла раскрасить их отдельно от дорожки.

## События и мышь

| Событие | Несёт | Когда |
|---|---|---|
| `ScrollEvent` (`on_scroll`) | `value`: куда пользователь попросил перейти | Щелчок, перетаскивание бегунка, колесо |

- Нажатие на стрелку сдвигает на `step`, на дорожку -- на `page`, и оба повторяются, пока кнопка удерживается над
  нажатой частью.
- Нажатие на бегунок перетаскивает его: полоса захватывает мышь до отпускания.
- Колесо сдвигает на три шага за щелчок.

## См. также

- [`ScrollBar` в справочнике по библиотеке](../../../reference/navml/widgets/dialog/scroll_bar/scroll_bar.md#scrollbar)
- [ListViewer](list-viewer.md), [TreeView](tree-view.md)
- [События, команды и клавиши](../05-events-commands-keys.md)
