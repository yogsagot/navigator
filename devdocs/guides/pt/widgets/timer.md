<!-- source: 2693d2f09389 -->
# Timer

Um widget invisível que dispara um `TimerEvent` a cada `interval` milissegundos, para aquilo em que ele está tratar como `on_timer`. Ele não desenha nada nem ocupa espaço: coloque-o numa árvore e ele marca o tempo enquanto estiver montado.

![Uma caixa de diálogo dizendo que fecha em 10 segundos, com o texto mantido atualizado por um timer](../../en/widgets/shots/timer.svg)

## Na marcação

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText
from navml.widgets.timer import Timer

#: Says it is closing, and counts down to it.
ClosingSoon(Dialog):
    modal_width: 36
    modal_height: 8
    title: "Update"
    buttons: "ok"

    #: Seconds before it goes.
    property left: 10

    StaticText:
        y: 2
        anchors:
            left: 2
            right: 2
        align: "center"
        text: "Closing in %d seconds" % root.left

    Timer:
        interval: 1000
        on_timer: root.left = max(0, root.left - 1)
```

O timer muda uma propriedade, e o texto vinculado a ela acompanha. Uma linha `on_timer:` na marcação é uma instrução executada a cada tique; para indicar um método em vez disso, dê ao timer um `id` e escreva `on_<id>_timer` na metade escrita à mão.

## Em Python

<!-- shot: 42x10 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText
from navml.widgets.timer import Timer


class ClosingSoon(Dialog):
    def __init__(self, seconds: int = 10, **kwargs):
        super().__init__(title="Update", buttons="ok", modal_width=36, modal_height=8, **kwargs)
        self.left = seconds
        self.line = StaticText(parent=self, x=2, y=2, width=32, align="center")
        self.timer = Timer(parent=self)
        self.show()

    def show(self) -> None:
        self.line.text = f"Closing in {self.left} seconds"

    async def on_timer(self, event) -> bool:
        self.left = max(0, self.left - 1)
        self.show()
        return True


def example() -> ClosingSoon:
    return ClosingSoon()
```

Um `TimerEvent` sobe a partir do timer como qualquer evento emitido, então o widget mais próximo com `on_timer` o recebe; devolva `True` para dizer que foi tratado. Um tique é entregue pela fila de eventos, então o tratador roda num lote como o de uma tecla, e o que ele muda é desenhado no quadro seguinte.

## Propriedades

| Propriedade | Padrão | O que é |
|---|---|---|
| `interval` | `1000` | Milissegundos entre eventos. `0` ou menos o para; uma mudança recomeça a contagem. |

| Evento | Tratador | Carrega |
|---|---|---|
| `TimerEvent` | `on_timer` | Nada. |

Ele só conta enquanto está montado: a partir de quando entra numa árvore viva, ou de quando a aplicação inicia, para uma árvore montada antes, até ser removido. Colocá-lo de volta inicia uma contagem nova. O relógio dele é o `call_every` da aplicação; use-o diretamente para uma repetição que não precisa de widget.

## Veja também

- [`Timer` na referência da biblioteca](../../../reference/navml/widgets/timer/timer.md#timer)
- [Spinner](spinner.md), que gira com o mesmo relógio
- [Eventos, comandos e teclas](../05-events-commands-keys.md) para como um evento emitido se propaga
