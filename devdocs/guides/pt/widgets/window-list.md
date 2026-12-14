<!-- source: 4d80a046ef86 -->
# WindowList

Uma lista cujas linhas são janelas: o `TWindowList` do DOS Navigator, a lista dentro do [Gerenciador de janelas](window-manager-dialog.md). Cada linha é o número da janela e o seu `list_name()`; o cursor fica na janela sobre a qual agir, então nenhuma lista paralela precisa ser mantida em sincronia.

![Uma lista de três janelas numa caixa de diálogo, cada uma com o seu número](../../en/widgets/shots/window-list.svg)

## Na marcação

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.window_list import WindowList

#: Pick one of the open windows.
PickWindowDialog(Dialog):
    modal_width: 40
    modal_height: 12
    title: "Go to window"

    WindowList:
        id: windows
        x: 2
        y: 2
        height: 5
        anchors:
            right: 2
        on_chosen: root.close(event.node)
```

A lista é preenchida pelo Python: `dialog.windows.show(desktop.windows())`.

## Em Python

<!-- shot: 46x14 -->
```python
from navml.widgets import Desktop, Window
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.window_list import WindowList


def example() -> Dialog:
    desktop = Desktop(width=80, height=23)
    for title in ("Notes", "Log", "Bookmarks"):
        desktop.open(Window(title=title, width=30, height=8))
    dialog = Dialog(title="Go to window", modal_width=40, modal_height=12)
    windows = WindowList(parent=dialog, x=2, y=2, width=36, height=5)
    windows.show(list(reversed(desktop.windows())))   # top first
    return dialog
```

`show(windows)` as lista, pedindo a cada janela nova o seu `list_name()` uma vez; uma janela cujo nome é vazio fica de fora. `selected` é a janela sob o cursor.

## Propriedades

`WindowList` é um [ListViewer](list-viewer.md); os seus `items` são as janelas.

| Propriedade | Padrão | O que é |
|---|---|---|
| `items` | `[]` | As janelas listadas; definidas por `show()`. |
| `cursor` | `0` | A linha em que está o cursor. |
| `selected` | | A janela sob o cursor, ou None. |

## Eventos e teclas

| Tecla | O que faz |
|---|---|
| Up, Down, PgUp, PgDn, Home, End | Movem o cursor |
| Enter, um clique duplo | Emitem `ChosenEvent`, com a janela como `node` |
| 1 .. 9 | Escolhe de imediato a janela com esse número |

## Veja também

- [`WindowList` na referência da biblioteca](../../../reference/navml/widgets/window_list/window_list.md#windowlist)
- [WindowManagerDialog](window-manager-dialog.md), [ListViewer](list-viewer.md), [Window](window.md)
- [Janelas e menus](../10-windows-and-menus.md)
