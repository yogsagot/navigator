<!-- source: 6b5688c2e2ed -->
# Caixas de diálogo e controis

Unha caixa de diálogo é un [`Dialog`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialog): unha caixa modal,
con marco e centrada, cunha fila de botóns e unha resposta. Esta páxina constrúe unha, execútaa e le o que responde.

## Unha caixa de diálogo en marcado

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

- `modal_width`/`modal_height` dan o tamaño da caixa; a clase base céntraa.
- Sen liña `buttons:`, a caixa de diálogo mostra *Aceptar* e *Cancelar* na parte inferior.
- Tab percorre os controis na orde da árbore, cos botóns propios da caixa de diálogo ao final. Alt+letra leva ao
  control cuxo texto marca esa letra con `~`.

## Controis

| Control | Que contén |
|---|---|
| [`StaticText`](../../reference/navml/widgets/dialog/static_text/static_text.md#statictext) | `text`, axustado con `wrap: True`; nunca recibe o foco |
| [`Label`](../../reference/navml/widgets/dialog/label/label.md#label) | un texto cuxa letra `~X~` pon o foco no seu `link` |
| [`InputLine`](../../reference/navml/widgets/dialog/input_line/input_line.md#inputline) | unha liña de texto, `value`; `password: True` mostra `*` |
| [`Field`](../../reference/navml/widgets/dialog/field/field.md#field) | un `Label`, un `InputLine` e un botón de historial opcional nunha fila; `value`, `label_text`, `label_width`, `history_id` |
| [`CheckBoxes`](../../reference/navml/widgets/dialog/check_boxes/check_boxes.md#checkboxes) | `items`; `value` é un conxunto de bits, o bit *i* para o elemento *i* |
| [`RadioButtons`](../../reference/navml/widgets/dialog/radio_buttons/radio_buttons.md#radiobuttons) | `items`; `value` é o índice escollido |
| [`Button`](../../reference/navml/widgets/dialog/button/button.md#button) | `text`, `default`, `command`; emite `ClickEvent` |
| [`ListViewer`](../../reference/navml/widgets/dialog/list_viewer/list_viewer.md#listviewer) | `items` e un `cursor` |

Os controis dunha fila (`Label`, `InputLine`, `Field`, `StaticText`) teñen unha fila de alto por defecto; non escriba
`height: 1` neles.

### Historial

`history_id` nun `Field` engade un botón `▐↓▌` que desprega as liñas escritas antes en campos con ese id. *Aceptar*
garda a liña; *Cancelar* non. Os ids son cadeas simples compartidas entre caixas de diálogo:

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

Unha lista fixa en vez dun historial: asigne `choices` ao campo desde Python (`self.target.choices = ["/", "/tmp"]`).

## Botóns

`buttons:` escolle a fila que mostra a caixa de diálogo:

| `buttons` | Fila | Respostas |
|---|---|---|
| `"ok"` | Aceptar | `accept()` |
| `"ok-cancel"` (por defecto) | Aceptar, Cancelar | `accept()`, `None` |
| `"ok-cancel-help"` | Aceptar, Cancelar, Axuda | como arriba |
| `"yes-no"` | Si, Non | `True`, `False`; Esc `None` |
| `"yes-no-cancel"` | Si, Non, Cancelar | `True`, `False`, `None` |
| `"none"` | nada | o que digan os botóns propios da caixa de diálogo |

Outros botóns: escriba `buttons: "none"`, poña os seus nun
[`ButtonRow`](../../reference/navml/widgets/dialog/button_row/button_row.md#buttonrow) e enuméreos en `buttons_row`,
para que queden ao final da orde de tabulación.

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

- `default: True` é o botón que preme Enter estea onde estea o foco.
- `command:` fai que o botón pida unha orde, como faría a súa tecla, en vez de emitir un clic.
- `prompt` é a mensaxe sobre os botóns; só se mostra mentres non está baleira.

## Executar unha caixa de diálogo

[`Dialog.execute()`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogexecute) mostra a caixa de diálogo e
devolve a súa resposta cando se pecha. **Un manexador iníciaa e retorna; nunca a agarda con `await`**, porque o
manexador retén o bucle que pintaría a caixa de diálogo. `execute()` lanza unha excepción se o intenta.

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

Unha caixa de mensaxe non precisa documento propio:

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

## Unha caixa de diálogo construída en Python, executada sen pantalla

O mesmo funciona sen ningún marcado. Os fillos dunha caixa de diálogo conservan a xeometría que se lles dá:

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

## Validación

[`valid()`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogvalid) consúltase antes de que *Aceptar* peche
a caixa de diálogo. Devolva False para mantela aberta co que escribiu o usuario; explique vostede mesmo o motivo.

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

Preguntar antes dun peche (Esc, a icona de pechar, un clic fóra) é cousa de
[`must_ask()`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogmust_ask) e
[`ask_to_close()`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogask_to_close), o mesmo par que ten unha
xanela (véxase [Xanelas e menús](10-windows-and-menus.md#preguntar-antes-de-pechar)).

Desde Python, [`close(result)`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogclose) pecha unha caixa de
diálogo con esa resposta.

## Catro regras

- **Un manexador inicia unha caixa de diálogo; non a agarda.** `self.spawn(self.work())`, e despois
  `await dialog.execute()` dentro de `work`.
- **A xeometría dunha caixa de diálogo está vinculada.** Asigne `modal_width`/`modal_height`, nunca `width`/`height`:
  un tamaño literal sobrescríbese con pantalla completa cando se mostra a caixa de diálogo, e asignar sobre a
  vinculación da clase base lanza unha excepción.
- **Os controis dunha caixa de diálogo derivada van despois dos botóns da súa base na árbore.** `Dialog` move os seus
  propios botóns ao final da orde de tabulación; unha caixa de diálogo con botóns propios enuméraos en `buttons_row`.
- **Os efectos van en `mounted()`, non en `__init__`**, porque unha caixa de diálogo elimínase ao pecharse e iso
  descártaos.

## Disposicións

Unha disposición (layout) coloca os seus fillos; estes non levan `x`/`y`/`anchors`. Cada fillo pide espazo con
indicacións de estilo: `basis` (celas), `grow` (parte do que sobra, 1 por defecto).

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

`HorizontalLayout`, `VerticalLayout`, `GridLayout`, `DockLayout` e `StackLayout` están en `navml/widgets/layout/`.
