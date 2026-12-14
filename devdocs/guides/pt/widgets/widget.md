<!-- source: c7cb46934b2d -->
# Widget

A classe base do navkit, que é tudo o que está na tela: um retângulo no pai, com filhos, um estilo da folha de estilos
e um `render` que o desenha. Um widget seu é uma subclasse que declara o próprio estado como campos `reactive` e os
desenha; qualquer coisa que mude um deles o redesenha.

![Três medidores de nível desenhados por um widget próprio: CPU, Memory e Disk](../../en/widgets/shots/widget.svg)

## Na marcação

Um documento cuja raiz não tem base, `Name:`, deriva de `Widget`. A marcação constrói um widget a partir de outros;
um que se desenha sozinho faz isso no `render` da sua metade escrita à mão.

```nml
from navml.widgets.dialog.static_text import StaticText

#: A status line: a message on the left, the time on the right.
StatusLine:
    class default_height: 1

    #: What it says.
    property message: ""
    #: The time, as it is shown.
    property clock: "12:00"

    style:
        fg: black
        bg: cyan

    StaticText:
        x: 1
        width: max(0, parent.width - 8)
        height: 1
        text: root.message

    StaticText:
        x: max(0, parent.width - 6)
        width: 5
        height: 1
        text: root.clock
```

## Em Python

<!-- shot: 32x3 -->
```python
from navkit.reactive import reactive
from navkit.screen import Surface
from navkit.widget import Widget


class Level(Widget):
    """A caption and how full something is, as a bar."""

    caption: str = reactive("")
    value: int = reactive(0)          # out of 100

    #: The filled part of the bar, for a sheet to colour apart.
    parts = ("bar",)
    #: One row, unless whoever places it says more.
    default_height = 1

    def render(self, surface: Surface) -> None:
        room = max(0, self.width - 14)
        filled = room * min(100, max(0, self.value)) // 100
        surface.fill(0, 0, self.width, self.height, " ", self.style)
        surface.draw_text(0, 0, self.caption, self.style, 8)
        surface.fill(8, 0, filled, 1, "█", self.part_style("bar"))
        surface.fill(8 + filled, 0, room - filled, 1, "·", self.style)
        surface.draw_text(self.width - 5, 0, f"{self.value:3d}%", self.style)


def example() -> Widget:
    board = Widget()
    for row, (caption, value) in enumerate((("CPU", 37), ("Memory", 64), ("Disk", 91))):
        level = Level(parent=board)
        level.caption, level.value = caption, value
        level.pin_rect(0, row, 32, 1)
    return board
```

Uma subclasse simples de `Widget` recebe só as palavras-chave da base (geometria, `parent`, `inline_style`): seus
próprios campos reativos são atribuídos depois de criada. Um componente de marcação e um [Control](control.md)
recebem os seus também como palavras-chave. Um `Widget` simples dispõe os filhos no próprio tamanho, a menos que um
lado esteja vinculado: `pin_rect` vincula os quatro.

Uma folha estiliza a nova classe pelo nome, e suas partes depois de `::`:

```nss
Level            { fg: white; bg: blue }
Level::bar       { fg: yellow }
```

O texto é desenhado com `draw_text` ou `draw_runs`, nunca uma célula de cada vez, para que hebraico e árabe saiam na
ordem certa.

## O que uma subclasse usa

| Nome | O que é |
|---|---|
| `x`, `y`, `width`, `height` | Sua posição no pai. Vincule-os (`bind(lambda w: ...)`, `pin_rect`, `pin_edges`, `fill_parent`) para mantê-los. |
| `visible` | Se ele e seus filhos são desenhados e alcançados. |
| `can_focus` | Se ele recebe o teclado; `focus()` o dá. |
| `tooltip` | O que o mouse parado sobre ele mostra; `tooltip_at(x, y)` para um widget que desenha várias coisas. |
| `inline_style`, `merge_style()` | Suas próprias declarações, por cima das da folha. `style` é computado a partir das duas. |
| `parts`, `part_style(name, **states)` | As peças que ele desenha com aparência própria, e como cada uma fica num estado. |
| `default_height` | Sua altura quando nenhuma é dada. |
| `render(surface)` | Desenha-o, nas suas próprias coordenadas. |
| `mounted()`, `unmounting()` | Quando ele entra numa árvore viva e quando sai dela: efeitos e timers começam e param aqui. |
| `on_key`, `on_mouse_click`, `on_<event>` | Tratadores, todos `async`; `True` significa tratado. |
| `keys` | Uma tabela de teclas, `{"ctrl+s": Save}`. |
| `add(child)`, `remove(child)` | Seus filhos. |
| `emit(event)` | Lança um evento para ele e seus ancestrais. |

## Veja também

- [`Widget` na referência da biblioteca](../../../reference/navkit/widget.md#widget)
- [Control](control.md), a base de tudo o que um diálogo pode focar
- [Widgets pelo Python](../11-widgets-from-python.md) e [Folhas de estilos](../06-stylesheets.md)
