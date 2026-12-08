<!-- source: a4f4642c6a46 -->
# Le langage `.nml`

Un document `.nml` déclare une classe de widget : ses propriétés, ses enfants et leur placement, et des réactions
d'une ligne aux événements. Le build le transforme en Python (voir [Composants](08-components.md)). La syntaxe repose
sur l'indentation, comme celle de Kivy ; le modèle est celui de QML : un arbre de widgets dont les valeurs de
propriétés sont des expressions qui restent à jour.

## Un document complet

```nml
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.field import Field

#: Ask for a file's new name.
RenameDialog(Dialog):
    #: The name before the rename.
    property old_name: ""

    modal_width: 52
    modal_height: 10
    title: "Rename"

    Field:
        id: entry
        y: 2
        anchors:
            left: 2
            right: 14
        label_text: "~N~ew name"
        label_width: 10

    Button:
        id: browse
        y: 2
        width: 11
        height: 2
        anchors:
            right: 2
        text: "~B~rowse"

    CheckBoxes:
        id: options
        y: 4
        height: 1
        anchors:
            left: 2
            right: 2
        items: ["~K~eep the extension"]
        visible: "." in root.old_name
```

De haut en bas : les imports Python, un commentaire de documentation `#:`, le bloc racine qui nomme la classe et sa
base, une propriété déclarée, trois lignes qui affectent des propriétés que la base déclare, puis trois enfants,
chacun dans son propre bloc.

## Règles lexicales

- Les blocs sont formés par l'indentation, avec des espaces. Une tabulation est une erreur.
- Une ligne qui se termine par `:` sans rien après ouvre un bloc.
- Une ligne logique ne continue que tant qu'une parenthèse est ouverte, comme en Python.
- `#` ne commence un commentaire que s'il est suivi d'un espace, de la fin de la ligne ou de `:`, si bien que
  `#1e1e2e` dans un bloc `style:` est une couleur.
- Les lignes `#:` placées juste au-dessus d'une déclaration, d'une ligne de propriété ou d'un enfant en sont la
  documentation. Le générateur les recopie dans le Python qu'il écrit.

```nml
from navml.widgets.dialog.static_text import StaticText

Banner:
    # An ordinary comment: dropped.
    #: The text shown.  Kept: it documents the property.
    property message: ""

    StaticText:
        x: 1
        width: max(0, parent.width - 2)
        text: parent.message
        style:
            bg: #1e1e2e
```

## Imports et bloc racine

Un document nomme ses types avec des lignes Python ordinaires `from ... import ...`, recopiées telles quelles dans le
module généré. `import *` et `from __future__` sont refusés.

