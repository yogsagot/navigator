<!-- source: f217fd9d443a -->
# WindowStrip

As janelas de um [Desktop](desktop.md) numa linha, por número, com a de cima marcada; um clique numa delas a traz
para a frente e a roda do mouse passa por elas. O Navigator a põe na extremidade direita da sua barra de menu. Ela
não desenha nada enquanto houver menos de duas janelas, já que uma única nunca fica fora de vista.

![Uma barra de menu com a faixa de janelas na extremidade direita, sobre três janelas](../../en/widgets/shots/window-strip.svg)

## Na marcação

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

A faixa vem depois da barra para ser desenhada por cima dela.

## Em Python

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

## Propriedades

| Propriedade | Padrão | O que é |
|---|---|---|
| `desktop` | `None` | A área de trabalho cujas janelas são listadas. |
| `labels` | `False` | Se cada etiqueta leva o `short_name()` da janela depois do número. |
| `align` | `"left"` | A que extremidade da sua largura as etiquetas se prendem: `"left"` ou `"right"`. |

Nomes longos demais para a largura são cortados por igual, até sobrarem só os números; o que ainda assim não couber é
contado no fim como `+3`. A dica de uma etiqueta é o nome inteiro da janela e a tecla que a traz para a frente.

Suas partes para uma folha de estilos: `WindowStrip::chip` e `WindowStrip::number`, cada uma com `:selected` para a
janela de cima.

## Eventos e teclas

Ela não recebe teclas. Um clique numa etiqueta ativa aquela janela; a roda do mouse sobre a faixa traz para a frente
o número seguinte ou o anterior, voltando do último para o primeiro.

## Veja também

- [`WindowStrip` na referência da biblioteca](../../../reference/navml/widgets/window_strip/window_strip.md#windowstrip)
- [Desktop](desktop.md), [Window](window.md), [WindowList](window-list.md)
- [Janelas e menus](../10-windows-and-menus.md)
