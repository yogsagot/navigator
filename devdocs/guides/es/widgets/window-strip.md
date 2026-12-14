<!-- source: f217fd9d443a -->
# WindowStrip

Las ventanas de un [Desktop](desktop.md) en una sola línea, por número, con la de arriba marcada; un clic en una la
trae al frente y la rueda las recorre. Navigator la pone en el extremo derecho de su barra de menús. No pinta nada
mientras haya menos de dos ventanas, ya que una sola nunca queda fuera de la vista.

![Una barra de menús con la tira de ventanas en su extremo derecho, sobre tres ventanas](../../en/widgets/shots/window-strip.svg)

## En el marcado

```nml
from navml.widgets.desktop import Desktop
from navml.widgets.menu.menu_bar import MenuBar
from navml.widgets.window_strip import WindowStrip

#: A menu bar over a desktop, the windows listed at the bar's right end.
Screen:
    Desktop:
        id: desktop
        y: 1
        anchors:
            left: 0
            right: 0
            bottom: 0

    MenuBar:
        id: menu
        y: 0
        height: 1
        anchors:
            left: 0
            right: 0

    WindowStrip:
        desktop: desktop
        labels: True
        align: "right"
        y: 0
        height: 1
        anchors:
            left: 10
            right: 1
```

La tira va después de la barra para pintarse encima de ella.

## En Python

<!-- shot: 60x12 -->
```python
from navkit.widget import Widget
from navml.widgets import Desktop, Window
from navml.widgets.menu.menu_bar import MenuBar
from navml.widgets.window_strip import WindowStrip


def example() -> Widget:
    screen = Widget()
    desktop = Desktop(parent=screen)
    desktop.pin_rect(0, 1, 60, 11)
    for k, title in enumerate(("Notes", "Log", "Bookmarks")):
        desktop.open(Window(title=title, x=2 + 6 * k, y=1 + 2 * k, width=30, height=6))
    bar = MenuBar(parent=screen)
    bar.pin_rect(0, 0, 60, 1)
    bar.add_submenu("~F~ile")
    # Bound, not assigned: a plain parent lays an assigned rectangle out to its own size.
    strip = WindowStrip(parent=screen)
    strip.pin_rect(10, 0, 49, 1)
    strip.desktop = desktop
    strip.labels = True
    strip.align = "right"
    return screen
```

## Propiedades

| Propiedad | Predeterminado | Qué es |
|---|---|---|
| `desktop` | `None` | El escritorio cuyas ventanas se listan. |
| `labels` | `False` | Si una ficha lleva el `short_name()` de la ventana después de su número. |
| `align` | `"left"` | A qué extremo de su ancho se ajustan las fichas: `"left"` o `"right"`. |

Los nombres demasiado largos para el ancho se recortan por igual, hasta quedar solo los números; lo que aun así no
cabe se cuenta al final como `+3`. El tooltip de una ficha es el nombre completo de su ventana y la tecla que la trae
al frente.

Sus partes para una hoja de estilos: `WindowStrip::chip` y `WindowStrip::number`, cada una con `:selected` para la
ventana de arriba.

## Eventos y teclas

No toma ninguna tecla. Un clic en una ficha activa esa ventana; la rueda sobre la tira trae al frente el número
siguiente o el anterior, pasando del último al primero.

## Véase también

- [`WindowStrip` en la referencia de la biblioteca](../../../reference/navml/widgets/window_strip/window_strip.md#windowstrip)
- [Desktop](desktop.md), [Window](window.md), [WindowList](window-list.md)
- [Ventanas y menús](../10-windows-and-menus.md)
