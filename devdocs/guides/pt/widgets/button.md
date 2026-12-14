<!-- source: c05477d6bb32 -->
# Button

Uma caixa pressionável com uma legenda centralizada e uma sombra de meio bloco: o `TButton` do Turbo Vision tal como o DOS Navigator o desenha. `►` e `◄` marcam o botão que Enter pressionaria. Pressionado, ele pede o seu `command` ou emite um clique.

![Uma caixa de diálogo com um botão Browse ao lado de um campo, acima de OK e Cancel](../../en/widgets/shots/button.svg)

## Na marcação

```nml
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.field import Field

#: Pick a directory to copy into.
TargetDialog(Dialog):
    modal_width: 50
    modal_height: 10
    title: "Copy"

    Field:
        id: target
        y: 2
        anchors:
            left: 2
            right: 2
        label_text: "~T~o"
        label_width: 4

    Button:
        id: browse
        x: 2
        y: 4
        width: 14
        height: 2
        text: "~B~rowse..."
        on_click: root.close("browse")
```

Um botão tem duas linhas de altura (a face e a sombra) e uma coluna a mais de largura que a face. `on_click:` é um tratador de uma linha; sem essa linha, um clique num filho com `id` chega à metade Python como `on_<id>_click`:

```python
from navkit.events import Event
from navml.widgets.dialog.dialog import Dialog


class TargetDialog(Dialog):
    async def on_browse_click(self, event: Event) -> bool:
        self.target.value = "/srv/backup/"
        return True
```

## Em Python

<!-- shot: 56x12 -->
```python
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.field import Field


def example() -> Dialog:
    dialog = Dialog(title="Copy", modal_width=50, modal_height=10)
    target = Field(parent=dialog, x=2, y=2, width=46, label_text="~T~o", label_width=4)
    target.value = "/srv/backup/"
    Button("~B~rowse...", parent=dialog, x=2, y=4, width=14, height=2)
    return dialog
```

Um botão que executa um comando em vez de emitir um clique o recebe como `command=`: uma classe ou instância de comando, pedida como uma tecla ou um item de menu a pediria.

## Propriedades

| Propriedade | Padrão | O que é |
|---|---|---|
| `text` | `""` | A legenda, com um trecho `~A~` marcando a letra que o pressiona. |
| `default` | `False` | Se Enter pressiona este botão de qualquer ponto da caixa de diálogo. Um por caixa de diálogo. |
| `command` | `None` | Uma classe ou instância de comando a pedir quando pressionado; `None` emite um clique em vez disso. |
| `flat` | `False` | Desenhado sem a sombra, a face preenchendo o retângulo: um pequeno botão de uma linha ao lado de uma linha de texto. |
| `down` | `False` | Se é desenhado pressionado: mantido sob o mouse ou sob Space. |

## Eventos e teclas

| Evento | Quando |
|---|---|
| `ClickEvent` (`on_click`) | Pressionado por Enter, Space, seu Alt+letra ou um clique, e sem `command` |

| Tecla | O que faz |
|---|---|
| Enter, Space | Pressiona o botão; Space clica quando é solta |
| Alt+letra | Leva o teclado ao botão e o pressiona, de qualquer ponto da caixa de diálogo |
| Left, Up, Right, Down | Leva o teclado ao botão vizinho da fileira |

Um clique acontece quando o botão do mouse é solto sobre ele. A dica de ferramenta do botão nomeia as teclas que o pressionam.

## Veja também

- [`Button` na referência da biblioteca](../../../reference/navml/widgets/dialog/button/button.md#button)
- [ButtonRow](button-row.md), [Dialog](dialog.md)
- [Caixas de diálogo e controles](../09-dialogs-and-controls.md), [Eventos, comandos e teclas](../05-events-commands-keys.md)
