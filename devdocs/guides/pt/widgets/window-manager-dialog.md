<!-- source: 52603f794f43 -->
# WindowManagerDialog

*Janela > Lista* (Alt+0): o *Gerenciador de janelas* do DOS Navigator. Ele lista as janelas de um
[Desktop](desktop.md), a de cima primeiro, em uma [WindowList](window-list.md); OK responde com a janela sob o cursor,
Fechar fecha essa janela e continua aberto enquanto restar alguma.

![O Windows Manager listando três janelas](../../en/widgets/shots/window-manager-dialog.svg)

A área de trabalho o abre ela mesma para o comando `WindowManager` (Alt+0, Win+0) e traz para a frente a janela
escolhida, então uma aplicação normalmente não precisa de nada além da tecla.

## Na marcação

Um documento deriva dele para mudar o que ele diz ou qual página de ajuda o seu botão Ajuda pede; na metade escrita à
mão a lista é `windows` e os botões são `pick`, `shut`, `abandon` e `helper`:

```nml
from navml.widgets.window_manager import WindowManagerDialog

#: The Windows Manager, pointing F1 at the application's own page.
AppWindowManager(WindowManagerDialog):
    title: "Windows"
    help_topic: "windows.md"
```

## Em Python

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

Execute-o como qualquer caixa de diálogo, a partir de uma tarefa que o tratador inicia, nunca aguardado dentro do
tratador:

```python
from navml.widgets.window_manager import WindowManagerDialog


async def pick_window(app, desktop) -> None:
    chosen = await WindowManagerDialog(desktop).execute(app)
    if chosen is not None:
        desktop.activate(chosen)
```

## Propriedades

| Nome | O que é |
|---|---|
| `desktop` | A área de trabalho cujas janelas são listadas; o argumento do construtor. |
| `windows` | A [WindowList](window-list.md). |
| `refresh()` | Lista de novo as janelas visíveis da área de trabalho, a de cima primeiro. |
| `accept()` | A janela sob o cursor: a resposta da caixa de diálogo. |
| `close_selected()` | Fecha a janela sob o cursor, perguntando antes se for preciso. |

É um [Dialog](dialog.md) de 70 por 14, com todos os retângulos do original. Fechar fica acinzentado enquanto a janela
sob o cursor não for `closable`, e a caixa de diálogo se fecha quando a última janela se fecha.

## Teclas

| Tecla | O que faz |
|---|---|
| Enter, Alt+K | Responde com a janela sob o cursor |
| Alt+L | Fecha essa janela |
| 1 .. 9 | Responde com a janela desse número |
| Esc | Cancela |
| Alt+H | Ajuda: o comando `Help` da aplicação |

## Veja também

- [`WindowManagerDialog` na referência da biblioteca](../../../reference/navml/widgets/window_manager/window_manager.md#windowmanagerdialog)
- [WindowList](window-list.md), [Window](window.md), [Desktop](desktop.md), [Dialog](dialog.md)
- [Janelas e menus](../10-windows-and-menus.md)
