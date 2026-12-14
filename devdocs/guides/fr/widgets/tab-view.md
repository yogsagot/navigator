<!-- source: 3fe14bd186e9 -->
# TabView

Des pages derrière une rangée d'onglets, une seule page affichée à la fois : une boîte de dialogue qui contient
plusieurs groupes de réglages. Chaque enfant est une page, et son onglet porte comme légende le `title` de la page. Une
`TabPage` est la page qui n'est rien de plus : un conteneur titré dont les contrôles gardent les id de la boîte de
dialogue.

![Une boîte de dialogue à trois onglets, sa page General affichée](../../en/widgets/shots/tab-view.svg)

## En balisage

```nml
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.field import Field
from navml.widgets.dialog.tab_page import TabPage
from navml.widgets.dialog.tab_view import TabView

#: Options, a page to a group.
OptionsDialog(Dialog):
    modal_width: 50
    modal_height: 13
    title: "Options"

    TabView:
        id: tabs
        y: 1
        height: 8
        anchors:
            left: 0
            right: 0
        tooltips: ["How it starts", "What it shows", "Where files go"]

        TabPage:
            id: general
            title: "General"

            CheckBoxes:
                id: startup
                x: 2
                y: 2
                height: 2
                anchors:
                    right: 2
                items: ["~R~estore the desktop", "~S~how the clock"]

        TabPage:
            id: display
            title: "Display"

        TabPage:
            id: paths
            title: "Paths"

            Field:
                id: temp
                x: 2
                y: 2
                anchors:
                    right: 2
                label_text: "~T~emporary"
                label_width: 11
```

La première ligne d'une page est la ligne de base des onglets : disposez ses contrôles à partir de `y: 1` ou plus bas,
comme dans une boîte de dialogue dont la première ligne est son cadre. Chaque id appartient à la boîte de dialogue,
quelle que soit la page où il se trouve (`dialog.temp.value`).

## En Python

<!-- shot: 56x16 -->
```python
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.tab_page import TabPage
from navml.widgets.dialog.tab_view import TabView


def example() -> Dialog:
    dialog = Dialog(title="Options", modal_width=50, modal_height=13)
    tabs = TabView(parent=dialog, x=0, y=1, width=50, height=8)
    general = TabPage(parent=tabs, title="General")
    CheckBoxes(parent=general, x=2, y=2, width=44, height=2,
               items=["~R~estore the desktop", "~S~how the clock"], value=0b10)
    TabPage(parent=tabs, title="Display")
    TabPage(parent=tabs, title="Paths")
    return dialog
```

N'importe quel widget peut être une page : un composant à part entière doté d'une propriété `title` convient aussi
bien qu'une `TabPage`. Changez de page avec `tabs.select(index)`, jamais en affectant `current` : `select` masque
aussi les autres et déplace le clavier.

## Propriétés

| Propriété | Valeur par défaut | Ce que c'est |
|---|---|---|
| `current` | `0` | L'indice de la page affichée. Changez-le avec `select()`. |
| `side` | `"top"` | `top` : des onglets encadrés au-dessus de la page ; `left` : une colonne d'onglets à côté ; `simple` : de simples légendes au-dessus d'un trait. |
| `tooltips` | `[]` | L'infobulle de chaque onglet, en correspondance avec les pages. |
| `joins_frame` | `False` | Si les extrémités de la bande reposent sur le cadre du parent, qu'elles rejoignent en T. |
| `TabPage.title` | `""` | La légende sur l'onglet de la page. |

Propriétés de style : `border` (`single`) pour les onglets et la ligne de base ; parties `::tab`, `::selected`,
`::arrow` et `::current`.

| Méthode | Ce qu'elle fait |
|---|---|
| `select(index)` | Afficher la page *index* seule et lui donner le clavier |
| `pages` | Les pages, dans l'ordre des onglets |
| `page_of(widget)` | La page sur laquelle se trouve un widget |

## Touches

| Touche | Ce qu'elle fait |
|---|---|
| Ctrl+PgDn, Ctrl+PgUp | La page suivante ou précédente, depuis n'importe où sur une page (aussi Ctrl+Tab, Ctrl+Shift+Tab) |
| PgDn, PgUp | De même, sauf si le contrôle qui a le clavier les prend |
| Left, Right, Home, End | Avec le clavier sur la bande : un autre onglet |
| Tab | De la bande vers la page, là où le clavier se trouvait en dernier |

La bande vient en dernier dans l'ordre de tabulation de la boîte de dialogue, après ses boutons. Un clic sur un onglet
le sélectionne ; les onglets qui ne tiennent pas défilent entre `←` et `→`.

## Voir aussi

- [`TabView` dans la référence de la bibliothèque](../../../reference/navml/widgets/dialog/tab_view/tab_view.md#tabview)
- [`TabPage` dans la référence de la bibliothèque](../../../reference/navml/widgets/dialog/tab_page/tab_page.md#tabpage)
- [TabStrip](tab-strip.md), [Dialog](dialog.md), [StackLayout](stack-layout.md)
