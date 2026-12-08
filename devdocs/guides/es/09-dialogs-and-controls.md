<!-- source: 6b5688c2e2ed -->
# Cuadros de diálogo y controles

Un cuadro de diálogo es un [`Dialog`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialog): un cuadro modal con
marco, centrado, con una fila de botones y una respuesta. En esta página se construye uno, se ejecuta y se lee lo que
responde.

## Un cuadro de diálogo en marcado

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

- `modal_width`/`modal_height` dan el tamaño del cuadro; la clase base lo centra.
- Sin una línea `buttons:`, el diálogo muestra Aceptar y Cancelar, abajo.
- Tab recorre los controles en el orden del árbol, con los botones propios del diálogo al final. Alt+letra lleva al
  control cuyo texto marca esa letra con `~`.

## Controles

| Control | Qué contiene |
|---|---|
| [`StaticText`](../../reference/navml/widgets/dialog/static_text/static_text.md#statictext) | `text`, ajustado al ancho con `wrap: True`; nunca recibe el foco |
| [`Label`](../../reference/navml/widgets/dialog/label/label.md#label) | un rótulo cuya letra `~X~` da el foco a su `link` |
| [`InputLine`](../../reference/navml/widgets/dialog/input_line/input_line.md#inputline) | una línea de texto, `value`; `password: True` muestra `*` |
| [`Field`](../../reference/navml/widgets/dialog/field/field.md#field) | un `Label`, un `InputLine` y un botón de historial opcional en una fila; `value`, `label_text`, `label_width`, `history_id` |
| [`CheckBoxes`](../../reference/navml/widgets/dialog/check_boxes/check_boxes.md#checkboxes) | `items`; `value` es un conjunto de bits, el bit *i* para el elemento *i* |
| [`RadioButtons`](../../reference/navml/widgets/dialog/radio_buttons/radio_buttons.md#radiobuttons) | `items`; `value` es el índice elegido |
| [`Button`](../../reference/navml/widgets/dialog/button/button.md#button) | `text`, `default`, `command`; emite `ClickEvent` |
| [`ListViewer`](../../reference/navml/widgets/dialog/list_viewer/list_viewer.md#listviewer) | `items` y un `cursor` |

Los controles de una fila (`Label`, `InputLine`, `Field`, `StaticText`) tienen por defecto una fila de alto; no escriba
`height: 1` en ellos.

### Historial

`history_id` en un `Field` añade un botón `▐↓▌` que despliega las líneas escritas antes en campos con ese id. Aceptar
guarda la línea; Cancelar no. Los ids son cadenas simples, compartidas entre cuadros de diálogo:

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

Una lista fija en lugar de un historial: asigne `choices` al campo desde Python (`self.target.choices = ["/", "/tmp"]`).

## Botones

`buttons:` elige la fila que muestra el cuadro de diálogo:

| `buttons` | Fila | Respuestas |
|---|---|---|
| `"ok"` | Aceptar | `accept()` |
| `"ok-cancel"` (por defecto) | Aceptar, Cancelar | `accept()`, `None` |
| `"ok-cancel-help"` | Aceptar, Cancelar, Ayuda | como arriba |
| `"yes-no"` | Sí, No | `True`, `False`; Esc `None` |
| `"yes-no-cancel"` | Sí, No, Cancelar | `True`, `False`, `None` |
| `"none"` | nada | lo que digan los botones propios del diálogo |

Otros botones: escriba `buttons: "none"`, ponga los suyos en un
[`ButtonRow`](../../reference/navml/widgets/dialog/button_row/button_row.md#buttonrow) y enumérelos en `buttons_row`,
para que queden al final del orden de tabulación.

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

- `default: True` es el botón que pulsa Enter, esté donde esté el foco.
- `command:` hace que el botón pida un comando, como lo haría su tecla, en lugar de emitir un clic.
- `prompt` es el mensaje sobre los botones; solo se muestra mientras no está vacío.

## Ejecutar un cuadro de diálogo

[`Dialog.execute()`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogexecute) muestra el diálogo y devuelve
su respuesta cuando se cierra. **Un manejador lo inicia y retorna; nunca lo espera con await**, porque el manejador
retiene el bucle que pintaría el diálogo. `execute()` lanza una excepción si se intenta.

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

Un cuadro de mensaje no necesita un documento propio:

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

## Un cuadro de diálogo construido en Python, ejecutado sin pantalla

Lo mismo funciona sin nada de marcado. Los hijos de un cuadro de diálogo conservan la geometría que se les da:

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

A [`valid()`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogvalid) se le pregunta antes de que Aceptar
cierre el diálogo. Devuelva False para mantenerlo abierto con lo que el usuario escribió; explique usted mismo el
motivo.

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

Preguntar antes de un descarte (Esc, el icono de cierre, un clic fuera) corresponde a
[`must_ask()`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogmust_ask) y
[`ask_to_close()`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogask_to_close), el mismo par que tiene una
ventana (véase [Ventanas y menús](10-windows-and-menus.md#preguntar-antes-de-cerrar)).

Desde Python, [`close(result)`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogclose) cierra un cuadro de
diálogo con esa respuesta.

## Cuatro reglas

- **Un manejador inicia un cuadro de diálogo; no lo espera.** `self.spawn(self.work())`, y después
  `await dialog.execute()` dentro de `work`.
- **La geometría de un cuadro de diálogo está enlazada.** Asigne `modal_width`/`modal_height`, nunca `width`/`height`:
  un tamaño literal se sobrescribe con la pantalla completa cuando se muestra el diálogo, y asignar sobre el enlace de
  la clase base lanza una excepción.
- **Los controles de un diálogo derivado van después de los botones de su base en el árbol.** `Dialog` mueve sus
  propios botones al final del orden de tabulación; un diálogo con botones propios los enumera en `buttons_row`.
- **Los efectos van en `mounted()`, no en `__init__`**, ya que un cuadro de diálogo se retira al cerrarse y eso los
  elimina.

## Disposiciones

Una disposición (layout) coloca a sus hijos; estos no llevan `x`/`y`/`anchors`. Cada hijo pide espacio con indicaciones
de estilo: `basis` (celdas), `grow` (parte de lo que sobra, 1 por defecto).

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

`HorizontalLayout`, `VerticalLayout`, `GridLayout`, `DockLayout` y `StackLayout` están en `navml/widgets/layout/`.
