<!-- source: ced21dbcbf18 -->
# ScrollBar

Juosta su rodykle kiekviename gale ir slankikliu, rodančiu, kur yra rodinys kažkame ilgesniame už save: Turbo Vision
`TScrollBar`. Ji skirta pelei ir niekada negauna klaviatūros; klavišus turi šalia esantis rodinys.
[ListViewer](list-viewer.md) jau turi savo; šis puslapis skirtas jūsų pačių rodiniui.

![Vertikali ir horizontali slinkties juostos dialogo lange](../../en/widgets/shots/scroll-bar.svg)

## Žymėjime

**Slinkties juosta siunčia įvykį, o ne juda pati.** Spustelėjimas, vilkimas ar ratukas iškelia `ScrollEvent` su
prašoma reikšme; savininkas nusprendžia ir perkelia juostą (ir jos rodinį) nustatydamas `value`:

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

Susieta `value` (`value: parent.top`) yra įprasta forma: apdorojimo funkcija vietoj to perkelia tai, su kuo ji
susieta.

## Python kalba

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

`await bar.scroll_to(value)` to paties paprašo iš kodo: siunčia įvykį ir nieko neperkelia.

## Savybės

| Savybė | Numatytoji reikšmė | Kas tai yra |
|---|---|---|
| `orientation` | `"vertical"` | `vertical` arba `horizontal`. |
| `value` | `0` | Kur prasideda rodinys, nuo 0 iki `maximum`. |
| `maximum` | `0` | Didžiausia `value`. Nulis: nėra ką slinkti, visas takelis ir jokio slankiklio. |
| `page` | `1` | Kiek perkelia spustelėjimas ant takelio ir kokio ilgio piešiamas slankiklis. |
| `step` | `1` | Kiek perkelia spustelėjimas ant rodyklės. |

| Stiliaus savybė | Numatytoji reikšmė | Kas tai yra |
|---|---|---|
| `chars` | terminalo | Iš kokių simbolių piešiamos rodyklės, takelis ir slankiklis. |

Jos dalys yra `arrow` ir `thumb`, kad stilių lapas galėtų jas nuspalvinti kitaip nei takelį.

## Įvykiai ir pelė

| Įvykis | Ką neša | Kada |
|---|---|---|
| `ScrollEvent` (`on_scroll`) | `value`: kur naudotojas paprašė pereiti | Spustelėjimas, slankiklio vilkimas, ratukas |

- Paspaudimas ant rodyklės perkelia per `step`, ant takelio – per `page`, ir abu kartojasi, kol mygtukas laikomas virš
  paspaustos dalies.
- Paspaudimas ant slankiklio jį velka: juosta valdo pelę iki atleidimo.
- Ratukas per vieną pasukimą perkelia tris žingsnius.

## Taip pat žr.

- [`ScrollBar` bibliotekos žinyne](../../../reference/navml/widgets/dialog/scroll_bar/scroll_bar.md#scrollbar)
- [ListViewer](list-viewer.md), [TreeView](tree-view.md)
- [Įvykiai, komandos ir klavišai](../05-events-commands-keys.md)
