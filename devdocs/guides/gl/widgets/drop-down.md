<!-- source: ea6e78e6edaf -->
# DropDown

A caixa que un botón desprega sobre unha liña dunha caixa de diálogo: con marco, cunha sombra, posta sobre a caixa
de diálogo como modal, e retirada de novo con Esc, cunha escolla ou cun clic fóra dela. Non é un widget que se coloque,
senón a base que comparten as tres listas despregables da biblioteca -- [HistoryList](history-list.md) (unha lista),
o `Calendar` do [DateButton](date-button.md) (un mes) e o `TimePicker` do [TimeButton](time-button.md) (unha esfera
do reloxo) -- e a base dunha propia.

![Un campo de escolla coa súa lista de usuarios despregada sobre a caixa de diálogo](../../en/widgets/shots/drop-down.svg)

## En marcado

Unha lista despregable nunca se declara: declárase o botón que a desprega. Aquí o `▐↓▌` dun
[ChoiceField](choice-field.md) desprega unha `HistoryList` das súas `choices`:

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

## En Python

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

`dialog.owner.entry.drop()` despregaa desde o código, como fai unha tecla ou un clic na liña.

## Unha lista despregable propia

Mesture `DropDown` despois da vista que é, colóquea con `pin_rect` en coordenadas de pantalla e pásea ao `overlay`
da aplicación. `close()` retíraa:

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

## Propiedades

| Propiedade | Por defecto | Que é |
|---|---|---|
| `close_on_outside_click` | `True` | Se un clic fóra dela a pecha, como fai Esc. |
| `shadow` | `True` | Proxecta a sombra dunha xanela (un atributo de clase). |

É modal desde o principio: o teclado queda nela ata que se pecha.

## Teclas

| Tecla | Que fai |
|---|---|
| Esc | Pechala sen escoller nada |
| Enter, dobre clic | Escoller (o `choose()` propio da vista) |

As teclas propias da vista van primeiro: unha `HistoryList` móvese coas frechas e busca mentres escribe.

## Vexa tamén

- [`DropDown` na referencia da biblioteca](../../../reference/navml/widgets/dialog/drop_down/drop_down.md#dropdown)
- [HistoryList](history-list.md), [ChoiceField](choice-field.md), [DateButton](date-button.md),
  [TimeButton](time-button.md)
- [Caixas de diálogo e controis](../09-dialogs-and-controls.md)
