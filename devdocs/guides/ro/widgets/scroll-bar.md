<!-- source: ced21dbcbf18 -->
# ScrollBar

O bară cu câte o săgeată la fiecare capăt și un cursor al barei (thumb) care arată unde se află o vedere într-un
conținut mai lung decât ea: `TScrollBar` din Turbo Vision. Este un instrument pentru mouse și nu preia niciodată
tastatura; vederea de lângă ea are tastele. Un [ListViewer](list-viewer.md) are deja una; această pagină este pentru
o vedere proprie.

![O bară de derulare verticală și una orizontală într-o casetă de dialog](../../en/widgets/shots/scroll-bar.svg)

## În marcaj

**O bară de derulare emite în loc să se miște singură.** Un clic, o tragere sau rotița ridică un `ScrollEvent` care
poartă valoarea cerută; proprietarul decide și mută bara (și vederea ei) setând `value`:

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

Un `value` legat (`value: parent.top`) este forma obișnuită: handlerul mută în schimb ceea ce este legat de el.

## În Python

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

`await bar.scroll_to(value)` cere același lucru din cod: emite și nu mută nimic.

## Proprietăți

| Proprietate | Implicit | Ce este |
|---|---|---|
| `orientation` | `"vertical"` | `vertical` sau `horizontal`. |
| `value` | `0` | Unde începe vederea, de la 0 la `maximum`. |
| `maximum` | `0` | Cea mai mare valoare `value`. Zero: nimic de derulat, o pistă plină și niciun cursor al barei. |
| `page` | `1` | Cât mută un clic pe pistă și cât de lung este desenat cursorul barei. |
| `step` | `1` | Cât mută un clic pe o săgeată. |

| Proprietate de stil | Implicit | Ce este |
|---|---|---|
| `chars` | ale terminalului | Din ce caractere sunt desenate săgețile, pista și cursorul barei. |

Părțile sale sunt `arrow` și `thumb`, pentru ca o foaie de stil să le coloreze diferit de pistă.

## Evenimente și mouse-ul

| Eveniment | Poartă | Când |
|---|---|---|
| `ScrollEvent` (`on_scroll`) | `value`: unde a cerut utilizatorul să ajungă | Un clic, o tragere a cursorului barei, rotița |

- O apăsare pe o săgeată avansează cu `step`, pe pistă cu `page`, și ambele se repetă cât timp butonul rămâne apăsat
  deasupra părții apăsate.
- O apăsare pe cursorul barei îl trage: bara preia mouse-ul până la eliberare.
- Rotița mută trei pași la o treaptă.

## Vedeți și

- [`ScrollBar` în referința bibliotecii](../../../reference/navml/widgets/dialog/scroll_bar/scroll_bar.md#scrollbar)
- [ListViewer](list-viewer.md), [TreeView](tree-view.md)
- [Evenimente, comenzi și taste](../05-events-commands-keys.md)
