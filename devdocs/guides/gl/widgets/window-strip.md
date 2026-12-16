<!-- source: f217fd9d443a -->
# WindowStrip

As xanelas dun [Desktop](desktop.md) nunha liña, por número, coa de arriba marcada; un clic nunha tráea á fronte e a
roda do rato percórreas. Navigator colócaa no extremo dereito da súa barra de menú. Non pinta nada mentres hai menos de
dúas xanelas, xa que unha soa nunca queda fóra da vista.

![Unha barra de menú coa barra de xanelas no seu extremo dereito, sobre tres xanelas](../../en/widgets/shots/window-strip.svg)

## En marcado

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

A barra de xanelas vai despois da barra de menú para pintar por riba dela.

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

| Propiedade | Por defecto | Que é |
|---|---|---|
| `desktop` | `None` | O escritorio cuxas xanelas se listan. |
| `labels` | `False` | Se un chip leva o `short_name()` da xanela despois do seu número. |
| `align` | `"left"` | A que extremo do seu ancho se arriman os chips: `"left"` ou `"right"`. |

Os nomes demasiado longos para o ancho recórtanse por igual, ata quedar só os números; o que aínda así non cabe
cóntase ao final como `+3`. A axuda emerxente dun chip é o nome completo da súa xanela e a tecla que a trae á fronte.

As súas partes para unha folla de estilos: `WindowStrip::chip` e `WindowStrip::number`, cada unha con `:selected`
para a xanela de arriba.

## Eventos e teclas

Non toma ningunha tecla. Un clic nun chip activa esa xanela; a roda do rato sobre a barra trae á fronte o número
seguinte ou o anterior, dando a volta do último ao primeiro.

## Vexa tamén

- [`WindowStrip` na referencia da biblioteca](../../../reference/navml/widgets/window_strip/window_strip.md#windowstrip)
- [Desktop](desktop.md), [Window](window.md), [WindowList](window-list.md)
- [Xanelas e menús](../10-windows-and-menus.md)
