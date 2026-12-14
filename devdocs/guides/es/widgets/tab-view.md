<!-- source: 3fe14bd186e9 -->
# TabView

Páginas tras una fila de pestañas, mostrándose una página cada vez: un cuadro de diálogo que contiene varios grupos
de ajustes. Cada hijo es una página, y su pestaña lleva como rótulo el `title` de la página. Un `TabPage` es la
página que no es nada más: un contenedor con título cuyos controles conservan los ids del cuadro de diálogo.

![Un cuadro de diálogo con tres pestañas, mostrando su página General](../../en/widgets/shots/tab-view.svg)

## En el marcado

```nml
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.field import Field
from navml.widgets.dialog.tab_page import TabPage
from navml.widgets.dialog.tab_view import TabView

#: Options, a page to a group.
OptionsDialog(Dialog):
    modal_width: 50
    modal_height: 13
    title: "Options"

    TabView:
        id: tabs
        y: 1
        height: 8
        anchors:
            left: 0
            right: 0
        tooltips: ["How it starts", "What it shows", "Where files go"]

        TabPage:
            id: general
            title: "General"

            CheckBoxes:
                id: startup
                x: 2
                y: 2
                height: 2
                anchors:
                    right: 2
                items: ["~R~estore the desktop", "~S~how the clock"]

        TabPage:
            id: display
            title: "Display"

        TabPage:
            id: paths
            title: "Paths"

            Field:
                id: temp
                x: 2
                y: 2
                anchors:
                    right: 2
                label_text: "~T~emporary"
                label_width: 11
```

La primera fila de una página es la línea base de las pestañas: disponga sus controles a partir de `y: 1` o más
abajo, como en un cuadro de diálogo cuya primera fila es su marco. Cada id es del cuadro de diálogo, esté en la
página que esté (`dialog.temp.value`).

## En Python

<!-- shot: 56x16 -->
```python
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.tab_page import TabPage
from navml.widgets.dialog.tab_view import TabView


def example() -> Dialog:
    dialog = Dialog(title="Options", modal_width=50, modal_height=13)
    tabs = TabView(parent=dialog, x=0, y=1, width=50, height=8)
    general = TabPage(parent=tabs, title="General")
    CheckBoxes(parent=general, x=2, y=2, width=44, height=2,
               items=["~R~estore the desktop", "~S~how the clock"], value=0b10)
    TabPage(parent=tabs, title="Display")
    TabPage(parent=tabs, title="Paths")
    return dialog
```

Cualquier widget puede ser una página: un componente propio con una propiedad `title` funciona igual de bien que un
`TabPage`. Se cambia de página con `tabs.select(index)`, nunca asignando `current`: `select` además oculta las demás
y mueve el teclado.

## Propiedades

| Propiedad | Predeterminado | Qué es |
|---|---|---|
| `current` | `0` | El índice de la página mostrada. Se cambia con `select()`. |
| `side` | `"top"` | `top`: pestañas en recuadro sobre la página; `left`: una columna de pestañas al lado; `simple`: rótulos sin más sobre una línea. |
| `tooltips` | `[]` | El tooltip de cada pestaña, al paso de las páginas. |
| `joins_frame` | `False` | Si los extremos de la tira quedan sobre el marco del padre, uniéndose a él en tes. |
| `TabPage.title` | `""` | El rótulo de la pestaña de la página. |

Propiedades de estilo: `border` (`single`) para las pestañas y la línea base; partes `::tab`, `::selected`, `::arrow`
y `::current`.

| Método | Qué hace |
|---|---|
| `select(index)` | Muestra solo la página *index* y le da el teclado |
| `pages` | Las páginas, en el orden de las pestañas |
| `page_of(widget)` | La página en la que está un widget |

## Teclas

| Tecla | Qué hace |
|---|---|
| Ctrl+PgDn, Ctrl+PgUp | La página siguiente o anterior, desde cualquier lugar de una página (también Ctrl+Tab, Ctrl+Shift+Tab) |
| PgDn, PgUp | Lo mismo, salvo que el control que tiene el teclado las use |
| Left, Right, Home, End | Con el teclado en la tira: otra pestaña |
| Tab | De la tira a la página, donde estuvo el teclado por última vez en ella |

La tira va la última en el orden de Tab del cuadro de diálogo, después de sus botones. Un clic en una pestaña la
selecciona; las pestañas que no caben se desplazan entre `←` y `→`.

## Véase también

- [`TabView` en la referencia de la biblioteca](../../../reference/navml/widgets/dialog/tab_view/tab_view.md#tabview)
- [`TabPage` en la referencia de la biblioteca](../../../reference/navml/widgets/dialog/tab_page/tab_page.md#tabpage)
- [TabStrip](tab-strip.md), [Dialog](dialog.md), [StackLayout](stack-layout.md)
