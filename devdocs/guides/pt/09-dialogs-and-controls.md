<!-- source: 6b5688c2e2ed -->
# Caixas de diálogo e controles

Uma caixa de diálogo é um [`Dialog`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialog): uma caixa modal,
com moldura e centralizada, com uma fileira de botões e uma resposta. Esta página monta uma, executa-a e lê o que ela
responde.

## Um diálogo em marcação

```nml
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.field import Field
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.radio_buttons import RadioButtons

#: Find files by name.
FindDialog(Dialog):
    modal_width: 50
    modal_height: 13
    title: "Find files"
    help_topic: "find.md"

    Field:
        id: mask
        y: 2
        anchors:
            left: 2
            right: 2
        label_text: "~M~ask"
        label_width: 8
        history_id: "find_mask"

    CheckBoxes:
        id: options
        y: 4
        height: 2
        anchors:
            left: 2
            right: 2
        items: ["~C~ase sensitive", "~H~idden files"]

    Label:
        x: 2
        y: 7
        width: 12
        text: "~W~here"
        link: where

    RadioButtons:
        id: where
        x: 14
        y: 7
        height: 1
        anchors:
            right: 2
        items: ["~H~ere", "~E~verywhere"]
```

```python
# find_dialog.py
from typing import Any

from navml.widgets.dialog.dialog import Dialog


class FindDialog(Dialog):
    def accept(self) -> Any:
        """What OK answers: the mask, the two options and where to look."""
        return (
            self.mask.value,
            bool(self.options.value & 1),
            bool(self.options.value & 2),
            ("here", "everywhere")[self.where.value],
        )
```

- `modal_width`/`modal_height` dão o tamanho da caixa; a classe base a centraliza.
- Sem uma linha `buttons:`, o diálogo mostra OK e Cancelar, embaixo.
- Tab percorre os controles na ordem da árvore, com os botões do próprio diálogo por último. Alt+letra leva ao
  controle cuja legenda marca essa letra com `~`.

## Controles

