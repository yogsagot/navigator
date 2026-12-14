<!-- source: 712ab3f62a2c -->
# HistoryList

La liste des lignes saisies auparavant, déroulée par-dessus une ligne de saisie par le bouton `▐↓▌` à côté d'elle :
les `THistory` et `THistoryWindow` de Turbo Vision. Vous placez le bouton, un `History` ; la liste, une
`HistoryList`, est ce qu'il ouvre. Tous les boutons qui nomment le même `history_id` partagent une seule liste,
conservée dans la base de données d'une session à l'autre.

![Une boîte de dialogue « Find » avec son historique déroulé par-dessus la ligne, le curseur sur la deuxième entrée](../../en/widgets/shots/history-list.svg)

## En balisage

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.history import History
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label

#: Ask what to look for, offering what was looked for before.
FindDialog(Dialog):
    modal_width: 44
    modal_height: 12
    title: "Find"

    Label:
        x: 2
        y: 2
        width: 20
        text: "~T~ext to find"
        link: text

    InputLine:
        id: text
        x: 3
        y: 3
        anchors:
            right: 6

    History:
        link: text
        history_id: "find"
        y: 3
        width: 3
        anchors:
            right: 3
```

Le bouton vient juste après sa ligne et nomme la ligne par `link`. Un [Field](field.md) réunit une légende, une ligne
et ce bouton : `history_id: "find"` sur un champ suffit.

## En Python

<!-- shot: 48x14 -->
```python
from navml.history import HISTORY
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.history import History
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label


def example() -> Dialog:
    for earlier in ("TODO", "def render", "class Widget", "import asyncio"):
        HISTORY.add("find", earlier)          # newest first: "import asyncio" on top
    dialog = Dialog(title="Find", modal_width=44, modal_height=12)
    text = InputLine(parent=dialog, x=3, y=3, width=35, value="on_key")
    Label(parent=dialog, x=2, y=2, width=20, text="~T~ext to find", link=text)
    History(parent=dialog, x=38, y=3, width=3, link=text, history_id="find")
    return dialog
```

`HISTORY` est le stockage qu'utilisent tous les boutons : `add(id, text)` met une ligne en tête (une liste en garde
vingt, la plus récente d'abord), `entries(id)` en relit une, `remove` et `clear` oublient. La liste de l'image a été
déroulée par `History.open()`, comme le fait Down dans la ligne. Elle a d'abord enregistré le propre `on_key` de la
ligne, si bien que la liste s'ouvre sur la deuxième entrée, la précédente.

Il n'y a rien d'autre à faire pour mémoriser ce qui est saisi : valider la boîte de dialogue enregistre chaque ligne
dotée d'un historique, et l'annuler n'enregistre rien. Appelez `button.record()` pour le faire vous-même.

### Une liste fixe à la place

Un bouton à qui l'on donne `choices` déroule celles-ci à la place d'un historique : une liste que fournit le
programme, comme les utilisateurs à qui un fichier peut être donné. Il n'enregistre rien, s'ouvre sur l'entrée que
la ligne contient déjà, et la saisie y fait une recherche.

```python
from navml.widgets.dialog.history import History
from navml.widgets.dialog.input_line import InputLine

owner = InputLine(x=3, y=3, width=20, value="root")
users = History(x=23, y=3, width=3, link=owner, choices=["root", "daemon", "www-data", "nobody"])
```

## Propriétés

`History`, le bouton :

| Propriété | Valeur par défaut | Ce que c'est |
|---|---|---|
| `link` | `None` | L'[InputLine](input-line.md) dont il mémorise et remplace le texte. |
| `history_id` | `""` | Quelle liste ; tous les boutons qui nomment le même id la partagent. |
| `choices` | `[]` | Une liste fixe à dérouler à la place de l'historique, quand elle n'est pas vide. |

`store` est le `HistoryStore` qu'il lit, `HISTORY` à moins qu'un programme n'en fournisse un autre. La `HistoryList`
qu'il déroule est un [ListViewer](list-viewer.md) plus large que la ligne d'une colonne de chaque côté et haut de huit
lignes, rogné à la boîte de dialogue.

## Événements et touches

| Touche | Ce qu'elle fait |
|---|---|
| Down dans la ligne, ou un clic sur `▐↓▌` | Enregistre la ligne et déroule la liste |
| Enter, un double clic | Met l'entrée dans la ligne, entièrement sélectionnée, pour que la saisie la remplace |
| Esc | Ferme la liste ; la ligne reste telle qu'elle était |
| Del | Oublie l'entrée sous le curseur (un historique seulement) |
| Saisie | Cherche dans une liste `choices` : la première entrée qui commence ainsi |

## Voir aussi

- [`History` et `HistoryList` dans la référence de la bibliothèque](../../../reference/navml/widgets/dialog/history/history.md#history)
- [Field](field.md), [InputLine](input-line.md), [ListViewer](list-viewer.md)
- [La base de données](../12-database.md)
