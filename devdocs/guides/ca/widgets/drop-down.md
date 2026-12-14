<!-- source: ea6e78e6edaf -->
# DropDown

El quadre que un botó desplega sobre una línia d'un quadre de diàleg: amb marc, fent ombra, posat sobre el diàleg com
a modal, i retirat de nou amb Esc, amb una elecció o amb un clic fora d'ell. No és un giny que es col·loqui, sinó la
base que comparteixen les tres llistes desplegables de la biblioteca -- [HistoryList](history-list.md) (una llista),
el `Calendar` del [DateButton](date-button.md) (un mes) i el `TimePicker` del [TimeButton](time-button.md) (una
esfera de rellotge) -- i la base d'una de pròpia.

![Un camp d'elecció amb la seva llista d'usuaris desplegada sobre el quadre de diàleg](../../en/widgets/shots/drop-down.svg)

## En marcatge

Una llista desplegable no es declara mai: es declara el botó que la desplega. Aquí el `▐↓▌` d'un
[ChoiceField](choice-field.md) desplega una `HistoryList` de les seves `choices`:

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

`dialog.owner.entry.drop()` la desplega des del codi, com ho fa una tecla o un clic a la línia.

## Una llista desplegable pròpia

Barregeu `DropDown` després de la vista que és, col·loqueu-la amb `pin_rect` en coordenades de pantalla i passeu-la a
l'`overlay` de l'aplicació. `close()` la retira:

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

## Propietats

| Propietat | Per defecte | Què és |
|---|---|---|
| `close_on_outside_click` | `True` | Si un clic fora la tanca, com fa Esc. |
| `shadow` | `True` | Fa l'ombra d'una finestra (un atribut de classe). |

És modal des del principi: el teclat s'hi queda fins que es tanca.

## Tecles

| Tecla | Què fa |
|---|---|
| Esc | La tanca sense triar res |
| Enter, doble clic | Tria (el `choose()` de la mateixa vista) |

Les tecles pròpies de la vista van primer: una `HistoryList` es mou amb les fletxes i cerca a mesura que escriviu.

## Vegeu també

- [`DropDown` a la referència de la biblioteca](../../../reference/navml/widgets/dialog/drop_down/drop_down.md#dropdown)
- [HistoryList](history-list.md), [ChoiceField](choice-field.md), [DateButton](date-button.md),
  [TimeButton](time-button.md)
- [Quadres de diàleg i controls](../09-dialogs-and-controls.md)
