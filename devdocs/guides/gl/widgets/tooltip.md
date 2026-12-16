<!-- source: 9c2100ae9b4a -->
# Tooltip

A caixa na que se mostra o `tooltip` dun widget: navkit pon unha ao lado do punteiro cando o rato estivo parado sobre
un widget que a ten, e quítaa coa seguinte entrada. Shift+F11 mostra a axuda emerxente de onde está o teclado, para
un terminal que non informa dun punteiro parado e para quen non bota man do rato. Vostede dá o texto; a aplicación fai
a caixa.

![Unha caixa de diálogo coa súa segunda caixa de verificación enfocada e a súa axuda emerxente mostrada debaixo](../../en/widgets/shots/tooltip.svg)

## En marcado

`tooltip` é unha propiedade de todo widget, así que é unha liña alí onde se declare o widget:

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

Un cluster leva unha axuda emerxente por elemento (`tooltips`); un elemento sen ela mostra o `tooltip` propio do
cluster. Un widget sen axuda emerxente mostra o que diga o antecesor máis próximo que teña unha.

## En Python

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

A imaxe é Shift+F11 premido sobre a segunda caixa de verificación: `app.show_focus_tooltip()` fai o mesmo desde o
código. Un widget que pinta varias cousas responde segundo o lugar, sobrescribindo `tooltip_at(x, y)`, e di onde está
o teclado entre elas con `tooltip_anchor()`:

```python
from navkit.widget import Widget


class Ruler(Widget):
    def tooltip_at(self, x: int, y: int) -> str:
        return f"Column {x + 1}"

    def tooltip_anchor(self) -> tuple[int, int]:
        return (0, 0)
```

## Teclas nunha axuda emerxente

Unha cadea simple móstrase tal cal, tiles incluídos, así que un camiño nunca precisa escape. Para destacar unha tecla
na cor `key` da axuda emerxente, constrúa o texto con `with_keys`, que o converte en `Markup`:

```python
from navkit.tooltip import lines, plain, with_keys

text = with_keys("Close the window", "Ctrl-F4")
assert plain(text) == "Close the window (Ctrl-F4)"
both = lines(text, "Nothing to close")      # a line each
assert plain(both) == "Close the window (Ctrl-F4)\nNothing to close"
```

## Propiedades

| En calquera widget | Que é |
|---|---|
| `tooltip` | O que mostra o rato parado sobre el; `""` para nada. |
| `tooltip_passes` | Se, sen axuda propia, deixa responder aos seus antecesores. `False` na barra de desprazamento dunha lista. |
| `tooltip_at(x, y)` | A axuda emerxente nun punto das súas propias coordenadas: `tooltip`, se non se sobrescribe. |
| `tooltip_anchor()` | Onde está o teclado nel, para Shift+F11: o cursor de texto, se non a esquina. |

| Na aplicación | Que é |
|---|---|
| `tooltip_delay` | Milisegundos que o punteiro está parado antes de que se mostre a caixa. |
| `show_focus_tooltip()` | Mostra agora a axuda emerxente do teclado; `False` onde non hai ningunha. |

O widget `Tooltip` en si ten `text` (unha liña por cada `\n`) e `anchor`, a cela do punteiro. Colócase unha cela
por debaixo e á dereita da áncora, ou á súa esquerda ou por enriba onde pasaría do bordo, e axusta as liñas máis
anchas que a pantalla. A súa parte `::key` colorea as teclas nomeadas en `Markup`.

## Vexa tamén

- [`Tooltip` na referencia da biblioteca](../../../reference/navkit/tooltip.md#tooltip)
- [Toast](toast.md), unha caixa que desaparece por si soa
- [Widget](widget.md), onde se declara `tooltip`
