<!-- source: 5b7e60cc24ee -->
# ListViewer

Unha lista con desprazamento e un cursor, dentro dun marco propio: o `TListViewer` de Turbo Vision. Pinta as súas
propias filas, así que unha fila é calquera valor, nunca un widget; aparece unha barra de desprazamento no marco
dereito en canto a lista é máis longa que as súas filas. [TreeView](tree-view.md), [FileList](file-list.md) e
[HistoryList](history-list.md) son listas deste tipo.

![Unha lista de esquemas de cor nunha caixa de diálogo, co cursor en «nord»](../../en/widgets/shots/list-viewer.svg)

## En marcado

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

Nunha caixa de diálogo unha lista vai sen marco propio (`framed: False`), como facían as de DOS Navigator: o marco
da caixa de diálogo abonda, e a barra de desprazamento ocupa a última columna. `items` e `cursor` reciben un valor
inicial, nunca se vinculan: a lista move o cursor por si mesma, e unha lista substitúese, non se cambia no sitio,
para que conte como cambiada (`schemes.items = [*schemes.items, "ember"]`).

## En Python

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

`selected` é o elemento baixo o cursor (`schemes.selected == "nord"`), ou `None` nunha lista baleira.

O que di unha fila, os rótulos do marco e o que significa Enter son métodos que se sobrescriben:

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

## Propiedades

| Propiedade | Por defecto | Que é |
|---|---|---|
| `items` | `[]` | O que se lista. Recibe un valor inicial, nunca se vincula; substitúao para cambialo. |
| `cursor` | `0` | A fila na que está o cursor. Recibe un valor inicial, nunca se vincula. |
| `scroll` | `0` | A primeira fila que se mostra; segue o cursor por si mesma. |
| `header` | `0` | Liñas reservadas baixo o marco superior, para cabeceiras de columna. |
| `framed` | `True` | Se a lista debuxa o seu propio marco; desactivado, a barra de desprazamento ocupa a última columna. |
| `tooltips` | `[]` | Unha axuda emerxente por elemento, na orde dos elementos. |
| `page_keys` | `True` | Se PgUp e PgDn pasan páxina na lista; desactivado, pasan cara a fóra (a unha vista de lapelas). |
| `error` | `None` | Unha mensaxe mostrada no lugar das filas. |

A fila do cursor só se ve mentres a lista ten o teclado.

## Teclas

| Tecla | Que fai |
|---|---|
| Up, Down | A fila anterior ou a seguinte |
| PgUp, PgDn | Unha páxina arriba ou abaixo |
| Home, End | A primeira ou a última fila |
| Enter | `choose()`: nada, ata que unha subclase o diga |

Un clic move o cursor e un botón mantido premido arrástrao, desprazando a lista máis alá dos bordos; un dobre clic é
`choose()`; a roda do rato despraza tres filas.

## Vexa tamén

- [`ListViewer` na referencia da biblioteca](../../../reference/navml/widgets/dialog/list_viewer/list_viewer.md#listviewer)
- [TreeView](tree-view.md), [FileList](file-list.md), [HistoryList](history-list.md), [ScrollBar](scroll-bar.md)
- [Caixas de diálogo e controis](../09-dialogs-and-controls.md)
