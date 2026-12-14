<!-- source: a743ccc0260b -->
# Modal

Uma caixa fixa, centralizada e com moldura que retém toda a entrada até fechar: a moldura, o título e o ícone de fechar que todo [Dialog](dialog.md) tem, sem os botões e a resposta. Use-a para uma caixa que mostra algo e é retirada pelo código, como um "aguarde"; use um `Dialog` para tudo o que pergunta.

![Uma caixa modal dizendo que está lendo um diretório](../../en/widgets/shots/modal.svg)

## Na marcação

```nml
from navml.widgets.dialog.modal import Modal
from navml.widgets.dialog.static_text import StaticText

#: Shown while a long read runs; taken down by code.
WaitBox(Modal):
    modal_width: 40
    modal_height: 6
    title: "Please wait"
    closable: False

    StaticText:
        x: 2
        y: 2
        anchors:
            right: 2
        text: "Reading /usr/share..."
```

O tamanho é vinculado a `modal_width` e `modal_height`, e a caixa é centralizada: defina esses, nunca `width` e `height`, senão a caixa é esticada para a tela inteira quando é mostrada.

## Em Python

<!-- shot: 50x10 -->
```python
from navml.widgets.dialog.modal import Modal
from navml.widgets.dialog.static_text import StaticText


def example() -> Modal:
    box = Modal(title="Please wait", modal_width=40, modal_height=6, closable=False)
    StaticText(parent=box, x=2, y=2, width=36, text="Reading /usr/share...")
    return box
```

Um modal não tem `execute()`: mostre-o com o `overlay()` da aplicação e retire-o com `close()`. Teclas e cliques fora dele não alcançam nada enquanto ele está aberto, e o foco volta para onde estava quando ele fecha.

```python
from navkit.widget import Widget
from navml.widgets.dialog.modal import Modal


class Reader(Widget):
    async def on_read(self, event) -> bool:
        self.wait = self.application.overlay(Modal(title="Please wait", modal_width=40, modal_height=6))
        self.spawn(self._read())
        return True

    async def _read(self) -> None:
        ...                      # the long work, on a thread
        self.wait.close()        # take the box down
```

## Propriedades

| Propriedade | Padrão | O que é |
|---|---|---|
| `title` | `""` | Centralizado na borda de cima, com um espaço de cada lado. |
| `modal_width`, `modal_height` | `50`, `10` | O tamanho que ele pede; ele é centralizado. |
| `closable` | `True` | Se o canto `[■]` é desenhado e um clique nele fecha a caixa. |
| `first_focus` | `None` | O controle a que o teclado vai primeiro, ou o primeiro na ordem de tabulação. |
| `help_topic` | `""` | O que F1 mostra enquanto o teclado está aqui dentro. |

Propriedades de estilo: `border` (`double` por padrão) e as partes `::title` e `::icon`. Um modal projeta uma sombra.

## Teclas

| Tecla | O que faz |
|---|---|
| Alt+letra | Ativa o controle cuja legenda marca essa letra com `~` |

Tab e Esc são de um [Dialog](dialog.md); um modal sozinho os deixa para os seus controles.

## Veja também

- [`Modal` na referência da biblioteca](../../../reference/navml/widgets/dialog/modal/modal.md#modal)
- [Dialog](dialog.md), [Window](window.md)
- [Caixas de diálogo e controles](../09-dialogs-and-controls.md)
