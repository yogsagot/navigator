<!-- source: 420e7b47ef62 -->
# StackLayout

Chaque enfant sur toute la surface, l'un par-dessus l'autre. L'ordre des enfants est l'ordre d'empilement : le premier
est dessiné en premier. Elle-même ne dessine rien. Montrez une couche à la fois en liant le `visible` des autres ; ici,
les boutons radio choisissent la liste que montre la pile.

![Une boîte de dialogue avec deux boutons radio au-dessus d'une liste : la pile montre la liste que choisit le premier bouton](../../en/widgets/shots/stack-layout.svg)

## En balisage

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.list_viewer import ListViewer
from navml.widgets.dialog.radio_buttons import RadioButtons
from navml.widgets.layout.stack_layout import StackLayout

#: One list or the other, in the same place.
ViewDialog(Dialog):
    modal_width: 40
    modal_height: 14
    title: "View"
    buttons: "ok"

    RadioButtons:
        id: view
        x: 2
        y: 2
        width: 36
        height: 1
        items: ["~F~olders", "F~i~les"]

    StackLayout:
        x: 2
        y: 4
        width: 36
        height: 5

        ListViewer:
            items: ["bin", "docs", "src"]
            visible: view.value == 0

        ListViewer:
            items: ["LICENSE", "Makefile", "README.md"]
            visible: view.value == 1
```

## En Python

`bind` est ce en quoi se compile une ligne de balisage telle que `visible: view.value == 0` :

<!-- shot: 46x16 -->
```python
from navkit.reactive import bind
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.list_viewer import ListViewer
from navml.widgets.dialog.radio_buttons import RadioButtons
from navml.widgets.layout.stack_layout import StackLayout


def example() -> Dialog:
    dialog = Dialog(title="View", buttons="ok", modal_width=40, modal_height=14)
    view = RadioButtons(parent=dialog, x=2, y=2, width=36, height=1, items=["~F~olders", "F~i~les"])
    stack = StackLayout(parent=dialog, x=2, y=4, width=36, height=5)
    folders = ListViewer(parent=stack, items=["bin", "docs", "src"])
    files = ListViewer(parent=stack, items=["LICENSE", "Makefile", "README.md"])
    folders.visible = bind(lambda w: view.value == 0)
    files.visible = bind(lambda w: view.value == 1)
    return dialog
```

Une couche cachée est exclue du dessin et de l'ordre de tabulation, si bien que le clavier n'atteint jamais que celle
qui est affichée.

## Propriétés

La disposition n'a pas de propriétés à elle, et les indications `basis` et `grow` de ses enfants sont ignorées : une
couche n'a pas de part à réclamer. Chaque enfant visible reçoit le rectangle entier de la disposition.

## Voir aussi

- [`StackLayout` dans la référence de la bibliothèque](../../../reference/navml/widgets/layout/stack_layout/stack_layout.md#stacklayout)
- [TabView](tab-view.md), qui montre une page à la fois derrière des onglets
- [DockLayout](dock-layout.md), [GridLayout](grid-layout.md), [HorizontalLayout](horizontal-layout.md)
- [Valeurs réactives](../04-reactive.md)
