<!-- source: ced21dbcbf18 -->
# ScrollBar

Una barra con una flecha en cada extremo y un cuadro de desplazamiento que muestra dónde está una vista dentro de
algo más largo que ella: el `TScrollBar` de Turbo Vision. Es un recurso para el ratón y nunca toma el teclado; las
teclas las tiene la vista de al lado. Un [ListViewer](list-viewer.md) ya tiene una; esta página es para una vista
propia.

![Una barra de desplazamiento vertical y otra horizontal en un cuadro de diálogo](../../en/widgets/shots/scroll-bar.svg)

## En el marcado

**Una barra de desplazamiento emite un evento en lugar de moverse sola.** Un clic, un arrastre o la rueda lanzan un
`ScrollEvent` con el valor pedido; el propietario decide, y mueve la barra (y su vista) asignando `value`:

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

Un `value` enlazado (`value: parent.top`) es la forma habitual: el manejador mueve, en cambio, aquello a lo que está
enlazado.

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

`await bar.scroll_to(value)` pide lo mismo desde el código: emite, y no mueve nada.

## Propiedades

| Propiedad | Predeterminado | Qué es |
|---|---|---|
| `orientation` | `"vertical"` | `vertical` u `horizontal`. |
| `value` | `0` | Dónde empieza la vista, de 0 a `maximum`. |
| `maximum` | `0` | El `value` más grande. Cero: nada que desplazar, un carril completo y ningún cuadro. |
| `page` | `1` | Cuánto mueve un clic en el carril, y cuán largo se dibuja el cuadro. |
| `step` | `1` | Cuánto mueve un clic en una flecha. |

| Propiedad de estilo | Predeterminado | Qué es |
|---|---|---|
| `chars` | los del terminal | Con qué caracteres se dibujan las flechas, el carril y el cuadro. |

Sus partes son `arrow` y `thumb`, para que una hoja de estilos las coloree aparte del carril.

## Eventos y el ratón

| Evento | Contiene | Cuándo |
|---|---|---|
| `ScrollEvent` (`on_scroll`) | `value`: adónde pidió ir el usuario | Un clic, un arrastre del cuadro, la rueda |

- Una pulsación en una flecha avanza `step`; en el carril, `page`; y ambas se repiten mientras se mantienen sobre la
  parte pulsada.
- Una pulsación en el cuadro lo arrastra: la barra se queda con el ratón hasta que se suelta.
- La rueda mueve tres pasos por muesca.

## Véase también

- [`ScrollBar` en la referencia de la biblioteca](../../../reference/navml/widgets/dialog/scroll_bar/scroll_bar.md#scrollbar)
- [ListViewer](list-viewer.md), [TreeView](tree-view.md)
- [Eventos, comandos y teclas](../05-events-commands-keys.md)
