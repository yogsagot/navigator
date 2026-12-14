<!-- source: ca0c83f4b971 -->
# StaticText

Un bloque de texto que se ajusta a varias líneas y nunca toma el teclado: el `TStaticText` de Turbo Vision. Las
palabras propias de un cuadro de diálogo van en uno. Un título que pertenece a un control y le da el foco es, en
cambio, un [Label](label.md).

![Texto estático en un cuadro de diálogo: un párrafo ajustado y una línea centrada](../../en/widgets/shots/static-text.svg)

## En el marcado

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText

#: Say what the program is.
AboutDialog(Dialog):
    modal_width: 46
    modal_height: 12
    title: "About"
    buttons: "ok"

    StaticText:
        x: 2
        y: 2
        height: 3
        anchors:
            right: 2
        wrap: True
        text: "A two-panel file manager for POSIX terminals, in the manner of DOS Navigator."

    StaticText:
        x: 2
        y: 6
        anchors:
            right: 2
        align: "center"
        links: True
        text: "https://github.com/yogsagot/navigator"
```

`StaticText` tiene una fila de alto salvo que se diga otra cosa: dele un `height` para el texto ajustado.

## En Python

<!-- shot: 52x14 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText


def example() -> Dialog:
    dialog = Dialog(title="About", buttons="ok", modal_width=46, modal_height=12)
    StaticText(parent=dialog, x=2, y=2, width=42, height=3, wrap=True,
               text="A two-panel file manager for POSIX terminals, in the manner of DOS Navigator.")
    StaticText(parent=dialog, x=2, y=6, width=42, align="center", links=True,
               text="https://github.com/yogsagot/navigator")
    return dialog
```

Para cambiar lo que dice, asigne `text`; se repinta.

## Propiedades

| Propiedad | Predeterminado | Qué es |
|---|---|---|
| `text` | `""` | El texto. Puede llevar saltos de línea y un tramo `~A~`, pintado en el color de atajo. |
| `align` | `"left"` | `left`, `center` o `right`, para cada línea por separado. |
| `wrap` | `False` | Pasa a la línea siguiente lo que de una línea no cabe en el ancho del widget; desactivado, la línea se recorta. |
| `links` | `False` | Escribe una dirección `http://` o `https://` del texto como un hipervínculo que el terminal puede abrir. |

## Véase también

- [`StaticText` en la referencia de la biblioteca](../../../reference/navml/widgets/dialog/static_text/static_text.md#statictext)
- [Label](label.md), [Button](button.md)
- [Cuadros de diálogo y controles](../09-dialogs-and-controls.md)
