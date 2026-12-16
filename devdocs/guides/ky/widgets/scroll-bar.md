<!-- source: ced21dbcbf18 -->
# ScrollBar

Эки учунда жебеси жана өзүнөн узунураак нерседе көрүнүш кайда турганын көрсөткөн сыдырмасы бар тилке: Turbo Vision'дун `TScrollBar` классы. Бул чычкан үчүн каражат, ал эч качан клавиатураны албайт; баскычтар анын жанындагы көрүнүштө. [ListViewer](list-viewer.md) виджетинде ал буга чейин эле бар; бул барак өзүңүздүн көрүнүшүңүз үчүн.

![Диалогдогу тик жана туурасынан кеткен жылдыруу тилкелери](../../en/widgets/shots/scroll-bar.svg)

## Белгилөөдө

**Жылдыруу тилкеси өзү жылбайт, окуя жөнөтөт.** Чыкылдатуу, сүйрөө же дөңгөлөк суралган маанини алып жүргөн `ScrollEvent` окуясын чыгарат; ээси чечет жана тилкени (жана анын көрүнүшүн) `value` маанисин коюу менен жылдырат:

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

Байланыштырылган `value` (`value: parent.top`) -- кадимки түрү: анда иштеткич анын ордуна ал байланышкан нерсени жылдырат.

## Python'до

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

`await bar.scroll_to(value)` коддон ошол эле нерсени сурайт: окуя жөнөтөт жана эч нерсени жылдырбайт.

## Касиеттер

| Касиет | Демейки | Эмне |
|---|---|---|
| `orientation` | `"vertical"` | `vertical` же `horizontal`. |
| `value` | `0` | Көрүнүш кайдан башталат, 0дөн `maximum` чейин. |
| `maximum` | `0` | Эң чоң `value`. Нөл: жылдыра турган эч нерсе жок, толук жол жана сыдырма жок. |
| `page` | `1` | Жолдогу чыкылдатуу канчага жылдырат жана сыдырма канча узундукта тартылат. |
| `step` | `1` | Жебедеги чыкылдатуу канчага жылдырат. |

| Стиль касиети | Демейки | Эмне |
|---|---|---|
| `chars` | терминалдыкы | Жебелер, жол жана сыдырма кайсы белгилерден тартылат. |

Анын бөлүктөрү -- `arrow` жана `thumb`, стилдер таблицасы аларды жолдон башка түскө боёшу үчүн.

## Окуялар жана чычкан

| Окуя | Эмнени алып жүрөт | Качан |
|---|---|---|
| `ScrollEvent` (`on_scroll`) | `value`: колдонуучу кайда барууну сураганы | Чыкылдатуу, сыдырманы сүйрөө, дөңгөлөк |

- Жебени басуу `step` кадамына, жолду басуу `page` кадамына жылдырат, экөө тең басылган бөлүктүн үстүндө кармап турганда кайталанат.
- Сыдырманы басуу аны сүйрөйт: тилке коё бергенге чейин чычканды ээлейт.
- Дөңгөлөк бир чыкылдаганда үч кадамга жылдырат.

## Ошондой эле караңыз

- [`ScrollBar` китепкананын маалымдамасында](../../../reference/navml/widgets/dialog/scroll_bar/scroll_bar.md#scrollbar)
- [ListViewer](list-viewer.md), [TreeView](tree-view.md)
- [Окуялар, буйруктар жана баскычтар](../05-events-commands-keys.md)
