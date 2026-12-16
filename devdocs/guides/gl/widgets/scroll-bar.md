<!-- source: ced21dbcbf18 -->
# ScrollBar

Unha barra cunha frecha en cada extremo e un indicador de posición que mostra onde está unha vista dentro de algo
máis longo ca ela: o `TScrollBar` de Turbo Vision. É un recurso para o rato e nunca toma o teclado; as teclas tenas a
vista que hai ao seu lado. Un [ListViewer](list-viewer.md) xa ten unha; esta páxina é para unha vista propia.

![Unha barra de desprazamento vertical e outra horizontal nunha caixa de diálogo](../../en/widgets/shots/scroll-bar.svg)

## En marcado

**Unha barra de desprazamento emite en lugar de moverse ela mesma.** Un clic, un arrastre ou a roda do rato xeran un
`ScrollEvent` que leva o valor pedido; o propietario decide, e move a barra (e a súa vista) asignando `value`:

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

Un `value` vinculado (`value: parent.top`) é a forma habitual: o manexador move no seu lugar aquilo ao que está
vinculado.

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

`await bar.scroll_to(value)` pide o mesmo desde o código: emite, e non move nada.

## Propiedades

| Propiedade | Por defecto | Que é |
|---|---|---|
| `orientation` | `"vertical"` | `vertical` ou `horizontal`. |
| `value` | `0` | Onde comeza a vista, de 0 a `maximum`. |
| `maximum` | `0` | O `value` máis grande. Cero: nada que desprazar, un carril completo e ningún indicador de posición. |
| `page` | `1` | Canto move un clic no carril, e que longo se debuxa o indicador de posición. |
| `step` | `1` | Canto move un clic nunha frecha. |

| Propiedade de estilo | Por defecto | Que é |
|---|---|---|
| `chars` | os do terminal | Con que caracteres se debuxan as frechas, o carril e o indicador de posición. |

As súas partes son `arrow` e `thumb`, para que unha folla de estilos as colore á parte do carril.

## Eventos e o rato

| Evento | Que leva | Cando |
|---|---|---|
| `ScrollEvent` (`on_scroll`) | `value`: a onde pediu ir o usuario | Un clic, un arrastre do indicador de posición, a roda do rato |

- Premer nunha frecha avanza `step`, no carril `page`, e ambos se repiten mentres se manteñen sobre a parte premida.
- Premer no indicador de posición arrástrao: a barra toma o rato ata que se solta.
- A roda do rato move tres pasos por cada punto.

## Vexa tamén

- [`ScrollBar` na referencia da biblioteca](../../../reference/navml/widgets/dialog/scroll_bar/scroll_bar.md#scrollbar)
- [ListViewer](list-viewer.md), [TreeView](tree-view.md)
- [Eventos, ordes e teclas](../05-events-commands-keys.md)
