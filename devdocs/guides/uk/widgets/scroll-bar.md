<!-- source: ced21dbcbf18 -->
# ScrollBar

Смуга зі стрілкою на кожному кінці й повзунком, що показує, де стоїть подання в чомусь довшому за нього самого:
`TScrollBar` із Turbo Vision. Це засіб для миші, і клавіатуру вона ніколи не забирає; клавіші має подання поруч.
[ListViewer](list-viewer.md) уже має таку смугу; ця сторінка -- для вашого власного подання.

![Вертикальна й горизонтальна смуги прокручування в діалозі](../../en/widgets/shots/scroll-bar.svg)

## У розмітці

**Смуга прокручування надсилає подію, а не рухається сама.** Клацання, перетягування чи коліщатко створює
`ScrollEvent` із запитаним значенням; рішення ухвалює власник і переміщує смугу (і своє подання), задаючи `value`:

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

Звичайна форма -- прив'язане `value` (`value: parent.top`): тоді обробник переміщує те, до чого воно прив'язане.

## У Python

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

`await bar.scroll_to(value)` запитує те саме з коду: надсилає подію й нічого не переміщує.

## Властивості

| Властивість | Типово | Що це |
|---|---|---|
| `orientation` | `"vertical"` | `vertical` або `horizontal`. |
| `value` | `0` | Звідки починається подання, від 0 до `maximum`. |
| `maximum` | `0` | Найбільше `value`. Нуль: прокручувати нічого, доріжка на всю довжину і без повзунка. |
| `page` | `1` | Наскільки переміщує клацання на доріжці і якої довжини малюється повзунок. |
| `step` | `1` | Наскільки переміщує клацання на стрілці. |

| Властивість стилю | Типово | Що це |
|---|---|---|
| `chars` | термінала | З яких символів малюються стрілки, доріжка й повзунок. |

Її частини -- `arrow` і `thumb`, щоб таблиця стилів могла розфарбувати їх окремо від доріжки.

## Події та миша

| Подія | Що несе | Коли |
|---|---|---|
| `ScrollEvent` (`on_scroll`) | `value`: куди користувач попросив перейти | Клацання, перетягування повзунка, коліщатко |

- Натискання на стрілці робить крок на `step`, на доріжці -- на `page`, і обидва повторюються, поки кнопку тримають
  над натиснутою частиною.
- Натискання на повзунку перетягує його: смуга забирає мишу до відпускання.
- Коліщатко переміщує на три кроки за поділку.

## Див. також

- [`ScrollBar` у довіднику бібліотеки](../../../reference/navml/widgets/dialog/scroll_bar/scroll_bar.md#scrollbar)
- [ListViewer](list-viewer.md), [TreeView](tree-view.md)
- [Події, команди та клавіші](../05-events-commands-keys.md)
