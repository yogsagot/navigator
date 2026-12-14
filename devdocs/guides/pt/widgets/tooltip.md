<!-- source: 9c2100ae9b4a -->
# Tooltip

A caixa em que a `tooltip` de um widget é mostrada: o navkit exibe uma ao lado do ponteiro quando o mouse fica parado
sobre um widget que tem uma, e a retira na próxima entrada. Shift+F11 mostra a dica de onde o teclado está, para um
terminal que não informa ponteiro parado e para quem não usa o mouse. Você dá o texto; a aplicação faz a caixa.

![Um diálogo com a segunda caixa de seleção em foco e a dica dela mostrada embaixo](../../en/widgets/shots/tooltip.svg)

## Na marcação

`tooltip` é uma propriedade de todo widget, então é uma linha onde quer que o widget seja declarado:

```nml
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog

#: Copy's options, each explained by a tooltip.
CopyOptions(Dialog):
    modal_width: 40
    modal_height: 9
    title: "Copy"
    buttons: "ok"

    CheckBoxes:
        x: 3
        y: 2
        width: 34
        height: 2
        items: ["~K~eep dates", "Copy ~a~ccess rights"]
        tooltips: ["The copy gets the original's times", "Owner, group and mode as the original's"]
        tooltip: "How the copies are made"
```

Um cluster recebe uma dica por item (`tooltips`); um item sem dica mostra a `tooltip` do próprio cluster. Um widget
sem dica mostra o que diz o ancestral mais próximo que tenha uma.

## Em Python

<!-- shot: 60x11 -->
```python
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog


def example() -> Dialog:
    dialog = Dialog(title="Copy", buttons="ok", modal_width=40, modal_height=9)
    options = CheckBoxes(parent=dialog, x=3, y=2, width=34, height=2,
                         items=["~K~eep dates", "Copy ~a~ccess rights"])
    options.tooltips = ["The copy gets the original's times", "Owner, group and mode as the original's"]
    options.tooltip = "How the copies are made"
    return dialog
```

A imagem é Shift+F11 pressionado na segunda caixa de seleção: `app.show_focus_tooltip()` faz o mesmo pelo código. Um
widget que desenha várias coisas responde por posição, sobrescrevendo `tooltip_at(x, y)`, e diz onde o teclado está
entre elas com `tooltip_anchor()`:

```python
from navkit.widget import Widget


class Ruler(Widget):
    def tooltip_at(self, x: int, y: int) -> str:
        return f"Column {x + 1}"

    def tooltip_anchor(self) -> tuple[int, int]:
        return (0, 0)
```

## Teclas numa dica

Uma string simples é mostrada como está, com til e tudo, então um caminho nunca precisa de escape. Para destacar uma
tecla na cor `key` da dica, monte o texto com `with_keys`, que o transforma em `Markup`:

```python
from navkit.tooltip import lines, plain, with_keys

text = with_keys("Close the window", "Ctrl-F4")
assert plain(text) == "Close the window (Ctrl-F4)"
both = lines(text, "Nothing to close")      # a line each
assert plain(both) == "Close the window (Ctrl-F4)\nNothing to close"
```

## Propriedades

| Em qualquer widget | O que é |
|---|---|
| `tooltip` | O que o mouse parado sobre ele mostra; `""` para nada. |
| `tooltip_passes` | Se, sem dica própria, ele deixa os ancestrais responderem. `False` na barra de rolagem de uma lista. |
| `tooltip_at(x, y)` | A dica num ponto, nas suas próprias coordenadas: `tooltip`, a menos que sobrescrito. |
| `tooltip_anchor()` | Onde o teclado está nele, para Shift+F11: o cursor, senão o canto. |

| Na aplicação | O que é |
|---|---|
| `tooltip_delay` | Milissegundos que o ponteiro fica parado antes de a caixa aparecer. |
| `show_focus_tooltip()` | Mostra a dica do teclado agora; `False` onde não há nenhuma. |

O próprio widget `Tooltip` tem `text` (uma linha por `\n`) e `anchor`, a célula do ponteiro. Ele se posiciona uma
célula abaixo e à direita da âncora, ou à esquerda ou acima dela onde passaria da borda, e quebra linhas mais largas
que a tela. Sua parte `::key` colore as teclas nomeadas em `Markup`.

## Veja também

- [`Tooltip` na referência da biblioteca](../../../reference/navkit/tooltip.md#tooltip)
- [Toast](toast.md), uma caixa que some sozinha
- [Widget](widget.md), onde `tooltip` é declarada
