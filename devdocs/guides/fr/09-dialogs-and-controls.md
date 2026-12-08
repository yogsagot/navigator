<!-- source: 6b5688c2e2ed -->
# Boîtes de dialogue et contrôles

Une boîte de dialogue est un [`Dialog`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialog) : une boîte
modale encadrée et centrée, avec une rangée de boutons et une réponse. Cette page en construit une, l'exécute et lit
ce qu'elle répond.

## Une boîte de dialogue en balisage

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

- `modal_width`/`modal_height` dimensionnent la boîte ; la classe de base la centre.
- Sans ligne `buttons:`, la boîte de dialogue affiche OK et Annuler, en bas.
- Tab parcourt les contrôles dans l'ordre de l'arbre, les boutons de la boîte de dialogue en dernier. Alt+lettre
  atteint le contrôle dont la légende marque cette lettre avec `~`.

## Contrôles

| Contrôle | Ce qu'il contient |
|---|---|
| [`StaticText`](../../reference/navml/widgets/dialog/static_text/static_text.md#statictext) | `text`, renvoyé à la ligne avec `wrap: True` ; ne reçoit jamais le focus |
| [`Label`](../../reference/navml/widgets/dialog/label/label.md#label) | une légende dont la lettre `~X~` donne le focus à son `link` |
| [`InputLine`](../../reference/navml/widgets/dialog/input_line/input_line.md#inputline) | une ligne de texte, `value` ; `password: True` affiche des `*` |
| [`Field`](../../reference/navml/widgets/dialog/field/field.md#field) | un `Label`, une `InputLine` et un bouton d'historique facultatif sur une rangée ; `value`, `label_text`, `label_width`, `history_id` |
| [`CheckBoxes`](../../reference/navml/widgets/dialog/check_boxes/check_boxes.md#checkboxes) | `items` ; `value` est un ensemble de bits, le bit *i* pour l'élément *i* |
| [`RadioButtons`](../../reference/navml/widgets/dialog/radio_buttons/radio_buttons.md#radiobuttons) | `items` ; `value` est l'indice choisi |
| [`Button`](../../reference/navml/widgets/dialog/button/button.md#button) | `text`, `default`, `command` ; émet `ClickEvent` |
| [`ListViewer`](../../reference/navml/widgets/dialog/list_viewer/list_viewer.md#listviewer) | `items` et un `cursor` |

Les contrôles d'une seule rangée (`Label`, `InputLine`, `Field`, `StaticText`) ont par défaut une rangée de haut ;
n'écrivez pas `height: 1` sous eux.

### Historique

`history_id` sur un `Field` ajoute un bouton `▐↓▌` qui déroule les lignes tapées auparavant dans les champs de cet
identifiant. OK enregistre la ligne ; Annuler non. Les identifiants sont de simples chaînes, partagées entre les
boîtes de dialogue :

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

Une liste fixe au lieu d'un historique : affectez les `choices` du champ depuis Python
(`self.target.choices = ["/", "/tmp"]`).

## Boutons

`buttons:` choisit la rangée que la boîte de dialogue affiche :

| `buttons` | Rangée | Réponses |
|---|---|---|
| `"ok"` | OK | `accept()` |
| `"ok-cancel"` (par défaut) | OK, Annuler | `accept()`, `None` |
| `"ok-cancel-help"` | OK, Annuler, Aide | comme ci-dessus |
| `"yes-no"` | Oui, Non | `True`, `False` ; Esc `None` |
| `"yes-no-cancel"` | Oui, Non, Annuler | `True`, `False`, `None` |
| `"none"` | rien | ce que disent les propres boutons de la boîte de dialogue |

D'autres boutons : écrivez `buttons: "none"`, placez les vôtres dans une
[`ButtonRow`](../../reference/navml/widgets/dialog/button_row/button_row.md#buttonrow) et listez-les dans
`buttons_row`, pour qu'ils viennent en dernier dans l'ordre de tabulation.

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

- `default: True` désigne le bouton qu'Enter presse, où que soit le focus.
- `command:` fait demander au bouton une commande, comme le ferait sa touche, au lieu d'émettre un clic.
- `prompt` est le message au-dessus des boutons ; il ne s'affiche que tant qu'il n'est pas vide.

## Exécuter une boîte de dialogue

[`Dialog.execute()`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogexecute) affiche la boîte de dialogue
et renvoie sa réponse quand elle se ferme. **Un gestionnaire la lance et rend la main ; il ne l'attend jamais**, car
le gestionnaire retient la boucle qui dessinerait la boîte de dialogue. `execute()` lève une exception si vous essayez.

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

Une boîte de message n'a pas besoin d'un document à elle :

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

## Une boîte de dialogue construite en Python, exécutée sans écran

La même chose fonctionne sans aucun balisage. Les enfants d'une boîte de dialogue gardent la géométrie qu'on leur
donne :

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

## Validation

[`valid()`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogvalid) est interrogée avant que OK ne ferme la
boîte de dialogue. Renvoyez False pour la garder ouverte avec ce que l'utilisateur a tapé ; dites vous-même pourquoi.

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

Demander avant une fermeture (Esc, l'icône de fermeture, un clic à l'extérieur), c'est
[`must_ask()`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogmust_ask) et
[`ask_to_close()`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogask_to_close), la même paire que
celle d'une fenêtre (voir [Fenêtres et menus](10-windows-and-menus.md#demander-avant-de-fermer)).

Depuis Python, [`close(result)`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogclose) ferme une boîte de
dialogue avec cette réponse.

## Quatre règles

- **Un gestionnaire lance une boîte de dialogue ; il ne l'attend pas.** `self.spawn(self.work())`, puis
  `await dialog.execute()` dans `work`.
- **La géométrie d'une boîte de dialogue est liée.** Affectez `modal_width`/`modal_height`, jamais `width`/`height` :
  une taille littérale est remplacée par le plein écran quand la boîte de dialogue s'affiche, et affecter par-dessus
  la liaison de la classe de base lève une exception.
- **Les contrôles d'une boîte de dialogue dérivée viennent après les boutons de sa classe de base dans l'arbre.**
  `Dialog` déplace ses propres boutons à la fin de l'ordre de tabulation ; une boîte de dialogue avec ses propres
  boutons les liste dans `buttons_row`.
- **Les effets vont dans `mounted()`, pas dans `__init__`**, car une boîte de dialogue est retirée quand elle se
  ferme, ce qui les supprime.

## Dispositions

Une disposition place ses enfants ; ils ne prennent ni `x`/`y` ni `anchors`. Chaque enfant demande de la place avec
des indications de style : `basis` (en cellules), `grow` (part de ce qui reste, 1 par défaut).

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

`HorizontalLayout`, `VerticalLayout`, `GridLayout`, `DockLayout` et `StackLayout` se trouvent dans
`navml/widgets/layout/`.
