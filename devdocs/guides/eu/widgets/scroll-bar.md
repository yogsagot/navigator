<!-- source: ced21dbcbf18 -->
# ScrollBar

Mutur bakoitzean gezi bat eta korritze-botoi bat dituen barra; korritze-botoiak erakusten du ikuspegi bat non dagoen
bera baino luzeagoa den zerbaitean: Turbo Vision-en `TScrollBar`. Saguarentzako laguntza bat da eta ez du inoiz
teklatua hartzen; haren ondoko ikuspegiak ditu teklak. [ListViewer](list-viewer.md) batek badu bat; orri hau zure
ikuspegi propio baterako da.

![Korritze-barra bertikal bat eta horizontal bat elkarrizketa-koadro batean](../../en/widgets/shots/scroll-bar.svg)

## Markaketan

**Korritze-barrak gertaera bat igortzen du, bere kabuz mugitu beharrean.** Klik batek, arrastatze batek edo
sagu-gurpilak eskatutako balioa daraman `ScrollEvent` bat sortzen du; jabeak erabakitzen du, eta barra (eta haren
ikuspegia) mugitzen du `value` ezarrita:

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

`value` lotua (`value: parent.top`) da ohiko forma: kudeatzaileak, horren ordez, lotuta dagoen hura mugitzen du.

## Pythonen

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

`await bar.scroll_to(value)` deiak gauza bera eskatzen du kodetik: gertaera igortzen du, eta ez du ezer mugitzen.

## Propietateak

| Propietatea | Lehenetsia | Zer den |
|---|---|---|
| `orientation` | `"vertical"` | `vertical` edo `horizontal`. |
| `value` | `0` | Ikuspegia non hasten den, 0tik `maximum` baliora. |
| `maximum` | `0` | `value` handiena. Zero: ez dago ezer korritzeko, bide osoa eta korritze-botoirik gabe. |
| `page` | `1` | Bidean egindako klik batek zenbat mugitzen duen, eta korritze-botoia zein luze marrazten den. |
| `step` | `1` | Gezi batean egindako klik batek zenbat mugitzen duen. |

| Estilo-propietatea | Lehenetsia | Zer den |
|---|---|---|
| `chars` | terminalarenak | Geziak, bidea eta korritze-botoia zein karakterez marrazten diren. |

Haren zatiak `arrow` eta `thumb` dira, estilo-orri batek bidetik bereizita koloreztatzeko.

## Gertaerak eta sagua

| Gertaera | Zer darama | Noiz |
|---|---|---|
| `ScrollEvent` (`on_scroll`) | `value`: erabiltzaileak joan nahi duen tokia | Klik bat, korritze-botoiaren arrastatze bat, sagu-gurpila |

- Gezi batean sakatzeak `step` urratsa egiten du, bidean `page` urratsa, eta biak errepikatzen dira sakatutako zatiaren
  gainean eusten den bitartean.
- Korritze-botoian sakatzeak hura arrastatzen du: barrak sagua hartzen du askatu arte.
- Sagu-gurpilak hiru urrats mugitzen du koska bakoitzeko.

## Ikusi hauek ere

- [`ScrollBar` liburutegiaren erreferentzian](../../../reference/navml/widgets/dialog/scroll_bar/scroll_bar.md#scrollbar)
- [ListViewer](list-viewer.md), [TreeView](tree-view.md)
- [Gertaerak, komandoak eta teklak](../05-events-commands-keys.md)
