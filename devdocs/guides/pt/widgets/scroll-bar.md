<!-- source: ced21dbcbf18 -->
# ScrollBar

Uma barra com uma seta em cada ponta e um marcador que mostra onde uma vista está dentro de algo mais longo que ela:
o `TScrollBar` do Turbo Vision. É um recurso para o mouse e nunca recebe o teclado; as teclas ficam com a vista ao
lado dela. Um [ListViewer](list-viewer.md) já tem uma; esta página é para uma vista sua.

![Uma barra de rolagem vertical e uma horizontal numa caixa de diálogo](../../en/widgets/shots/scroll-bar.svg)

## Na marcação

**Uma barra de rolagem emite em vez de se mover sozinha.** Um clique, um arrasto ou a roda do mouse levantam um
`ScrollEvent` com o valor pedido; o dono decide, e move a barra (e sua vista) definindo `value`:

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

Um `value` vinculado (`value: parent.top`) é o formato comum: o tratador move aquilo a que ele está vinculado.

## Em Python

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

`await bar.scroll_to(value)` pede o mesmo pelo código: emite, e não move nada.

## Propriedades

| Propriedade | Padrão | O que é |
|---|---|---|
| `orientation` | `"vertical"` | `vertical` ou `horizontal`. |
| `value` | `0` | Onde a vista começa, de 0 a `maximum`. |
| `maximum` | `0` | O maior `value`. Zero: nada a rolar, uma trilha cheia e nenhum marcador. |
| `page` | `1` | Quanto um clique na trilha move, e o comprimento com que o marcador é desenhado. |
| `step` | `1` | Quanto um clique numa seta move. |

| Propriedade de estilo | Padrão | O que é |
|---|---|---|
| `chars` | os do terminal | De quais caracteres as setas, a trilha e o marcador são desenhados. |

Suas partes são `arrow` e `thumb`, para uma folha de estilos colori-las de forma diferente da trilha.

## Eventos e o mouse

| Evento | Leva | Quando |
|---|---|---|
| `ScrollEvent` (`on_scroll`) | `value`: aonde o usuário pediu para ir | Um clique, um arrasto do marcador, a roda do mouse |

- Pressionar uma seta avança `step`, a trilha, `page`, e ambos se repetem enquanto o botão é mantido sobre a parte
  pressionada.
- Pressionar o marcador o arrasta: a barra fica com o mouse até ele ser solto.
- A roda move três passos por clique.

## Veja também

- [`ScrollBar` na referência da biblioteca](../../../reference/navml/widgets/dialog/scroll_bar/scroll_bar.md#scrollbar)
- [ListViewer](list-viewer.md), [TreeView](tree-view.md)
- [Eventos, comandos e teclas](../05-events-commands-keys.md)