| Controle | O que contém |
|---|---|
| [`StaticText`](../../reference/navml/widgets/dialog/static_text/static_text.md#statictext) | `text`, quebrado em linhas com `wrap: True`; nunca recebe o foco |
| [`Label`](../../reference/navml/widgets/dialog/label/label.md#label) | uma legenda cuja letra `~X~` dá o foco ao seu `link` |
| [`InputLine`](../../reference/navml/widgets/dialog/input_line/input_line.md#inputline) | uma linha de texto, `value`; `password: True` mostra `*` |
| [`Field`](../../reference/navml/widgets/dialog/field/field.md#field) | um `Label`, um `InputLine` e um botão de histórico opcional numa fileira; `value`, `label_text`, `label_width`, `history_id` |
| [`CheckBoxes`](../../reference/navml/widgets/dialog/check_boxes/check_boxes.md#checkboxes) | `items`; `value` é um conjunto de bits, o bit *i* para o item *i* |
| [`RadioButtons`](../../reference/navml/widgets/dialog/radio_buttons/radio_buttons.md#radiobuttons) | `items`; `value` é o índice escolhido |
| [`Button`](../../reference/navml/widgets/dialog/button/button.md#button) | `text`, `default`, `command`; emite `ClickEvent` |
| [`ListViewer`](../../reference/navml/widgets/dialog/list_viewer/list_viewer.md#listviewer) | `items` e um `cursor` |

Controles de uma linha (`Label`, `InputLine`, `Field`, `StaticText`) têm por padrão uma linha de altura; não escreva
`height: 1` neles.

### Histórico

`history_id` num `Field` acrescenta um botão `▐↓▌` que abre a lista das linhas digitadas antes em campos com esse id.
OK registra a linha; Cancelar não. Os ids são strings simples, compartilhadas entre diálogos:

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.field import Field

GotoDialog(Dialog):
    modal_width: 40
    modal_height: 8
    title: "Go to"

    Field:
        id: target
        y: 2
        anchors:
            left: 2
            right: 2
        label_text: "~D~irectory"
        label_width: 11
        history_id: "goto"
```

Uma lista fixa em vez de um histórico: defina o `choices` do campo pelo Python (`self.target.choices = ["/", "/tmp"]`).

## Botões

`buttons:` escolhe a fileira que o diálogo mostra:

| `buttons` | Fileira | Respostas |
|---|---|---|
| `"ok"` | OK | `accept()` |
| `"ok-cancel"` (padrão) | OK, Cancelar | `accept()`, `None` |
| `"ok-cancel-help"` | OK, Cancelar, Ajuda | como acima |
| `"yes-no"` | Sim, Não | `True`, `False`; Esc `None` |
| `"yes-no-cancel"` | Sim, Não, Cancelar | `True`, `False`, `None` |
| `"none"` | nada | o que os botões do próprio diálogo disserem |

Outros botões: escreva `buttons: "none"`, coloque os seus num
[`ButtonRow`](../../reference/navml/widgets/dialog/button_row/button_row.md#buttonrow) e liste-os em `buttons_row`, para
que fiquem por último na ordem de tabulação.

```nml
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.button_row import ButtonRow
from navml.widgets.dialog.commands import Help
from navml.widgets.dialog.dialog import Dialog

OverwriteQuery(Dialog):
    modal_width: 46
    modal_height: 8
    title: "File exists"
    prompt: "Overwrite the file?"
    buttons: "none"
    buttons_row: (overwrite, skip, cancel_all, helper)

    ButtonRow:
        anchors:
            left: 0
            right: 0
            bottom: 2

        Button:
            id: overwrite
            text: "~O~verwrite"
            default: True
            on_click: root.close("overwrite")

        Button:
            id: skip
            text: "~S~kip"
            on_click: root.close("skip")

        Button:
            id: cancel_all
            text: "Cancel"
            on_click: root.close(None)

        Button:
            id: helper
            text: "Help"
            command: Help
```

- `default: True` é o botão que Enter pressiona, onde quer que esteja o foco.
- `command:` faz o botão pedir um comando, como a tecla dele faria, em vez de emitir um clique.
- `prompt` é a mensagem acima dos botões; ela só aparece enquanto não está vazia.

## Executando um diálogo

[`Dialog.execute()`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogexecute) mostra o diálogo e devolve a
resposta dele quando ele fecha. **Um tratador o inicia e retorna; nunca o aguarda com `await`**, porque o tratador
segura o loop que desenharia o diálogo. `execute()` lança uma exceção se você tentar.

```python
from navkit.commands import Command
from navkit.widget import Widget


class FindFiles(Command):
    title = "Find"


class Browser(Widget):
    async def on_find_files(self, event: FindFiles) -> bool:
        self.spawn(self.find())          # start it; do not await it here
        return True

    async def find(self) -> None:
        from mypackage.find_dialog import FindDialog

        answer = await FindDialog().execute(self.application)
        if answer is None:               # Cancel, Esc or the close icon
            return
        mask, case, hidden, where = answer
        ...
```

Uma caixa de mensagem não precisa de um documento próprio:

```python
from navkit.i18n import tr
from navml.widgets import Dialog


async def confirm_delete(app, name: str) -> bool:
    answer = await Dialog(
        title=tr("Delete"),
        prompt=tr("Delete {name}?").format(name=name),
        buttons="yes-no",
    ).execute(app)
    return answer is True
```

## Um diálogo montado em Python, executado sem tela

O mesmo funciona sem marcação nenhuma. Os filhos de um diálogo mantêm a geometria que recebem:

<!-- test -->
```python
from navkit.application import Application
from navkit.events import KeyEvent
from navkit.widget import Widget
from navml.widgets import CheckBoxes, Dialog, Field
from navigator.testing import FakeTerminal, Until, run_app


class AskName(Dialog):
    def __init__(self, **kwargs) -> None:
        super().__init__(title="Name", modal_width=40, modal_height=9, **kwargs)
        self.name_field = Field(parent=self, x=2, y=2, width=36, label_text="~N~ame", label_width=6)
        self.upper = CheckBoxes(parent=self, x=2, y=4, width=36, height=1, items=["~U~pper case"])

    def accept(self):
        text = self.name_field.value
        return text.upper() if self.upper.value & 1 else text


answers = []


async def ask(app: Application) -> None:
    answers.append(await AskName().execute(app))


app = Application(Widget(), terminal=FakeTerminal(60, 16))
run_app(app, [
    lambda app: app.spawn(ask(app)),
    *[KeyEvent(key=c, char=c) for c in "ada"],
    KeyEvent(key="u", alt=True),        # Alt+U ticks "Upper case"
    KeyEvent(key="enter"),              # the default button: OK
    Until(lambda app: answers),
])
assert answers == ["ADA"]
```

## Validação

[`valid()`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogvalid) é consultado antes que OK feche o
diálogo. Devolva False para mantê-lo aberto com o que o usuário digitou; diga você mesmo o motivo.

```python
from typing import Any

from navml.widgets.dialog.dialog import Dialog


class PortDialog(Dialog):
    def valid(self) -> bool:
        text = self.port.value.strip()
        if text.isdigit() and 0 < int(text) < 65536:
            return True
        self.prompt = "A port is a number from 1 to 65535."
        self.port.entry.focus()
        return False

    def accept(self) -> Any:
        return int(self.port.value)
```

Perguntar antes de um descarte (Esc, o ícone de fechar, um clique fora) é o papel de
[`must_ask()`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogmust_ask) e
[`ask_to_close()`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogask_to_close), o mesmo par que uma janela
tem (veja [Janelas e menus](10-windows-and-menus.md#perguntar-antes-de-fechar)).

Pelo Python, [`close(result)`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogclose) fecha um diálogo
com essa resposta.

## Quatro regras

- **Um tratador inicia um diálogo; ele não espera por um.** `self.spawn(self.work())`, e então
  `await dialog.execute()` dentro de `work`.
- **A geometria de um diálogo é vinculada.** Defina `modal_width`/`modal_height`, nunca `width`/`height`: um tamanho
  literal é substituído pela tela inteira quando o diálogo é mostrado, e atribuir sobre o vínculo da classe base
  lança uma exceção.
- **Os controles de um diálogo derivado vêm depois dos botões da classe base na árvore.** `Dialog` move os próprios
  botões para o fim da ordem de tabulação; um diálogo com botões próprios os lista em `buttons_row`.
- **Efeitos vão em `mounted()`, não em `__init__`**, já que um diálogo é removido ao fechar, e isso os descarta.

## Layouts

Um layout posiciona os seus filhos; eles não recebem `x`/`y`/`anchors`. Cada filho pede espaço com dicas de estilo:
`basis` (células), `grow` (a parte do que sobra, 1 por padrão).

```nml
from navml.widgets.dialog.list_viewer import ListViewer
from navml.widgets.layout.horizontal_layout import HorizontalLayout

TwoLists(HorizontalLayout):
    spacing: 1

    ListViewer:
        id: left
        style:
            basis: 20
            grow: 0

    ListViewer:
        id: right
```

`HorizontalLayout`, `VerticalLayout`, `GridLayout`, `DockLayout` e `StackLayout` ficam em `navml/widgets/layout/`.
