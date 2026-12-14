<!-- source: 1cf80c3f3072 -->
# Dialog

Uma caixa modal, com moldura e centralizada, com uma fileira de botões e uma resposta: o `TDialog` do Turbo Vision.
Todos os outros controles desta vitrine costumam ficar dentro de uma. Um diálogo é um [Modal](modal.md) com botões.

![Uma caixa de diálogo perguntando se um arquivo deve ser excluído, com Yes e No](../../en/widgets/shots/dialog.svg)

## Na marcação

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

## Em Python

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

## Como executá-lo e ler a resposta

`execute(app)` mostra o diálogo e responde quando ele fecha. Um tratador nunca espera por ele com `await`: ele inicia
uma tarefa que espera, ou o loop de quadros trava.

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

O que ele responde depende da fileira de botões; OK responde o que `accept()` retornar:

```python
from typing import Any

from navml.widgets.dialog.dialog import Dialog


class RenameDialog(Dialog):
    def valid(self) -> bool:
        return bool(self.name.value.strip())    # False keeps the dialog open

    def accept(self) -> Any:
        return self.name.value.strip()          # what OK answers
```

## Propriedades

| Propriedade | Padrão | O que é |
|---|---|---|
| `title` | `""` | O título na borda de cima. |
| `buttons` | `"ok-cancel"` | A fileira: `ok`, `ok-cancel`, `ok-cancel-help`, `yes-no`, `yes-no-cancel` ou `none`. |
| `prompt` | `""` | Uma linha de texto acima dos botões. |
| `modal_width`, `modal_height` | `50`, `10` | O tamanho que ele pede; ele fica centralizado. |
| `first_focus` | `None` | O controle que recebe o teclado primeiro. |
| `help_topic` | `""` | O que F1 mostra enquanto o teclado está aqui dentro. |
| `closable` | `True` | Se o canto `[■]` é desenhado e fecha o diálogo. |
| `close_on_outside_click` | `False` | Se um clique fora dele o cancela, como Esc. |
| `buttons_row` | o seu próprio | Os botões do próprio diálogo, os últimos na ordem de tabulação; liste os seus com `buttons: "none"`. |

| Resposta | Fileira |
|---|---|
| `accept()` / `None` | OK / Cancel ou Esc |
| `True` / `False` / `None` | Yes / No / Cancel ou Esc |

## Teclas

| Tecla | O que faz |
|---|---|
| Tab, Shift+Tab | O controle seguinte ou anterior; os botões do diálogo vêm por último |
| Alt+letra | O controle cujo título marca essa letra com `~` |
| Enter | O botão padrão (OK, Yes) |
| Esc | Cancelar: o diálogo responde `None` |

## Veja também

- [`Dialog` na referência da biblioteca](../../../reference/navml/widgets/dialog/dialog/dialog.md#dialog)
- [Modal](modal.md), [ButtonRow](button-row.md), [GroupBox](group-box.md)
- [Caixas de diálogo e controles](../09-dialogs-and-controls.md)
