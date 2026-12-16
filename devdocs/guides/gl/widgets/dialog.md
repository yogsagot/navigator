<!-- source: 1cf80c3f3072 -->
# Dialog

Unha caixa modal, centrada e con marco, cunha fila de botóns e unha resposta: o `TDialog` de Turbo Vision. Calquera
outro control deste mostrario adoita vivir nunha. Unha caixa de diálogo é un [Modal](modal.md) con botóns.

![Unha caixa de diálogo que pregunta se borrar un ficheiro, con Yes e No](../../en/widgets/shots/dialog.svg)

## En marcado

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

## Executalo e ler a resposta

`execute(app)` mostra a caixa de diálogo e responde cando se pecha. Un manexador nunca o agarda: inicia unha tarefa
que o fai, ou o bucle de fotogramas queda bloqueado.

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

O que responde depende da fila de botóns; OK responde o que devolva `accept()`:

```python
from typing import Any

from navml.widgets.dialog.dialog import Dialog


class RenameDialog(Dialog):
    def valid(self) -> bool:
        return bool(self.name.value.strip())    # False keeps the dialog open

    def accept(self) -> Any:
        return self.name.value.strip()          # what OK answers
```

## Propiedades

| Propiedade | Por defecto | Que é |
|---|---|---|
| `title` | `""` | O título no bordo superior. |
| `buttons` | `"ok-cancel"` | A fila: `ok`, `ok-cancel`, `ok-cancel-help`, `yes-no`, `yes-no-cancel` ou `none`. |
| `prompt` | `""` | Unha liña de texto enriba dos botóns. |
| `modal_width`, `modal_height` | `50`, `10` | O tamaño que pide; queda centrada. |
| `first_focus` | `None` | O control ao que vai primeiro o teclado. |
| `help_topic` | `""` | O que mostra F1 mentres o teclado está aquí dentro. |
| `closable` | `True` | Se se pinta a esquina `[■]` e se esta a pecha. |
| `close_on_outside_click` | `False` | Se un clic fóra a cancela, como fai Esc. |
| `buttons_row` | os seus propios | Os botóns propios da caixa de diálogo, os últimos na orde de tabulación; liste os seus propios con `buttons: "none"`. |

| Resposta | Fila |
|---|---|
| `accept()` / `None` | OK / Cancelar ou Esc |
| `True` / `False` / `None` | Si / Non / Cancelar ou Esc |

## Teclas

| Tecla | Que fai |
|---|---|
| Tab, Shift+Tab | O control seguinte ou o anterior; os botóns da caixa de diálogo van ao final |
| Alt+letra | O control cuxo rótulo marca esa letra con `~` |
| Enter | O botón predeterminado (OK, Si) |
| Esc | Cancelar: a caixa de diálogo responde `None` |

## Vexa tamén

- [`Dialog` na referencia da biblioteca](../../../reference/navml/widgets/dialog/dialog/dialog.md#dialog)
- [Modal](modal.md), [ButtonRow](button-row.md), [GroupBox](group-box.md)
- [Caixas de diálogo e controis](../09-dialogs-and-controls.md)
