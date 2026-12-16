<!-- source: ced21dbcbf18 -->
# ScrollBar

Лента со стрелка на секој крај и лизгач што покажува каде стои приказот во нешто подолго од него самиот: `TScrollBar` од Turbo Vision. Таа е помагало за глушецот и никогаш не ја зема тастатурата; тастерите ги има приказот до неа. [ListViewer](list-viewer.md) веќе има една; оваа страница е за ваш сопствен приказ.

![Вертикална и хоризонтална лента за лизгање во дијалог](../../en/widgets/shots/scroll-bar.svg)

## Во јазикот за означување

**Лентата за лизгање емитува наместо самата да се поместува.** Клик, влечење или тркалцето на глушецот подигаат `ScrollEvent` што ја носи бараната вредност; сопственикот одлучува и ја поместува лентата (и нејзиниот приказ) со поставување на `value`:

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

Врзаното `value` (`value: parent.top`) е вообичаениот облик: ракувачот го поместува она за што е врзано наместо тоа.

## Во Python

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

`await bar.scroll_to(value)` го бара истото од код: емитува и не поместува ништо.

## Својства

| Својство | Основно | Што е |
|---|---|---|
| `orientation` | `"vertical"` | `vertical` или `horizontal`. |
| `value` | `0` | Каде почнува приказот, од 0 до `maximum`. |
| `maximum` | `0` | Најголемата `value`. Нула: нема што да се лизга, цела патека и нема лизгач. |
| `page` | `1` | Колку поместува клик на патеката, и колку долг се црта лизгачот. |
| `step` | `1` | Колку поместува клик на стрелка. |

| Својство на стилот | Основно | Што е |
|---|---|---|
| `chars` | на терминалот | Од кои знаци се цртаат стрелките, патеката и лизгачот. |

Нејзините делови се `arrow` и `thumb`, за листот со стилови да ги обои поинаку од патеката.

## Настани и глушецот

| Настан | Што носи | Кога |
|---|---|---|
| `ScrollEvent` (`on_scroll`) | `value`: каде побарал корисникот да оди | Клик, влечење на лизгачот, тркалцето |

- Притисок на стрелка поместува за `step`, на патеката за `page`, и двете се повторуваат додека се држи над притиснатиот дел.
- Притисок на лизгачот го влече: лентата го зема глушецот до отпуштањето.
- Тркалцето поместува три чекори по засек.

## Видете исто така

- [`ScrollBar` во референцата за библиотеката](../../../reference/navml/widgets/dialog/scroll_bar/scroll_bar.md#scrollbar)
- [ListViewer](list-viewer.md), [TreeView](tree-view.md)
- [Настани, команди и тастери](../05-events-commands-keys.md)
