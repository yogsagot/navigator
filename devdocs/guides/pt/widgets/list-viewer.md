<!-- source: 5b7e60cc24ee -->
# ListViewer

Uma lista com rolagem e um cursor, dentro de uma moldura própria: o `TListViewer` do Turbo Vision. Ela desenha as
suas próprias linhas, então uma linha é qualquer valor, nunca um widget; uma barra de rolagem aparece na moldura
direita assim que a lista fica mais longa que as suas linhas. [TreeView](tree-view.md), [FileList](file-list.md) e
[HistoryList](history-list.md) são listas desse tipo.

![Uma lista de esquemas de cores em uma caixa de diálogo, o cursor em "nord"](../../en/widgets/shots/list-viewer.svg)

## Na marcação

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.list_viewer import ListViewer

#: Pick a colour scheme.
SchemeDialog(Dialog):
    modal_width: 36
    modal_height: 14
    title: "Colour scheme"

    Label:
        x: 2
        y: 2
        width: 20
        text: "~S~chemes"
        link: schemes

    ListViewer:
        id: schemes
        framed: False
        x: 3
        y: 3
        height: 6
        anchors:
            right: 3
        items: ["default", "dark", "norton", "nord", "gruvbox", "paper", "phosphor", "sepia"]
```

Em uma caixa de diálogo, uma lista fica sem moldura própria (`framed: False`), como as do DOS Navigator: a moldura da
caixa basta, e a barra de rolagem ocupa a última coluna. `items` e `cursor` recebem um valor inicial, nunca são
vinculados: a própria lista move o cursor, e uma lista é substituída, não alterada no lugar, para contar como alterada
(`schemes.items = [*schemes.items, "ember"]`).

## Em Python

<!-- shot: 42x16 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.list_viewer import ListViewer

SCHEMES = ["default", "dark", "norton", "nord", "gruvbox", "paper", "phosphor", "sepia"]


def example() -> Dialog:
    dialog = Dialog(title="Colour scheme", modal_width=36, modal_height=14)
    schemes = ListViewer(parent=dialog, x=3, y=3, width=30, height=6, framed=False, items=SCHEMES, cursor=3)
    Label(parent=dialog, x=2, y=2, width=20, text="~S~chemes", link=schemes)
    schemes.focus()
    return dialog
```

`selected` é o item sob o cursor (`schemes.selected == "nord"`), ou `None` em uma lista vazia.

O que uma linha diz, as legendas da moldura e o que Enter significa são métodos a sobrescrever:

```python
from typing import Any

from navml.widgets.dialog.list_viewer import ListViewer


class SchemeList(ListViewer):
    def row_text(self, index: int, item: Any) -> str:
        return f" {index + 1}. {item}"       # str(item) by default

    def title_text(self) -> str:
        return "Schemes"                     # written into the top frame

    def footer_text(self) -> str:
        return f"{len(self.items)} schemes"  # written into the bottom frame

    async def choose(self) -> bool:
        """Enter, or a double click on a row: close the dialog with it."""
        self.parent.close(self.selected)
        return True
```

## Propriedades

| Propriedade | Padrão | O que é |
|---|---|---|
| `items` | `[]` | O que é listado. Recebe um valor inicial, nunca é vinculado; substitua-o para alterá-lo. |
| `cursor` | `0` | A linha em que o cursor está. Recebe um valor inicial, nunca é vinculado. |
| `scroll` | `0` | A primeira linha mostrada; ela segue o cursor por si mesma. |
| `header` | `0` | Linhas mantidas sob a moldura superior, para os títulos das colunas. |
| `framed` | `True` | Se a lista desenha a sua própria moldura; desligado, a barra de rolagem ocupa a última coluna. |
| `tooltips` | `[]` | Uma dica por item, na ordem dos itens. |
| `page_keys` | `True` | Se PgUp e PgDn paginam a lista; desligado, elas passam adiante, para fora (para uma visão em abas). |
| `error` | `None` | Uma mensagem mostrada no lugar das linhas. |

A linha do cursor só aparece enquanto a lista estiver com o teclado.

## Teclas

| Tecla | O que faz |
|---|---|
| Up, Down | A linha anterior ou seguinte |
| PgUp, PgDn | Uma página para cima ou para baixo |
| Home, End | A primeira ou a última linha |
| Enter | `choose()`: nada, até que uma subclasse diga algo |

Um clique move o cursor e um botão mantido pressionado o arrasta, rolando além das bordas; um clique duplo é
`choose()`; a roda rola três linhas.

## Veja também

- [`ListViewer` na referência da biblioteca](../../../reference/navml/widgets/dialog/list_viewer/list_viewer.md#listviewer)
- [TreeView](tree-view.md), [FileList](file-list.md), [HistoryList](history-list.md), [ScrollBar](scroll-bar.md)
- [Caixas de diálogo e controles](../09-dialogs-and-controls.md)
