<!-- source: 54ae5f94b021 -->
# ColorSelector

Uma grade de quatro por quatro das dezesseis cores do PC, uma delas escolhida: o `TColorSelector` do Turbo Vision. O seu parceiro `ColorDisplay` mostra uma amostra de texto nas cores que estão sendo escolhidas. *Opções > Cores* no Navigator é construído com eles.

![Um seletor de cor de primeiro plano e um de fundo, com uma amostra de texto no par escolhido](../../en/widgets/shots/color-selector.svg)

## Na marcação

`color` é um índice em `COLORS`, os dezesseis nomes na ordem do byte de atributo. Um `ColorDisplay` vinculado a dois seletores os acompanha conforme mudam:

```nml
from navkit.style import Style
from navkit.stylesheet import COLOR_NAMES
from navml.widgets.dialog.color_selector import COLORS, ColorDisplay, ColorSelector
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label

#: Pick a pair of colours.
ColoursDialog(Dialog):
    modal_width: 36
    modal_height: 14
    title: "Colours"

    Label:
        x: 2
        y: 2
        width: 12
        text: "~F~oreground"
        link: fore

    ColorSelector:
        id: fore
        x: 2
        y: 3
        width: 12
        height: 4
        color: 14

    Label:
        x: 18
        y: 2
        width: 12
        text: "~B~ackground"
        link: back

    ColorSelector:
        id: back
        x: 18
        y: 3
        width: 12
        height: 4
        color: 1

    ColorDisplay:
        x: 2
        y: 8
        width: 28
        height: 1
        sample: Style(fg=COLOR_NAMES[COLORS[max(0, fore.color)]], bg=COLOR_NAMES[COLORS[max(0, back.color)]])
```

## Em Python

<!-- shot: 42x16 -->
```python
from navkit.reactive import bind
from navkit.style import Style
from navkit.stylesheet import COLOR_NAMES
from navml.widgets.dialog.color_selector import COLORS, ColorDisplay, ColorSelector
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label


def example() -> Dialog:
    dialog = Dialog(title="Colours", modal_width=36, modal_height=14)
    fore = ColorSelector(parent=dialog, x=2, y=3, width=12, height=4, color=COLORS.index("yellow"))
    back = ColorSelector(parent=dialog, x=18, y=3, width=12, height=4, color=COLORS.index("blue"))
    Label(parent=dialog, x=2, y=2, width=12, text="~F~oreground", link=fore)
    Label(parent=dialog, x=18, y=2, width=12, text="~B~ackground", link=back)
    sample = ColorDisplay(parent=dialog, x=2, y=8, width=28, height=1)
    sample.sample = bind(lambda _: Style(fg=COLOR_NAMES[COLORS[max(0, fore.color)]],
                                          bg=COLOR_NAMES[COLORS[max(0, back.color)]]))
    return dialog
```

Um seletor tem doze colunas (quatro células de três) por quatro linhas. `choose(index)` é o que uma tecla ou um clique faz; `color` é `-1` quando o que quem chama tem não é nenhuma das dezesseis, e então nenhuma célula fica marcada.

## Propriedades

| Widget | Propriedade | Padrão | O que é |
|---|---|---|---|
| `ColorSelector` | `color` | `-1` | O índice da cor escolhida em `COLORS`, ou `-1` para nenhuma. |
| `ColorDisplay` | `sample` | `Style()` | O estilo em que a amostra é desenhada. |
| `ColorDisplay` | `text` | `" Text "` | O que é mostrado, repetido ao longo da área (traduzido). |

As cores são desenhadas pelo nome, então `blue` é o que o terminal, ou uma paleta fixada, desenhar como azul. Um `ColorDisplay` nunca recebe o teclado.

## Teclas

| Tecla | O que faz |
|---|---|
| Left, Right | A cor anterior ou a seguinte, dando a volta |
| Up, Down | Uma linha acima ou abaixo; saindo por uma borda, para a coluna seguinte, de modo que uma tecla mantida pressionada percorre todas as cores |

Um clique escolhe a célula sob o ponteiro; passar o mouse sobre uma mostra o nome da cor.

## Veja também

- [`ColorSelector` na referência da biblioteca](../../../reference/navml/widgets/dialog/color_selector/color_selector.md#colorselector)
- [RadioButtons](radio-buttons.md), [Control](control.md)
- [Folhas de estilos](../06-stylesheets.md)