L'en-tête du bloc racine nomme la classe. `Name(Base):` dérive d'une classe importée ; un simple `Name:` dérive de
[`Widget`](../../reference/navkit/widget.md#widget).

```nml
from navml.widgets.window import Window

#: A window on the desktop.
NotesWindow(Window):
    title: "Notes"
```

- Le bloc racine ne prend pas d'`id` : il s'appelle `root` dans toutes les expressions.
- Écrivez un simple `Banner:`, jamais `Banner(Widget):` ; une base nommée doit être importée.
- Le type d'un enfant doit pouvoir être construit sans argument : un bloc enfant se compile en `Type(parent=self)`.

## Enfants et ids

Un en-tête commençant par une majuscule à l'intérieur d'un bloc est un widget enfant. Un `id` en fait un attribut de
la racine, accessible depuis toutes les expressions du document et depuis la moitié Python.

```nml
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label

Prompt:
    Label:
        x: 0
        width: 8
        text: "~Q~uery"
        link: query

    InputLine:
        id: query
        x: 9
        width: max(0, parent.width - 9)
```

- Un id est unique dans le document et ne doit pas masquer une propriété de la racine (`name` est `Widget.name`, il est
  donc refusé).
- En Python, l'enfant est `prompt.query`.

## Lignes de propriété

`name: expression` affecte une propriété. Une expression qui lit quoi que ce soit de réactif devient une **liaison** :
elle est réévaluée chaque fois que ce qu'elle a lu change.

```nml
from navml.widgets.dialog.static_text import StaticText

Status:
    property count: 0

    StaticText:
        id: line
        width: parent.width
        text: "Nothing" if root.count == 0 else str(root.count)
        visible: parent.height > 0
```

Les noms d'une expression se résolvent dans cet ordre :

| Nom | Signifie |
|---|---|
| `self` | le widget sur lequel se trouve la ligne |
| `parent` | le parent de ce widget |
| `root` | le composant que le document déclare |
| une propriété du widget lui-même (`width`, `text`) | cette propriété |
| un `id` | cet enfant de la racine |
| tout le reste | un nom global : un builtin ou un import |

Un nom seul désigne d'abord la propriété du widget lui-même : sous un `Label`, `text` est le libellé du label même
s'il existe un `id: text`. Écrivez `root.text` pour atteindre l'enfant.

Une ligne qui ne lit rien de réactif est une simple affectation (`width: 11`). Une ligne qui lit un module ou un objet
importé (`SETTINGS.interface.clock`) est liée, car cela peut changer.

## Affecté une fois : `name = expression`

`=` au lieu de `:` évalue l'expression une seule fois, pendant la construction du widget, et affecte le résultat.
Utilisez-le pour une propriété que le widget modifie lui-même plus tard (le chemin d'un panneau, le rectangle d'une
fenêtre), ce qu'une liaison interdirait.

```nml
from navml.widgets.window import Window

#: Opens at a fixed place; the user moves it afterwards.
ToolWindow(Window):
    x = 4
    y = 2
    width = 40
    height = 12
    title: "Tools"
```

Affecter une valeur par-dessus une liaison active lève une exception ; tout ce qui fait varier une propriété ne doit
donc pas la lier.

## Déclarations

Cinq lignes de directive déclarent des choses sur la classe de la racine. Ce sont toutes des lignes du bloc racine.

```nml
from navml.widgets.dialog.input_line import InputLine

Search:
    #: A new reactive property, with its default.
    property case_sensitive: False

    #: A property a stylesheet sets: its default, then the other values allowed.
    style_property icons: auto | none

    #: Another name for a child's property, read and written through.
    alias query: entry.value

    #: Override a plain class attribute the base already has.
    class default_height: 1

    #: An event class this component emits, created in the generated module.
    event Submitted

    InputLine:
        id: entry
        width: parent.width
```

- Les valeurs de `property` sont des expressions ; le type est déduit de la valeur par défaut.
- Les valeurs de `style_property` sont des valeurs de feuille de style, pas du Python : `auto | none`, `0`, `true`.
- Les cibles d'`alias` sont de la forme `id.attribute`, sur un seul niveau. Une liaison affectée à travers un alias est
  évaluée par rapport au widget qui déclare l'alias.
- `class` doit nommer un attribut que la base possède déjà, et sa valeur ne peut utiliser que les imports.
- `event Submitted` donne à la classe une entrée dans `emits` et un nom de gestionnaire, `on_submitted`. Un événement
  que la moitié Python émet est déclaré en Python, jamais aux deux endroits.

## Gestionnaires

`on_<event>: statement` sur un widget est un gestionnaire d'une ligne. Son unique argument est `event` ; il consomme
toujours l'événement. `await` est autorisé.

```nml
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog

AskDialog(Dialog):
    buttons: "none"
    event Picked

    Button:
        id: pick
        x: 2
        y: 2
        width: 11
        height: 2
        text: "~P~ick"
        on_click: await root.emit(Picked())

    Button:
        id: later
        x: 15
        y: 2
        width: 11
        height: 2
        text: "~L~ater"
        on_click: root.close("later")
```

- Une ligne ne peut gérer qu'un événement que la classe du widget émet (`Button` émet `ClickEvent`, d'où
  `on_click`).
- Tout ce qui dépasse une instruction est une méthode de la moitié Python, que la ligne appelle.
- Pour lancer une boîte de dialogue depuis un gestionnaire, confiez-la à `spawn` :
  `on_click: root.spawn(root.edit_link())`. N'attendez jamais (`await`) une boîte de dialogue dans un gestionnaire.

Chaque enfant doté d'un `id` reçoit aussi une méthode `on_<id>_<event>` pour chaque événement que sa classe émet.
Celle qui est générée ne fait rien ; redéfinissez-la dans la moitié Python :

```nml
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog

PathDialog(Dialog):
    Button:
        id: browse
        x: 2
        y: 2
        width: 11
        height: 2
        text: "~B~rowse"
```

```python
# path_dialog.py
from navkit.events import Event
from navml.widgets.dialog.dialog import Dialog


class PathDialog(Dialog):
    async def on_browse_click(self, event: Event) -> bool:
        self.spawn(self.browse())
        return True

    async def browse(self) -> None:
        ...
```

Une ligne `on_click:` explicite sur cet enfant remplace l'acheminement par `on_browse_click`.

## La forme d'enfant en ligne

L'en-tête d'un enfant peut porter ses propriétés sous forme d'arguments nommés. Chacun devient la ligne de propriété
qu'il représente, si bien que le résultat est le même qu'avec la forme en bloc. Un corps peut tout de même suivre.

```nml
from navml.commands import CloseWindow, ZoomWindow
from navml.widgets.menu.menu_item import MenuItem
from navml.widgets.menu.menu_line import MenuLine
from navml.widgets.menu.sub_menu import SubMenu
from navml.widgets.window import Window

ViewerWindow(Window):
    SubMenu: text='~V~iew', after='File'
        id: view_menu
        tooltip: "What the viewer shows"
        MenuItem: text='~Z~oom', command=ZoomWindow, key='Alt-Z'
        MenuLine:
        MenuItem: text='~C~lose', command=CloseWindow
            tooltip: "Close this window"
```

