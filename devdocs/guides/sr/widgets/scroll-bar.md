<!-- source: ced21dbcbf18 -->
# ScrollBar

Трака са стрелицом на сваком крају и ручицом клизача која показује где се приказ налази у нечему што је дуже од
њега самог: `TScrollBar` из Turbo Vision-а. То је помагало за миш и никада не узима тастатуру; тастере има приказ
поред њега. [ListViewer](list-viewer.md) већ има један; ова страница је за сопствени приказ.

![Усправни и водоравни клизач у дијалогу](../../en/widgets/shots/scroll-bar.svg)

## У означавању

**Клизач емитује догађај уместо да се сам помера.** Клик, превлачење или точкић миша подижу `ScrollEvent` који носи
тражену вредност; власник одлучује и помера клизач (и свој приказ) постављањем `value`:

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

Везани `value` (`value: parent.top`) је уобичајени облик: руковалац уместо тога помера оно за шта је везан.

## У Python-у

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

`await bar.scroll_to(value)` тражи исто из кода: емитује догађај и ништа не помера.

## Својства

| Својство | Подразумевано | Шта је |
|---|---|---|
| `orientation` | `"vertical"` | `vertical` или `horizontal`. |
| `value` | `0` | Где приказ почиње, од 0 до `maximum`. |
| `maximum` | `0` | Највећи `value`. Нула: нема шта да се помера, пуна стаза клизача и без ручице. |
| `page` | `1` | Колико помера клик на стазу клизача и колико је дугачка нацртана ручица. |
| `step` | `1` | Колико помера клик на стрелицу. |

| Својство стила | Подразумевано | Шта је |
|---|---|---|
| `chars` | терминалово | Од којих знакова се цртају стрелице, стаза и ручица. |

Његови делови су `arrow` и `thumb`, да би их табела стилова обојила другачије од стазе.

## Догађаји и миш

| Догађај | Шта носи | Када |
|---|---|---|
| `ScrollEvent` (`on_scroll`) | `value`: куда је корисник тражио да се иде | Клик, превлачење ручице, точкић миша |

- Притисак на стрелицу помера за `step`, на стазу за `page`, и оба се понављају док се држе изнад притиснутог дела.
- Притисак на ручицу је превлачи: клизач преузима миш док се дугме не отпусти.
- Точкић миша помера за три корака по зарезу.

## Видети такође

- [`ScrollBar` у референтном приручнику библиотеке](../../../reference/navml/widgets/dialog/scroll_bar/scroll_bar.md#scrollbar)
- [ListViewer](list-viewer.md), [TreeView](tree-view.md)
- [Догађаји, наредбе и тастери](../05-events-commands-keys.md)
