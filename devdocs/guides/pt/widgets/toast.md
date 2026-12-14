<!-- source: 4c2eabd8dc21 -->
# Toast

Um aviso passageiro: uma pequena caixa com moldura que diz que algo aconteceu (uma cópia em segundo plano terminou) e
some sozinha depois de alguns segundos ou com um clique. Ela nunca recebe o teclado e não espera resposta; para isso,
use um [Dialog](dialog.md).

![Um toast com o título Copy dizendo 12 files copied, no canto inferior direito da tela](../../en/widgets/shots/toast.svg)

## Na marcação

Um toast é criado quando algo acontece, então ele é exibido a partir de um tratador em vez de declarado. Ainda assim,
uma janela pode lhe dar um lugar próprio:

```nml
from navml.widgets.toast import Toast

#: A board with a toast pinned to its bottom right, shown while there is news.
Board:
    #: The last thing that happened; "" for nothing.
    property news: ""

    Toast:
        id: note
        visible: root.news != ""
        text: root.news
        title: "News"
        seconds: 0.0
        width: self.natural_width
        height: 3
        x: max(0, parent.width - self.width - 1)
        y: max(0, parent.height - 3)
```

`seconds: 0.0` mantém um toast declarado para sempre. Um que sumisse sozinho seria removido da árvore, e a marcação
não teria mais nada para mostrar da próxima vez.

## Em Python

<!-- shot: 44x8 -->
```python
from navkit.reactive import bind
from navml.widgets.toast import Toast


def example() -> Toast:
    toast = Toast("12 files copied", title="Copy", seconds=0.0)  # 0: stays up, for the picture
    toast.height = bind(lambda t: 3)            # bound: the root sizes what it holds unless told
    toast.width = bind(lambda t: t.natural_width)
    toast.x = bind(lambda t: max(0, t.parent.width - t.width - 1) if t.parent else 0)
    toast.y = bind(lambda t: max(0, t.parent.height - t.height) if t.parent else 0)
    return toast
```

Adicione-o ao widget sobre o qual ele aparece, normalmente a raiz: `app.root.add(toast)`. Sua altura e sua largura
são vinculadas, não atribuídas, senão o layout da raiz o deixa do tamanho da tela; vincule também `x` e `y` para
mantê-lo num canto ao redimensionar. Ele conta seus `seconds` a partir de quando é montado e se remove quando eles
passam ou quando é clicado; dê a `gone` um chamável para ser avisado, para fechar o espaço numa pilha deles:

```python
from navkit.reactive import bind
from navml.widgets.toast import Toast


def show(root, text):
    toast = Toast(text, title="Done")                # five seconds, then gone
    toast.height = bind(lambda t: 3)
    toast.width = bind(lambda t: t.natural_width)
    toast.x, toast.y = 1, 1
    toast.gone = lambda t: print("gone:", t.text)
    return root.add(toast)
```

`dismiss()` retira um de imediato.

## Propriedades

| Propriedade | Padrão | O que é |
|---|---|---|
| `text` | `""` | O que ele diz, numa linha. |
| `title` | `""` | Na borda de cima, como o título de uma janela. |
| `seconds` | `5.0` (`TOAST_SECONDS`) | Quanto tempo ele fica; `0.0` ou menos para até ser clicado. Um float: `seconds=0` é recusado. |
| `natural_width` | computado | A largura que ele gostaria de ter: o texto com um espaço e a moldura de cada lado, ou o espaço do título. |
| `gone` | `None` | Chamado com o toast depois que ele sumiu. |

Sua altura é de 3 linhas. Um clique esquerdo sobre ele o dispensa. Suas cores são as da regra `Toast` na folha de
estilos, as da dica nos temas do Navigator.

## Veja também

- [`Toast` na referência da biblioteca](../../../reference/navml/widgets/toast/toast.md#toast)
- [Tooltip](tooltip.md), a outra caixa que aparece e some sozinha
- [Dialog](dialog.md) para uma mensagem que espera uma resposta
