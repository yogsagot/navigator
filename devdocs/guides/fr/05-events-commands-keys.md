<!-- source: 720aa5a61f92 -->
# Événements, commandes et touches

Les entrées descendent jusqu'au widget qui a le focus ; les événements propres d'un widget remontent à partir de
lui. Une commande est un événement que l'utilisateur demande, par une touche, un menu ou un bouton, où que se trouve
le clavier.

## Les événements et leurs gestionnaires

Un [`Event`](../../reference/navkit/events.md#event) est une dataclass gelée. Le nom de son gestionnaire est dérivé du
nom de la classe : on retire `Event`, on met le reste en snake_case et on ajoute le préfixe `on_`.

| Événement | Gestionnaire |
|---|---|
| `KeyEvent` | `on_key` |
| `MouseClickEvent` | `on_mouse_click` |
| `DoubleClickEvent` | `on_double_click` |
| `PasteEvent` | `on_paste` |
| `ClickEvent` (le vôtre) | `on_click` |
| `MakeDirectory` (une commande) | `on_make_directory` |

Tout gestionnaire est `async def` et renvoie `True` lorsqu'il a traité l'événement.

## Émettre vos propres événements

Déclarez l'événement, ajoutez-le aux `emits` du widget et émettez-le avec
[`emit()`](../../reference/navkit/widget.md#widgetemit). L'événement va au widget lui-même, puis à chacun de ses
ancêtres, puis à l'application, et s'arrête au premier gestionnaire qui renvoie `True`.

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

Le balisage relie l'événement d'un enfant à une méthode par son id : `on_<id>_<event>` (voir
[Le langage `.nml`](07-nml-syntax.md)).

## Commandes

Une [`Command`](../../reference/navkit/commands.md#command) est un événement doté d'un `title` pour les menus et la
barre des touches. Elle est émise à partir du widget qui a le focus vers l'extérieur, si bien que **c'est le widget le
plus proche ayant le gestionnaire qui l'exécute**, quel que soit celui qui a lié la touche.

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

## Tables de touches

Les `keys` d'un widget associent des spécifications de touches à des commandes. Lorsqu'une touche atteint un widget
situé sur le chemin du focus, sa table est consultée avant son `on_key`. Les tables se fusionnent le long de la
hiérarchie des classes, la liaison d'une sous-classe l'emportant.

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

- **Les spécifications de touches** sont en minuscules, les modificateurs dans l'ordre `ctrl+alt+shift+super` ;
  l'espace s'écrit `space`, `+` s'écrit `plus`. Un accord est une suite de touches séparées par un blanc :
  `"ctrl+k b"`. Une spécification qui ne peut correspondre à aucune touche est refusée dès la création de la classe.
- **Une commande que personne ne gère est désactivée**, et la touche d'une commande désactivée passe à la suite comme
  si elle n'était pas liée.
- **C'est le gestionnaire le plus proche qui décide.** Redéfinissez
  [`refusal(command)`](../../reference/navkit/widget.md#widgetrefusal) pour dire pourquoi elle est refusée (une entrée
  de menu ou de la barre des touches grisée l'affiche en infobulle) ;
  [`enables()`](../../reference/navkit/widget.md#widgetenables) vaut `not refusal(...)`.
- [`checks(command)`](../../reference/navkit/widget.md#widgetchecks) renvoie `True`/`False` pour une bascule, qu'un
  menu affiche par une coche ; `None` pour tout le reste.
- Calculez-les à partir de l'état réactif : les menus et la barre des touches les interrogent à chaque trame.

Dans le balisage, la table est un bloc `keys:` sur la racine :

```nml
from navkit.widget import Widget
from navml.widgets.dialog.commands import Cancel, Default

Picker(Widget):
    keys:
        escape: Cancel
        enter: Default
```

## La table de l'application

`Application.keys` est consultée avant tout widget, pour les touches qui doivent fonctionner partout, et **s'efface
tant qu'une fenêtre modale est ouverte**. Le propre `on_key` de l'application voit une touche après cette table et
avant les widgets.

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

## Exécuter une commande depuis le code

[`run_command(binding, start=None)`](../../reference/navkit/app/input.md#inputrun_command) demande une commande comme
si sa touche avait été pressée ; les entrées de menu et les boutons de la barre des touches l'appellent.
[`command_enabled()`](../../reference/navkit/app/input.md#inputcommand_enabled) et
[`command_checked()`](../../reference/navkit/app/input.md#inputcommand_checked) répondent à ce qu'un menu doit
afficher.

```python
async def on_mouse_click(self, event):
    if event.action == "press":
        await self.application.run_command(GoTo(line=1))
        return True
    return False
```

## La barre des touches

La barre des touches de Navigator se lit dans les liaisons :
[`app.bindings()`](../../reference/navkit/app/input.md#inputbindings) donne toutes les touches qui demandent une
commande depuis l'endroit où se trouve le clavier, de la plus proche à la plus lointaine.
[`key_label()`](../../reference/navkit/commands.md#key_label) écrit une touche pour l'affichage, et
[`key_for()`](../../reference/navkit/commands.md#key_for) trouve la touche qui exécute une commande.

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

Ainsi une barre des touches affiche *F3 View* normalement et *F4 Edit* grisé. Les touches qu'un widget prend sans
table (l'espace d'une liste, les flèches d'un mode) sont proposées à la barre des touches par
[`key_hints()`](../../reference/navkit/widget.md#widgetkey_hints) sous forme de paires `(label, caption)`. Toute
indication de touche a sa place sur la barre des touches, jamais dans le cadre d'une fenêtre.
