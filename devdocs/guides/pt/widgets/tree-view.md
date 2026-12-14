<!-- source: e94529c5565f -->
# TreeView

Uma árvore de nós com nome, com ramos que abrem e fecham: o `TTreeView` do DOS Navigator. É um
[ListViewer](list-viewer.md) cujas linhas são os nós à mostra, então tem a moldura, o cursor, a barra de rolagem e a
roda do mouse da lista; os nós são objetos `TreeNode` simples, nunca widgets, e um ramo pode ler os filhos na
primeira vez em que é aberto.

![Uma árvore dos diretórios de um projeto, com "widgets" aberto e o cursor em "dialog"](../../en/widgets/shots/tree-view.svg)

## Na marcação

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

A árvore em si é entregue pelo Python: `root` significa a raiz do documento na marcação, então uma linha não pode
nomear a propriedade. Dê-a na metade escrita à mão, depois de `super().__init__()`, ou por quem abre o diálogo
(`dialog.tree.root = TreeNode(...)`). Enter num nó emite `ChosenEvent`, que chega à metade em Python como
`on_tree_chosen`:

```python
from navml.widgets.dialog.tree_view import ChosenEvent


class FolderDialog:  # the hand-written half of the document above
    async def on_tree_chosen(self, event: ChosenEvent) -> bool:
        self.close("/".join(event.node.names()))
        return True
```

## Em Python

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

`select(node)` abre todos os ramos acima de um nó e põe o cursor nele; `selected_node` é o nó sob o cursor. Um ramo
mostra `[+]` enquanto fechado e `[-]` enquanto aberto.

### Lendo os filhos quando pedidos

Um nó que recebe um `loader` em vez dos filhos os lê na primeira vez em que seu ramo é aberto, e é assim que uma
árvore de diretórios com raiz em `/` evita ler o disco inteiro. Um `probe` responde "tem algum?" para o `[+]` sem
ler todos; sem ele, um nó com loader mostra `[+]` até ser aberto e encontrado vazio.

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

Para uma árvore cujas leituras podem demorar (um servidor, uma montagem morta), ligue `load_in_background` e
`probe_in_background` na visão: as leituras vão para uma thread, e um ramo aparece aberto e vazio até elas chegarem.
Depois de mudar os nós pelas costas da visão (`node.forget()`, `node.set_children(...)`), chame `tree.refresh()`.

## Propriedades

| Propriedade | Padrão | O que é |
|---|---|---|
| `root` | `None` | O `TreeNode` do topo. Atribuir outro o mostra a partir do topo. |
| `collapsible` | `True` | Se os ramos abrem e fecham (`[+]`, `[-]`); desligado, a árvore inteira é sempre mostrada. |
| `type_to_search` | `True` | Se digitar inicia a busca rápida; desligado, só Ctrl+S a inicia. |
| `load_in_background` | `False` | Se os filhos de um nó aberto são lidos numa thread. |
| `probe_in_background` | `False` | Se o probe de um nó não aberto roda numa thread. |
| `framed`, `cursor`, `page_keys`, `error` | | Como os de [ListViewer](list-viewer.md). |

`TreeNode(name, children=None, *, loader=None, probe=None, data=None, expanded=False)` guarda em `data` o que o
programa quiser pendurar nele; `names()` é o caminho de nomes da raiz até ele.

## Eventos e teclas

| Tecla | O que faz |
|---|---|
| Up, Down, PgUp, PgDn, Home, End | Movem, como numa lista |
| Right | Abre o ramo e vai para o primeiro filho |
| Left | Vai para o nó pai |
| Backspace | Fecha o ramo do pai, com o cursor sobre ele |
| Space, `+`, `-` | Abrem ou fecham o ramo sob o cursor |
| `*` | Abre todos os ramos já lidos |
| Enter, um clique duplo | Emitem `ChosenEvent(node)` (`on_chosen`, ou `on_<id>_chosen` no pai) |
| Ctrl+S, ou digitar | A busca rápida: o próximo nome que começa assim; `/` entra no ramo encontrado, Esc a encerra |

Um clique no `[+]` de uma linha o abre.

## Veja também

- [`TreeView` na referência da biblioteca](../../../reference/navml/widgets/dialog/tree_view/tree_view.md#treeview)
- [ListViewer](list-viewer.md), [FileList](file-list.md)
- [Caixas de diálogo e controles](../09-dialogs-and-controls.md)