Ne sont pas permis dans l'en-tête : `id=`, `on_*=`, et les blocs (`style`, `keys`, `anchors`, `when`). Le bloc
racine n'a pas de forme en ligne.

## `style:`

Un bloc `style:` sur n'importe quel widget est un ensemble de déclarations de feuille de style pour ce seul widget.
Il est vérifié au build ; les `$variables` sont résolues à l'exécution du programme. Voir
[Feuilles de style](06-stylesheets.md).

```nml
from navml.widgets.dialog.static_text import StaticText

Footer:
    style:
        bg: $dialog-bg

    StaticText:
        width: parent.width
        text: "Ready"
        style:
            fg: yellow
            bold: true
```

## `keys:`

Sur la racine seulement : la table de touches du composant, de la spécification de touche à la commande.

```nml
from navml.commands import CloseWindow, ZoomWindow
from navml.widgets.window import Window

LogWindow(Window):
    keys:
        escape: CloseWindow
        f5: ZoomWindow
        ctrl+k z: ZoomWindow
```

`ctrl+k z` est un accord : deux touches l'une après l'autre. Voir
[Événements, commandes et touches](05-events-commands-keys.md).

## `commands:`

Sur la racine seulement : les commandes que ce composant gère, une instruction chacune. Les lignes `enabled:` et
`checked:` sous une commande disent quand elle peut s'exécuter et si un menu la coche.

```nml
from navml.commands import ZoomWindow
from navml.widgets.dialog.commands import Clear
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.window import Window

EditorWindow(Window):
    commands:
        ZoomWindow: root.toggle_zoom()
            checked: root.zoomed
        Clear: root.entry.value = ""
            enabled: root.entry.value != ""

    InputLine:
        id: entry
        x: 1
        y: 1
        width: max(0, parent.width - 2)
```

Chaque ligne se compile en la méthode à laquelle la commande est livrée (`on_zoom_window`, `on_clear`). Un
gestionnaire qui a besoin de plus d'une instruction, ou qui doit refuser la commande, reste en Python.

## `anchors:`

L'emplacement d'un widget, exprimé par ses bords. Le build les transforme en liaisons de `x`/`y`/`width`/`height`.

```nml
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.list_viewer import ListViewer
from navml.widgets.dialog.static_text import StaticText

Picker:
    StaticText:
        id: heading
        anchors:
            left: 1
            right: 1
            top: 0
        text: "Pick one"

    ListViewer:
        id: list
        anchors:
            left: 1
            right: 1
            below: heading + 1
            bottom: 3

    Button:
        id: ok
        width: 11
        height: 2
        anchors:
            center: horizontal
            bottom: 0
        text: "O~K~"
```

| Clé | Signifie |
|---|---|
| `left`, `top` | retrait depuis le bord de début du parent |
| `right`, `bottom` | retrait depuis le bord de fin du parent ; seul, le widget garde sa taille |
| `after: id + gap`, `below: id + gap` | à cette distance au-delà du bord de fin d'un frère |
| `before: id + gap`, `above: id + gap` | à cette distance en deçà du bord de début d'un frère |
| un début et une fin sur un même axe | étiré entre les deux |
| `fill: N` | les quatre retraits |
| `center: horizontal`, `vertical`, `both` | centré dans le parent |

Un côté ancré ne peut pas aussi être écrit comme ligne de propriété. Les enfants d'une disposition sont placés par la
disposition et ne prennent pas d'ancres.

## Blocs `when`

`when CONDITION:` contient des lignes de propriété (et au plus un bloc `anchors:`) qui remplacent celles du widget
tant que la condition est vraie. Chaque ligne qu'il remplace doit aussi être écrite en dehors de lui.

```nml
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.radio_buttons import RadioButtons

Choice:
    Label:
        x: 2
        y: 1
        width: 14
        when parent.width < 60:
            y: 2
        text: "~M~ode"
        link: mode

    RadioButtons:
        id: mode
        x: 18
        y: 1
        width: max(0, parent.width - 20)
        height: 1
        when parent.width < 60:
            x: 2
            y: 3
            width: max(0, parent.width - 4)
            height: 2
        items: ["~F~ast", "~S~afe"]
```

Avec plusieurs blocs `when`, le premier dont la condition est vraie l'emporte.

## Noms réservés

- `self`, `root`, `parent` et `event` ont un sens dans toute expression ; aucun id, aucune propriété ni aucun import
  ne peut les prendre.
- `when` est un mot-clé ; aucune propriété ni aucun id ne peut s'appeler ainsi.
- Tout ce que le générateur écrit pour lui-même commence par `_`, donc tout autre nom est libre.

## Les libellés sont traduits

Une chaîne littérale donnée à `text`, `title`, `label_text`, `items` ou `prompt` est traduite automatiquement et suit
un changement de langue. Les chaînes des autres propriétés (`key:`, `history_id:`) sont des noms et restent telles
qu'elles sont écrites. Voir [Traduction et texte de droite à gauche](13-i18n.md).
