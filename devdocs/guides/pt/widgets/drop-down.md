<!-- source: ea6e78e6edaf -->
# DropDown

A caixa que um botão faz descer sobre uma linha de uma caixa de diálogo: com moldura, projetando uma sombra, posta
sobre a caixa de diálogo como um modal e retirada de novo por Esc, por uma escolha ou por um clique fora dela. Não é
um widget que você posiciona, mas a base que as três listas suspensas da biblioteca compartilham --
[HistoryList](history-list.md) (uma lista), o `Calendar` do [DateButton](date-button.md) (um mês) e o `TimePicker` do
[TimeButton](time-button.md) (um mostrador de relógio) -- e a base de uma sua.

![Um campo de escolha com a sua lista de usuários aberta sobre a caixa de diálogo](../../en/widgets/shots/drop-down.svg)

## Na marcação

Uma lista suspensa nunca é declarada: o botão que a abre é que é. Aqui o `▐↓▌` de um [ChoiceField](choice-field.md)
abre uma `HistoryList` das suas `choices`:

```nml
from navml.widgets.dialog.choice_field import ChoiceField
from navml.widgets.dialog.dialog import Dialog

#: Give a file to another user.
OwnerDialog(Dialog):
    modal_width: 40
    modal_height: 11
    title: "Owner"

    ChoiceField:
        id: owner
        y: 2
        anchors:
            left: 2
            right: 2
        label_text: "~O~wner"
        label_width: 8
        choices: ["root", "daemon", "www-data", "nobody", "backup"]
```

## Em Python

<!-- shot: 46x13 -->
```python
from navml.widgets.dialog.choice_field import ChoiceField
from navml.widgets.dialog.dialog import Dialog


def example() -> Dialog:
    dialog = Dialog(title="Owner", modal_width=40, modal_height=11)
    owner = ChoiceField(parent=dialog, x=2, y=2, width=36, label_text="~O~wner", label_width=8)
    owner.choices = ["root", "daemon", "www-data", "nobody", "backup"]
    owner.value = "www-data"
    dialog.owner = owner
    return dialog
```

`dialog.owner.entry.drop()` a abre a partir do código, como faz uma tecla ou um clique na linha.

## Uma lista suspensa sua

Misture `DropDown` depois da view que ela é, posicione-a com `pin_rect` em coordenadas de tela e entregue-a ao
`overlay` da aplicação. `close()` a retira:

```python
from navkit.widget import Widget
from navml.widgets.dialog.drop_down import DropDown
from navml.widgets.dialog.list_viewer import ListViewer


class ColourList(ListViewer, DropDown):
    """The sixteen colour names, dropped under a line; Enter puts one in it."""

    def __init__(self, line: Widget, **kwargs) -> None:
        super().__init__(**kwargs)
        self.line = line

    async def choose(self) -> bool:
        if self.selected is not None:
            self.line.value = self.selected
        self.close()
        return True


def drop_colours(line: Widget) -> None:
    box = ColourList(line, items=["black", "blue", "green", "cyan"])
    x, y = line.offset()
    box.pin_rect(x + line.x - 1, y + line.y + 1, line.width + 2, 6)
    line.application.overlay(box)
```

## Propriedades

| Propriedade | Padrão | O que é |
|---|---|---|
| `close_on_outside_click` | `True` | Se um clique fora dela a fecha, como Esc faz. |
| `shadow` | `True` | Projeta a sombra de uma janela (um atributo de classe). |

Ela é modal desde o início: o teclado fica nela até que se feche.

## Teclas

| Tecla | O que faz |
|---|---|
| Esc | Fecha-a, sem escolher nada |
| Enter, clique duplo | Escolhe (o `choose()` da própria view) |

As teclas da própria view vêm primeiro: uma `HistoryList` se move com as setas e busca enquanto você digita.

## Veja também

- [`DropDown` na referência da biblioteca](../../../reference/navml/widgets/dialog/drop_down/drop_down.md#dropdown)
- [HistoryList](history-list.md), [ChoiceField](choice-field.md), [DateButton](date-button.md),
  [TimeButton](time-button.md)
- [Caixas de diálogo e controles](../09-dialogs-and-controls.md)
