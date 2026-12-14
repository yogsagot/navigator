<!-- source: 2c764be8188a -->
# TabStrip

Une rangée d'onglets, un par document, chacun avec sa propre marque de fermeture : ce qu'une fenêtre d'éditeur
affiche au-dessus de son texte. Contrairement à un [TabView](tab-view.md), elle ne possède aucune page. Elle contient
des légendes et dit par des événements ce qu'a demandé la souris ; la fenêtre où elle se trouve change, ferme et
réordonne ses documents.

![Une fenêtre avec une rangée de trois onglets, le deuxième marqué non enregistré](../../en/widgets/shots/tab-strip.svg)

## En balisage

`items` est un tuple de `TabItem`, affecté depuis Python ; le balisage place la bande et traite ses événements.

```nml
from navml.widgets.tab_strip import TabStrip
from navml.widgets.window import Window

#: Several documents, a tab each.
DocumentsWindow(Window):
    title: "Documents"

    TabStrip:
        id: tabs
        x: 1
        y: 1
        height: 1
        anchors:
            right: 1
```

```python
# documents_window.py
from navml.widgets.tab_strip import TabClosing, TabItem, TabMoved, TabSelected
from navml.widgets.window import Window


class DocumentsWindow(Window):
    def show(self, names: list[str]) -> None:
        self.tabs.items = tuple(TabItem(name) for name in names)
        self.tabs.current = 0

    async def on_tabs_tab_selected(self, event: TabSelected) -> bool:
        self.tabs.current = event.index         # the strip only asks; the window decides
        return True

    async def on_tabs_tab_closing(self, event: TabClosing) -> bool:
        items = list(self.tabs.items)
        del items[event.index]
        self.tabs.items = tuple(items)          # a new tuple: a changed one would not count
        self.tabs.current = min(self.tabs.current, len(items) - 1)
        return True

    async def on_tabs_tab_moved(self, event: TabMoved) -> bool:
        items = list(self.tabs.items)
        items.insert(event.new, items.pop(event.old))
        self.tabs.items = tuple(items)
        self.tabs.current = event.new
        return True
```

## En Python

<!-- shot: 52x7 -->
```python
from navml.widgets.tab_strip import TabItem, TabStrip
from navml.widgets.window import Window


def example() -> Window:
    window = Window(x=1, y=0, width=50, height=6, title="Documents")
    strip = TabStrip(parent=window, x=1, y=1, width=48, height=1)
    strip.items = (
        TabItem("main.py"),
        TabItem("README.md", marked=True, tooltip="Not saved"),
        TabItem("setup.cfg"),
    )
    strip.current = 1
    return window
```

## Propriétés

| Propriété | Valeur par défaut | Ce que c'est |
|---|---|---|
| `items` | `()` | Les onglets, de gauche à droite, sous forme de `TabItem`. Remplacez le tuple pour la modifier. |
| `current` | `-1` | L'indice de l'onglet courant ; `-1` pour aucun. |
| `first` | `0` | Le premier onglet visible, pour une rangée trop longue pour sa largeur. |

Un `TabItem` est `caption`, `marked` (non enregistré : un `☼` devant le nom) et `tooltip`.

Parties : `::tab` (`:selected` sur l'onglet courant), `::close`, `::mark`, `::arrow`.

| Méthode | Ce qu'elle fait |
|---|---|
| `reveal(index)` | Fait défiler pour que l'onglet *index* soit visible |
| `scroll(delta)` | Déplace la rangée de *delta* onglets |
| `tab_at(x)` | L'onglet sous la colonne *x* |

## Événements

| Événement | Quand | Gestionnaire |
|---|---|---|
| `TabSelected(index)` | Un onglet est appuyé | `on_tab_selected` |
| `TabClosing(index)` | Son `×` est cliqué | `on_tab_closing` |
| `TabMoved(old, new)` | Un onglet tenu est glissé au-delà de la moitié d'un voisin | `on_tab_moved` |

Un clic droit ouvre un menu de *Fermer*, *Fermer tout* et *Fermer les autres*, qui demandent les commandes `CloseTab`,
`CloseAllTabs` et `CloseOtherTabs` (`navml.widgets.tab_strip.commands`) de la bande vers l'extérieur : c'est la
fenêtre qui les traite. La molette et les flèches font défiler une rangée trop longue pour la largeur.

## Voir aussi

- [`TabStrip` dans la référence de la bibliothèque](../../../reference/navml/widgets/tab_strip/tab_strip.md#tabstrip)
- [TabView](tab-view.md), [WindowStrip](window-strip.md), [Window](window.md)
- [Événements, commandes et touches](../05-events-commands-keys.md)
