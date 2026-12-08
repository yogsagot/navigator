<!-- source: 720aa5a61f92 -->
# Esdeveniments, ordres i tecles

L'entrada baixa fins al giny que té el focus; els esdeveniments propis d'un giny pugen des d'ell. Una ordre és un
esdeveniment que demana l'usuari, amb una tecla, un menú o un botó, sigui on sigui el teclat.

## Els esdeveniments i els seus gestors

Un [`Event`](../../reference/navkit/events.md#event) és una dataclass congelada. El nom del seu gestor es deriva del
nom de la classe: es treu `Event`, la resta es passa a snake_case i s'hi afegeix el prefix `on_`.

| Esdeveniment | Gestor |
|---|---|
| `KeyEvent` | `on_key` |
| `MouseClickEvent` | `on_mouse_click` |
| `DoubleClickEvent` | `on_double_click` |
| `PasteEvent` | `on_paste` |
| `ClickEvent` (un de propi) | `on_click` |
| `MakeDirectory` (una ordre) | `on_make_directory` |

Tot gestor és `async def` i retorna `True` quan s'ha ocupat de l'esdeveniment.

## Emetre els vostres propis esdeveniments

Declareu l'esdeveniment, afegiu-lo a `emits` del giny i emeteu-lo amb
[`emit()`](../../reference/navkit/widget.md#widgetemit). L'esdeveniment va al mateix giny, després a cada avantpassat
i després a l'aplicació, i s'atura al primer gestor que retorna `True`.

```python
from dataclasses import dataclass

from navkit.events import Event


@dataclass(frozen=True, slots=True)
class PickedEvent(Event):  # handled by on_picked
    name: str
```

<!-- test -->
```python
from navkit.application import Application
from navkit.events import Event, KeyEvent
from navkit.widget import Widget
from navigator.testing import FakeTerminal, run_app


class PickedEvent(Event):  # no fields, so no @dataclass needed
    pass


class Chooser(Widget):
    emits = (PickedEvent,)

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.can_focus = True

    async def on_key(self, event):
        if event.matches("enter"):
            await self.emit(PickedEvent())
            return True
        return False


class Window(Widget):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.picked = 0
        self.chooser = self.add(Chooser())

    async def on_picked(self, event):
        self.picked += 1
        return True


window = Window()
app = Application(window, terminal=FakeTerminal())
window.chooser.focus()
run_app(app, [KeyEvent("enter")])
assert window.picked == 1
```

El marcatge connecta l'esdeveniment d'un fill amb un mètode pel seu id: `on_<id>_<event>` (vegeu
[El llenguatge `.nml`](07-nml-syntax.md)).

## Ordres

Una [`Command`](../../reference/navkit/commands.md#command) és un esdeveniment amb un `title` per als menús i la barra
de tecles. S'emet des del giny que té el focus cap enfora, de manera que **l'executa el giny més proper que té el
gestor**, sigui qui sigui qui hagi vinculat la tecla.

```python
from dataclasses import dataclass

from navkit.commands import Command


class MakeDirectory(Command):
    title = "Make directory"
    key_title = "MkDir"  # shorter, for the key bar


@dataclass(frozen=True, slots=True)
class GoTo(Command):  # a command with fields is a dataclass
    title = "Go to"
    line: int = 0
```

## Taules de tecles

El `keys` d'un giny fa correspondre especificacions de tecla a ordres. Quan una tecla arriba a un giny del camí del
focus, es consulta la seva taula abans del seu `on_key`. Les taules es fusionen al llarg de la jerarquia de classes, i
guanya la vinculació de la subclasse.

<!-- test -->
```python
from navkit.application import Application
from navkit.commands import Command
from navkit.events import KeyEvent
from navkit.widget import Widget
from navigator.testing import FakeTerminal, run_app


class Save(Command):
    title = "Save"


class Editor(Widget):
    keys = {"ctrl+s": Save, "f2": Save}

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.can_focus = True
        self.saved = 0
        self.modified = False

    def refusal(self, command):
        if isinstance(command, Save) and not self.modified:
            return "Nothing to save"
        return ""

    async def on_save(self, command):
        self.saved += 1
        self.modified = False
        return True

    async def on_key(self, event):
        if event.is_printable:
            self.modified = True
            return True
        return False


editor = Editor()
app = Application(editor, terminal=FakeTerminal())
editor.focus()
run_app(app, [KeyEvent("f2"), KeyEvent("a", "a"), KeyEvent("s", ctrl=True)])
assert editor.saved == 1  # the first F2 found Save disabled, so the key fell through
assert not app.command_enabled(Save)
```

- **Les especificacions de tecla** van en minúscules, amb els modificadors en l'ordre `ctrl+alt+shift+super`; un espai
  és `space` i `+` és `plus`. Un acord són tecles separades per un espai: `"ctrl+k b"`. Una especificació que no pot
  correspondre a cap tecla es rebutja quan es crea la classe.
- **Una ordre que ningú no gestiona està inhabilitada**, i la tecla d'una ordre inhabilitada passa de llarg com si no
  estigués vinculada.
- **Decideix el gestor més proper.** Sobreescriviu
  [`refusal(command)`](../../reference/navkit/widget.md#widgetrefusal) per dir per què no (un element de menú o de la
  barra de tecles en gris ho mostra com a indicació emergent);
  [`enables()`](../../reference/navkit/widget.md#widgetenables) és `not refusal(...)`.
- [`checks(command)`](../../reference/navkit/widget.md#widgetchecks) retorna `True`/`False` per a un commutador, que un
  menú mostra amb una marca de selecció; `None` per a qualsevol altra cosa.
- Calculeu-los a partir d'estat reactiu: els menús i la barra de tecles els pregunten a cada fotograma.

En el marcatge la taula és un bloc `keys:` a l'arrel:

```nml
from navkit.widget import Widget
from navml.widgets.dialog.commands import Cancel, Default

Picker(Widget):
    keys:
        escape: Cancel
        enter: Default
```

## La taula de l'aplicació

`Application.keys` es consulta abans que cap giny, per a les tecles que han de funcionar a tot arreu, i **s'aparta
mentre hi ha un modal obert**. El mateix `on_key` de l'aplicació veu una tecla després d'aquesta taula i abans que els
ginys.

```python
from navkit.application import Application
from navkit.commands import Command


class Quit(Command):
    title = "Quit"


class MyApp(Application):
    keys = {"alt+x": Quit, "f10": OpenMenu}

    async def on_quit(self, command):
        self.exit()
        return True
```

## Executar una ordre des del codi

[`run_command(binding, start=None)`](../../reference/navkit/app/input.md#inputrun_command) demana una ordre com si
s'hagués premut la seva tecla; els elements de menú i els botons de la barra de tecles la criden.
[`command_enabled()`](../../reference/navkit/app/input.md#inputcommand_enabled) i
[`command_checked()`](../../reference/navkit/app/input.md#inputcommand_checked) responen el que un menú necessita
mostrar.

```python
async def on_mouse_click(self, event):
    if event.action == "press":
        await self.application.run_command(GoTo(line=1))
        return True
    return False
```

## La barra de tecles

La barra de tecles de Navigator es llegeix de les vinculacions:
[`app.bindings()`](../../reference/navkit/app/input.md#inputbindings) són totes les tecles que demanen una ordre des
d'on és ara el teclat, la més propera primer. [`key_label()`](../../reference/navkit/commands.md#key_label) escriu una
tecla per mostrar-la, i [`key_for()`](../../reference/navkit/commands.md#key_for) troba la tecla que executa una
ordre.

<!-- test -->
```python
from navkit.application import Application
from navkit.commands import Command, key_for, key_label
from navkit.widget import Widget


class View(Command):
    title = "View"


class Edit(Command):
    title = "Edit"


class Files(Widget):
    keys = {"f3": View, "f4": Edit}

    async def on_view(self, command):
        return True


files = Files()
app = Application(files)
files.can_focus = True
files.focus()
assert {key: type(command) for key, command in app.bindings().items()} == {"f3": View, "f4": Edit}
assert app.command_enabled(View) and not app.command_enabled(Edit)  # nobody handles Edit
assert key_label(key_for(app, View)) == "F3"
```

Així, una barra de tecles mostra *F3 View* sencer i *F4 Edit* en gris. Les tecles que un giny pren sense taula (l'Espai
d'una llista, les fletxes d'un mode) les ofereix a la barra de tecles
[`key_hints()`](../../reference/navkit/widget.md#widgetkey_hints) com a parelles `(label, caption)`. Tota indicació de
tecla pertany a la barra de tecles, mai al marc d'una finestra.
