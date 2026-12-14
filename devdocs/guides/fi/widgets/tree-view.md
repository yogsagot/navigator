<!-- source: e94529c5565f -->
# TreeView

Nimettyjen solmujen puu, jonka haarat aukeavat ja sulkeutuvat: DOS Navigatorin `TTreeView`. Se on
[ListViewer](list-viewer.md), jonka rivit ovat näkyvät solmut, joten sillä on luettelon kehys, kohdistin,
vierityspalkki ja hiiren rulla; solmut ovat tavallisia `TreeNode`-olioita, eivät koskaan widgetejä, ja haara voi
lukea lapsensa, kun se avataan ensimmäisen kerran.

![Projektin hakemistojen puu, jossa ”widgets” on auki ja kohdistin on kohdassa ”dialog”](../../en/widgets/shots/tree-view.svg)

## Merkintäkielellä

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.tree_view import TreeView

#: Pick a directory of a project.
FolderDialog(Dialog):
    modal_width: 36
    modal_height: 15
    title: "Choose folder"

    TreeView:
        id: tree
        framed: False
        x: 2
        y: 2
        height: 9
        anchors:
            right: 2
```

Itse puu annetaan Pythonista: `root` tarkoittaa merkinnässä dokumentin juurta, joten rivi ei voi nimetä ominaisuutta.
Anna se käsin kirjoitetussa puoliskossa `super().__init__()`-kutsun jälkeen tai siellä, mistä valintaikkuna avataan
(`dialog.tree.root = TreeNode(...)`). Enter solmun kohdalla lähettää `ChosenEvent`-tapahtuman, joka saapuu
Python-puoliskoon nimellä `on_tree_chosen`:

```python
from navml.widgets.dialog.tree_view import ChosenEvent


class FolderDialog:  # the hand-written half of the document above
    async def on_tree_chosen(self, event: ChosenEvent) -> bool:
        self.close("/".join(event.node.names()))
        return True
```

## Pythonilla

<!-- shot: 40x17 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.tree_view import TreeNode, TreeView


def example() -> Dialog:
    dialog = Dialog(title="Choose folder", modal_width=36, modal_height=15)
    tree = TreeView(parent=dialog, x=2, y=2, width=32, height=9, framed=False)
    dialog_node = TreeNode("dialog", [TreeNode("button"), TreeNode("list_viewer"), TreeNode("tree_view")])
    tree.root = TreeNode("navml", [
        TreeNode("locales"),
        TreeNode("models"),
        TreeNode("widgets", [dialog_node, TreeNode("layout"), TreeNode("menu")]),
        TreeNode("tests"),
    ], expanded=True)
    tree.select(dialog_node)
    tree.focus()
    return dialog
```

`select(node)` avaa jokaisen solmun yläpuolisen haaran ja vie kohdistimen solmuun; `selected_node` on kohdistimen
alla oleva solmu. Haara näyttää `[+]` suljettuna ja `[-]` avattuna.

### Lapsien lukeminen pyydettäessä

Solmu, jolle on annettu lastensa sijaan `loader`, lukee ne, kun sen haara avataan ensimmäisen kerran; näin
`/`-juurinen hakemistopuu välttää koko levyn lukemisen. `probe` vastaa kysymykseen ”onko sillä yhtään?” `[+]`-merkkiä
varten lukematta niitä kaikkia; ilman sitä lataajallinen solmu näyttää `[+]`, kunnes se avataan ja todetaan tyhjäksi.

```python
import os
from pathlib import Path

from navml.widgets.dialog.tree_view import TreeNode


def directories(node: TreeNode) -> list[TreeNode]:
    path = Path(node.data)
    return [
        TreeNode(entry.name, loader=directories, data=entry.path)
        for entry in sorted(os.scandir(path), key=lambda entry: entry.name)
        if entry.is_dir(follow_symlinks=False)
    ]


home = TreeNode("~", loader=directories, data=os.path.expanduser("~"), expanded=True)
```

Puulle, jonka lukeminen voi joutua odottamaan (palvelin, kuollut liitos), aseta näkymään `load_in_background` ja
`probe_in_background`: luvut menevät säikeeseen, ja haara näkyy avattuna ja tyhjänä, kunnes ne valmistuvat. Kun olet
muuttanut solmuja näkymän ohi (`node.forget()`, `node.set_children(...)`), kutsu `tree.refresh()`.

## Ominaisuudet

| Ominaisuus | Oletus | Mikä se on |
|---|---|---|
| `root` | `None` | Ylin `TreeNode`. Toisen sijoittaminen näyttää sen ylhäältä alkaen. |
| `collapsible` | `True` | Aukeavatko ja sulkeutuvatko haarat (`[+]`, `[-]`); pois päältä koko puu näkyy aina. |
| `type_to_search` | `True` | Aloittaako kirjoittaminen pikahaun; pois päältä vain Ctrl+S aloittaa. |
| `load_in_background` | `False` | Luetaanko avatun solmun lapset säikeessä. |
| `probe_in_background` | `False` | Suoritetaanko avaamattoman solmun probe säikeessä. |
| `framed`, `cursor`, `page_keys`, `error` | | Kuten [ListViewer](list-viewer.md)-luettelossa. |

`TreeNode(name, children=None, *, loader=None, probe=None, data=None, expanded=False)` säilyttää `data`-kentässä
mitä tahansa ohjelma siihen ripustaa; `names()` on nimien polku juuresta solmuun asti.

## Tapahtumat ja näppäimet

| Näppäin | Mitä se tekee |
|---|---|
| Up, Down, PgUp, PgDn, Home, End | Siirtyy, kuten luettelossa |
| Right | Avaa haaran ja siirtyy sen ensimmäiseen lapseen |
| Left | Siirtyy ylätason solmuun |
| Backspace | Sulkee ylätason solmun haaran ja vie kohdistimen siihen |
| Space, `+`, `-` | Avaa tai sulkee kohdistimen alla olevan haaran |
| `*` | Avaa jokaisen jo luetun haaran |
| Enter, kaksoisnapsautus | Lähettää `ChosenEvent(node)` (`on_chosen` tai ylätason widgetissä `on_<id>_chosen`) |
| Ctrl+S tai kirjoittaminen | Pikahaku: seuraava nimi, joka alkaa näin; `/` menee osuman haaraan, Esc lopettaa sen |

Napsautus rivin `[+]`-merkkiin avaa sen.

## Katso myös

- [`TreeView` kirjastoviitteessä](../../../reference/navml/widgets/dialog/tree_view/tree_view.md#treeview)
- [ListViewer](list-viewer.md), [FileList](file-list.md)
- [Valintaikkunat ja ohjausobjektit](../09-dialogs-and-controls.md)
