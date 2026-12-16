<!-- source: ced21dbcbf18 -->
# ScrollBar

Паласа са стрэлкай на кожным канцы і паўзунком, які паказвае, дзе знаходзіцца выгляд у чымсьці даўжэйшым за сябе:
`TScrollBar` з Turbo Vision. Гэта сродак для мышы, і ён ніколі не забірае клавіятуру; клавішы мае выгляд побач з ім.
У [ListViewer](list-viewer.md) паласа ўжо ёсць; гэтая старонка — для ўласнага выгляду.

![Вертыкальная і гарызантальная палосы пракруткі ў дыялогу](../../en/widgets/shots/scroll-bar.svg)

## У разметцы

**Паласа пракруткі адпраўляе падзею, а не рухаецца сама.** Пстрычка, перацягванне або кола мышы ўзнімаюць
`ScrollEvent` са значэннем, якое папрасілі; уладальнік вырашае і рухае паласу (і яе выгляд), задаючы `value`:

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

Прывязанае `value` (`value: parent.top`) — звычайная форма: тады апрацоўшчык рухае тое, да чаго яно прывязана.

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

`await bar.scroll_to(value)` просіць тое ж самае з кода: адпраўляе падзею і нічога не рухае.

## Уласцівасці

| Уласцівасць | Па змаўчанні | Што гэта |
|---|---|---|
| `orientation` | `"vertical"` | `vertical` або `horizontal`. |
| `value` | `0` | Дзе пачынаецца выгляд, ад 0 да `maximum`. |
| `maximum` | `0` | Найбольшае `value`. Нуль: пракручваць няма чаго, дарожка на ўсю даўжыню і без паўзунка. |
| `page` | `1` | Наколькі рухае пстрычка па дарожцы і якой даўжыні малюецца паўзунок. |
| `step` | `1` | Наколькі рухае пстрычка па стрэлцы. |

| Уласцівасць стылю | Па змаўчанні | Што гэта |
|---|---|---|
| `chars` | як у тэрмінала | З якіх сімвалаў малююцца стрэлкі, дарожка і паўзунок. |

Яго часткі — `arrow` і `thumb`, каб табліца стыляў магла афарбаваць іх інакш, чым дарожку.

## Падзеі і мыш

| Падзея | Што нясе | Калі |
|---|---|---|
| `ScrollEvent` (`on_scroll`) | `value`: куды карыстальнік папрасіў перайсці | Пстрычка, перацягванне паўзунка, кола мышы |

- Націсканне на стрэлку робіць крок на `step`, на дарожку — на `page`, і абодва паўтараюцца, пакуль кнопка
  ўтрымліваецца над націснутай часткай.
- Націсканне на паўзунок перацягвае яго: паласа забірае мыш да адпускання кнопкі.
- Кола мышы рухае на тры крокі за адну пазіцыю.

## Глядзіце таксама

- [`ScrollBar` у даведніку па бібліятэцы](../../../reference/navml/widgets/dialog/scroll_bar/scroll_bar.md#scrollbar)
- [ListViewer](list-viewer.md), [TreeView](tree-view.md)
- [Падзеі, каманды і клавішы](../05-events-commands-keys.md)
