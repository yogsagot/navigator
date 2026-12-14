<!-- source: ced21dbcbf18 -->
# ScrollBar

Una barra amb una fletxa a cada extrem i un cursor de la barra que mostra on és una vista dins d'una cosa més llarga
que ella: el `TScrollBar` de Turbo Vision. És una ajuda per al ratolí i mai no pren el teclat; les tecles les té la
vista del costat. Un [ListViewer](list-viewer.md) ja en té una; aquesta pàgina és per a una vista pròpia.

![Una barra de desplaçament vertical i una d'horitzontal en un diàleg](../../en/widgets/shots/scroll-bar.svg)

## En marcatge

**Una barra de desplaçament emet en lloc de moure's ella mateixa.** Un clic, un arrossegament o la roda del ratolí
generen un `ScrollEvent` que porta el valor demanat; el propietari decideix, i mou la barra (i la seva vista) assignant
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

Un `value` vinculat (`value: parent.top`) és la forma habitual: el gestor mou allò a què està vinculat.

## En Python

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

`await bar.scroll_to(value)` demana el mateix des del codi: emet, i no mou res.

## Propietats

| Propietat | Per defecte | Què és |
|---|---|---|
| `orientation` | `"vertical"` | `vertical` o `horizontal`. |
| `value` | `0` | On comença la vista, de 0 a `maximum`. |
| `maximum` | `0` | El `value` més gran. Zero: res per desplaçar, una pista sencera i cap cursor de la barra. |
| `page` | `1` | Quant es mou un clic a la pista, i quina llargada té el cursor de la barra dibuixat. |
| `step` | `1` | Quant es mou un clic a una fletxa. |

| Propietat d'estil | Per defecte | Què és |
|---|---|---|
| `chars` | els del terminal | Amb quins caràcters es dibuixen les fletxes, la pista i el cursor de la barra. |

Les seves parts són `arrow` i `thumb`, perquè un full d'estils les acoloreixi a part de la pista.

## Esdeveniments i el ratolí

| Esdeveniment | Què porta | Quan |
|---|---|---|
| `ScrollEvent` (`on_scroll`) | `value`: on l'usuari ha demanat anar | Un clic, un arrossegament del cursor de la barra, la roda del ratolí |

- Prémer una fletxa avança `step`, prémer la pista avança `page`, i tots dos es repeteixen mentre es manté premut damunt
  de la part premuda.
- Prémer el cursor de la barra l'arrossega: la barra es queda el ratolí fins que es deixa anar.
- La roda del ratolí mou tres passos per osca.

## Vegeu també

- [`ScrollBar` a la referència de la biblioteca](../../../reference/navml/widgets/dialog/scroll_bar/scroll_bar.md#scrollbar)
- [ListViewer](list-viewer.md), [TreeView](tree-view.md)
- [Esdeveniments, ordres i tecles](../05-events-commands-keys.md)
