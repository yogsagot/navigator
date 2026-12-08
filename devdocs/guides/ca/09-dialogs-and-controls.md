<!-- source: 6b5688c2e2ed -->
# Quadres de diàleg i controls

Un quadre de diàleg és un [`Dialog`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialog): una caixa modal
amb marc, centrada, amb una fila de botons i una resposta. Aquesta pàgina en construeix un, l'executa i llegeix què
respon.

## Un diàleg en marcatge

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

- `modal_width`/`modal_height` donen la mida de la caixa; la classe base la centra.
- Sense cap línia `buttons:`, el diàleg mostra OK i Cancel·la a la part inferior.
- Tab recorre els controls en l'ordre de l'arbre, amb els botons del diàleg mateix al final. Alt+lletra porta al
  control el títol del qual marca aquella lletra amb `~`.

## Controls

| Control | Què conté |
|---|---|
| [`StaticText`](../../reference/navml/widgets/dialog/static_text/static_text.md#statictext) | `text`, ajustat amb `wrap: True`; mai no rep el focus |
| [`Label`](../../reference/navml/widgets/dialog/label/label.md#label) | un títol la lletra `~X~` del qual dona el focus al seu `link` |
| [`InputLine`](../../reference/navml/widgets/dialog/input_line/input_line.md#inputline) | una línia de text, `value`; `password: True` mostra `*` |
| [`Field`](../../reference/navml/widgets/dialog/field/field.md#field) | un `Label`, un `InputLine` i un botó d'historial opcional en una fila; `value`, `label_text`, `label_width`, `history_id` |
| [`CheckBoxes`](../../reference/navml/widgets/dialog/check_boxes/check_boxes.md#checkboxes) | `items`; `value` és un conjunt de bits, el bit *i* per a l'element *i* |
| [`RadioButtons`](../../reference/navml/widgets/dialog/radio_buttons/radio_buttons.md#radiobuttons) | `items`; `value` és l'índex triat |
| [`Button`](../../reference/navml/widgets/dialog/button/button.md#button) | `text`, `default`, `command`; emet `ClickEvent` |
| [`ListViewer`](../../reference/navml/widgets/dialog/list_viewer/list_viewer.md#listviewer) | `items` i un `cursor` |

Els controls d'una fila (`Label`, `InputLine`, `Field`, `StaticText`) fan una fila d'alt per defecte; no hi escriviu
`height: 1`.

### Historial

`history_id` en un `Field` afegeix un botó `▐↓▌` que desplega les línies escrites abans en camps amb aquell id. OK
desa la línia; Cancel·la no. Els ids són cadenes simples compartides entre diàlegs:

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

Una llista fixa en lloc d'un historial: assigneu `choices` del camp des de Python
(`self.target.choices = ["/", "/tmp"]`).

## Botons

`buttons:` tria la fila que mostra el diàleg:

| `buttons` | Fila | Respostes |
|---|---|---|
| `"ok"` | OK | `accept()` |
| `"ok-cancel"` (per defecte) | OK, Cancel·la | `accept()`, `None` |
| `"ok-cancel-help"` | OK, Cancel·la, Ajuda | com a dalt |
| `"yes-no"` | Sí, No | `True`, `False`; Esc `None` |
| `"yes-no-cancel"` | Sí, No, Cancel·la | `True`, `False`, `None` |
| `"none"` | res | el que diguin els botons propis del diàleg |

Altres botons: escriviu `buttons: "none"`, poseu-hi els vostres en un
[`ButtonRow`](../../reference/navml/widgets/dialog/button_row/button_row.md#buttonrow) i enumereu-los a `buttons_row`,
perquè quedin els últims en l'ordre de tabulació.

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

- `default: True` és el botó que prem Enter sigui on sigui el focus.
- `command:` fa que el botó demani una ordre, com ho faria la seva tecla, en lloc d'emetre un clic.
- `prompt` és el missatge que hi ha damunt dels botons; només es mostra mentre no és buit.

## Executar un diàleg

[`Dialog.execute()`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogexecute) mostra el diàleg i en
retorna la resposta quan es tanca. **Un gestor l'engega i retorna; mai no l'espera amb `await`**, perquè el gestor
reté el bucle que hauria de pintar el diàleg. `execute()` llança una excepció si ho intenteu.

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

Un quadre de missatge no necessita cap document propi:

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

## Un diàleg construït en Python, executat sense pantalla

El mateix funciona sense cap marcatge. Els fills d'un diàleg conserven la geometria que se'ls dona:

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

## Validació

[`valid()`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogvalid) es consulta abans que OK tanqui el
diàleg. Retorneu False per mantenir-lo obert amb el que ha escrit l'usuari; expliqueu-ne el motiu vosaltres mateixos.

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

Preguntar abans d'un tancament (Esc, la icona de tancament, un clic a fora) és
[`must_ask()`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogmust_ask) i
[`ask_to_close()`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogask_to_close), la mateixa parella que té
una finestra (vegeu [Finestres i menús](10-windows-and-menus.md#preguntar-abans-de-tancar)).

Des de Python, [`close(result)`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogclose) tanca un diàleg amb
aquella resposta.

## Quatre regles

- **Un gestor engega un diàleg; no n'espera cap.** `self.spawn(self.work())`, i després `await dialog.execute()`
  dins de `work`.
- **La geometria d'un diàleg està vinculada.** Assigneu `modal_width`/`modal_height`, mai `width`/`height`: una mida
  literal se sobreescriu a pantalla completa quan es mostra el diàleg, i assignar sobre la vinculació de la classe
  base llança una excepció.
- **Els controls d'un diàleg derivat van després dels botons de la classe base a l'arbre.** `Dialog` mou els seus
  botons al final de l'ordre de tabulació; un diàleg amb botons propis els enumera a `buttons_row`.
- **Els efectes van a `mounted()`, no a `__init__`**, ja que un diàleg es treu quan es tanca i això els elimina.

## Disposicions

Una disposició (layout) col·loca els seus fills; aquests no porten `x`/`y`/`anchors`. Cada fill demana espai amb
indicacions d'estil: `basis` (cel·les), `grow` (part del que sobra, 1 per defecte).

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

`HorizontalLayout`, `VerticalLayout`, `GridLayout`, `DockLayout` i `StackLayout` són a `navml/widgets/layout/`.
