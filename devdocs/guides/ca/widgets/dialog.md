<!-- source: 1cf80c3f3072 -->
# Dialog

Una caixa modal, centrada i amb marc, amb una fila de botons i una resposta: el `TDialog` de Turbo Vision. Gairebé
tots els altres controls d'aquest aparador viuen en un. Un diàleg és un [Modal](modal.md) amb botons.

![Un diàleg que pregunta si cal esborrar un fitxer, amb Yes i No](../../en/widgets/shots/dialog.svg)

## En marcatge

```nml
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText

#: Ask before erasing a file.
EraseDialog(Dialog):
    modal_width: 44
    modal_height: 10
    title: "Erase"
    buttons: "yes-no"
    help_topic: "file-operations.md#erase"

    StaticText:
        x: 2
        y: 2
        anchors:
            right: 2
        text: "Erase readme.txt?"

    CheckBoxes:
        id: options
        x: 2
        y: 4
        height: 1
        anchors:
            right: 2
        items: ["~W~ipe the contents first"]
```

## En Python

<!-- shot: 50x12 -->
```python
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText


def example() -> Dialog:
    dialog = Dialog(title="Erase", buttons="yes-no", modal_width=44, modal_height=10)
    StaticText(parent=dialog, x=2, y=2, width=40, text="Erase readme.txt?")
    CheckBoxes(parent=dialog, x=2, y=4, width=40, height=1, items=["~W~ipe the contents first"])
    return dialog
```

## Executar-lo i llegir la resposta

`execute(app)` mostra el diàleg i respon quan es tanca. Un gestor no l'espera mai amb await: engega una tasca que ho
fa, o el bucle de fotogrames queda bloquejat.

```python
from navkit.widget import Widget
from navml.widgets.dialog.dialog import Dialog


class Files(Widget):
    async def on_erase(self, event) -> bool:
        self.spawn(self._erase())            # start it; do not await it here
        return True

    async def _erase(self) -> None:
        dialog = Dialog(title="Erase", prompt="Erase readme.txt?", buttons="yes-no")
        if await dialog.execute(self.application):
            ...                              # Yes
```

El que respon depèn de la fila de botons; OK respon el que retorni `accept()`:

```python
from typing import Any

from navml.widgets.dialog.dialog import Dialog


class RenameDialog(Dialog):
    def valid(self) -> bool:
        return bool(self.name.value.strip())    # False keeps the dialog open

    def accept(self) -> Any:
        return self.name.value.strip()          # what OK answers
```

## Propietats

| Propietat | Per defecte | Què és |
|---|---|---|
| `title` | `""` | El rètol de la vora superior. |
| `buttons` | `"ok-cancel"` | La fila: `ok`, `ok-cancel`, `ok-cancel-help`, `yes-no`, `yes-no-cancel` o `none`. |
| `prompt` | `""` | Una línia de text damunt dels botons. |
| `modal_width`, `modal_height` | `50`, `10` | La mida que demana; queda centrat. |
| `first_focus` | `None` | El control on va primer el teclat. |
| `help_topic` | `""` | El que mostra F1 mentre el teclat és aquí dins. |
| `closable` | `True` | Si es pinta la cantonada `[■]` i si el tanca. |
| `close_on_outside_click` | `False` | Si un clic fora el cancel·la, com fa Esc. |
| `buttons_row` | la seva pròpia | Els botons propis del diàleg, els últims en l'ordre de tabulació; per posar-hi els vostres, `buttons: "none"`. |

| Resposta | Fila |
|---|---|
| `accept()` / `None` | OK / Cancel·la o Esc |
| `True` / `False` / `None` | Sí / No / Cancel·la o Esc |

## Tecles

| Tecla | Què fa |
|---|---|
| Tab, Shift+Tab | El control següent o l'anterior; els botons del diàleg van al final |
| Alt+lletra | El control el rètol del qual marca aquesta lletra amb `~` |
| Enter | El botó per defecte (OK, Sí) |
| Esc | Cancel·la: el diàleg respon `None` |

## Vegeu també

- [`Dialog` a la referència de la biblioteca](../../../reference/navml/widgets/dialog/dialog/dialog.md#dialog)
- [Modal](modal.md), [ButtonRow](button-row.md), [GroupBox](group-box.md)
- [Quadres de diàleg i controls](../09-dialogs-and-controls.md)
