<!-- source: 52603f794f43 -->
# WindowManagerDialog

*Xanela > Lista* (Alt+0): o *Xestor de xanelas* de DOS Navigator. Lista as xanelas dun [Desktop](desktop.md), a
superior primeiro, nunha [WindowList](window-list.md); OK responde coa xanela baixo o cursor, Pechar pecha esa xanela
e a caixa segue aberta mentres quede algunha.

![O Xestor de xanelas listando tres xanelas](../../en/widgets/shots/window-manager-dialog.svg)

O escritorio ábreo por si mesmo para a orde `WindowManager` (Alt+0, Win+0) e trae á fronte a xanela escollida, así que
unha aplicación normalmente non precisa nada máis cá tecla.

## En marcado

Un documento deriva del para cambiar o que di ou que páxina de axuda pide o seu botón Axuda; na metade escrita a man
a lista é `windows` e os botóns `pick`, `shut`, `abandon` e `helper`:

```nml
from navml.widgets.window_manager import WindowManagerDialog

#: The Windows Manager, pointing F1 at the application's own page.
AppWindowManager(WindowManagerDialog):
    title: "Windows"
    help_topic: "windows.md"
```

## En Python

<!-- shot: 74x17 -->
```python
from navml.widgets import Desktop, Window
from navml.widgets.window_manager import WindowManagerDialog


def example() -> WindowManagerDialog:
    desktop = Desktop(width=80, height=23)
    for title in ("Notes", "Log", "Bookmarks"):
        desktop.open(Window(title=title, width=30, height=8))
    return WindowManagerDialog(desktop)
```

Execútea coma calquera caixa de diálogo, desde unha tarefa que inicia o manexador, nunca agardándoa dentro do
manexador:

```python
from navml.widgets.window_manager import WindowManagerDialog


async def pick_window(app, desktop) -> None:
    chosen = await WindowManagerDialog(desktop).execute(app)
    if chosen is not None:
        desktop.activate(chosen)
```

## Propiedades

| Nome | Que é |
|---|---|
| `desktop` | O escritorio cuxas xanelas se listan; o argumento do construtor. |
| `windows` | A [WindowList](window-list.md). |
| `refresh()` | Volver listar as xanelas visibles do escritorio, a superior primeiro. |
| `accept()` | A xanela baixo o cursor: a resposta da caixa de diálogo. |
| `close_selected()` | Pechar a xanela baixo o cursor, preguntando antes se é necesario. |

É un [Dialog](dialog.md) de 70 por 14, con todos os rectángulos do orixinal. Pechar aparece en gris mentres a xanela
baixo o cursor non é `closable`, e a caixa de diálogo péchase cando o fai a última xanela.

## Teclas

| Tecla | Que fai |
|---|---|
| Enter, Alt+K | Responder coa xanela baixo o cursor |
| Alt+L | Pechar esa xanela |
| 1 .. 9 | Responder coa xanela dese número |
| Esc | Cancelar |
| Alt+H | Axuda: a orde `Help` da aplicación |

## Vexa tamén

- [`WindowManagerDialog` na referencia da biblioteca](../../../reference/navml/widgets/window_manager/window_manager.md#windowmanagerdialog)
- [WindowList](window-list.md), [Window](window.md), [Desktop](desktop.md), [Dialog](dialog.md)
- [Xanelas e menús](../10-windows-and-menus.md)
