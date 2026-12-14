<!-- source: ea6e78e6edaf -->
# DropDown

El cuadro que un botón despliega sobre una línea de un cuadro de diálogo: con marco, proyectando una sombra, colocado
sobre el diálogo como modal, y retirado de nuevo con Esc, con una elección o con un clic fuera de él. No es un widget
que se coloque, sino la base que comparten las tres listas desplegables de la biblioteca --
[HistoryList](history-list.md) (una lista), el `Calendar` de [DateButton](date-button.md) (un mes) y el `TimePicker`
de [TimeButton](time-button.md) (una esfera de reloj) -- y la base de una propia.

![Un campo de elección con su lista de usuarios desplegada sobre el cuadro de diálogo](../../en/widgets/shots/drop-down.svg)

## En el marcado

Una lista desplegable nunca se declara: se declara el botón que la despliega. Aquí el `▐↓▌` de un
[ChoiceField](choice-field.md) despliega un `HistoryList` de sus `choices`:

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

`dialog.owner.entry.drop()` la despliega desde el código, como lo hace una tecla o un clic en la línea.

## Una lista desplegable propia

Se mezcla `DropDown` después de la vista que es, se coloca con `pin_rect` en coordenadas de pantalla y se entrega al
`overlay` de la aplicación. `close()` la retira:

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

| Propiedad | Predeterminado | Qué es |
|---|---|---|
| `close_on_outside_click` | `True` | Si un clic fuera la cierra, como hace Esc. |
| `shadow` | `True` | Proyecta la sombra de una ventana (un atributo de clase). |

Es modal desde el principio: el teclado se queda en ella hasta que se cierra.

## Teclas

| Tecla | Qué hace |
|---|---|
| Esc | La cierra sin elegir nada |
| Enter, doble clic | Elige (el `choose()` de la propia vista) |

Las teclas propias de la vista van primero: un `HistoryList` se mueve con las flechas y busca mientras se escribe.

## Véase también

- [`DropDown` en la referencia de la biblioteca](../../../reference/navml/widgets/dialog/drop_down/drop_down.md#dropdown)
- [HistoryList](history-list.md), [ChoiceField](choice-field.md), [DateButton](date-button.md),
  [TimeButton](time-button.md)
- [Cuadros de diálogo y controles](../09-dialogs-and-controls.md)
