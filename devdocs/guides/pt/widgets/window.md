<!-- source: 7ab097e11283 -->
# Window

Uma janela com moldura num [Desktop](desktop.md) que o usuário pode arrastar, redimensionar, ampliar e fechar: o `TWindow` do Turbo Vision. As janelas se sobrepõem; a de cima é a ativa e tem o teclado.

![Uma janela com o título "Bookmarks" contendo uma lista](../../en/widgets/shots/window.svg)

## Na marcação

```nml
from navml.commands import CloseWindow
from navml.widgets.dialog.list_viewer import ListViewer
from navml.widgets.window import Window

#: A list of bookmarks, in a window of its own.
BookmarkWindow(Window):
    title: "Bookmarks"
    help_topic: "bookmarks.md"
    x = 10
    y = 3
    width = 40
    height = 12
    min_width: 24
    first_focus: list

    keys:
        escape: CloseWindow

    ListViewer:
        id: list
        framed: False
        anchors:
            fill: 1
```

O retângulo é estado: arrastar, redimensionar e ampliar atribuem `x`, `y`, `width` e `height`, então dê a eles valores iniciais com `=`, nunca um vínculo.

## Em Python

<!-- shot: 50x12 -->
```python
from navml.widgets.dialog.list_viewer import ListViewer
from navml.widgets.window import Window


def example() -> Window:
    window = Window(title="Bookmarks", x=5, y=1, width=40, height=10, min_width=24)
    places = ListViewer(parent=window, framed=False)
    places.pin_edges(left=1, right=1, top=1, bottom=1)   # markup's `anchors: fill: 1`
    places.items = ["/home/user", "/etc", "/var/log", "/srv/backup", "/tmp"]
    window.first_focus = places
    return window
```

Uma janela é mostrada abrindo-a num desktop, que a numera, a põe por cima e lhe dá o teclado:

```python
from navml.widgets import Desktop, Window

desktop = Desktop()
notes = desktop.open(Window(title="Notes", x=2, y=1, width=30, height=10))
notes.move_to(4, 2)       # kept on the desktop
notes.resize_to(36, 12)   # kept above min_width and min_height
notes.toggle_zoom()       # fill the desktop, or go back
notes.close()             # off the desktop; the next one is activated
```

## Propriedades

| Propriedade | Padrão | O que é |
|---|---|---|
| `title` | `""` | Mostrado centralizado na borda de cima. |
| `number` | `0` | O seu lugar em Win+1 .. Win+9 e na faixa de janelas; o desktop o atribui. |
| `closable` | `True` | Se o ícone `[■]` é desenhado e a fecha. |
| `zoomable` | `True` | Se o ícone `[↑]` é desenhado e um clique duplo no título a amplia. |
| `resizable` | `True` | Se o canto inferior direito é uma alça de redimensionamento. |
| `tileable` | `True` | Se *Janela > Lado a lado* e *Cascata* a organizam. |
| `min_width`, `min_height` | `16`, `6` | O menor tamanho que um redimensionamento pode lhe dar. |
| `zoomed` | `False` | Se preenche o desktop inteiro; alternado por `toggle_zoom()`, nunca vinculado. |
| `first_focus` | `None` | O controle a que o teclado vai sempre que ela se torna ativa. |
| `local_menu` | `None` | O menu que um clique com o botão direito ou Shift+F10 abre sobre ela; veja [ContextMenu](context-menu.md). |
| `help_topic` | `""` | O que F1 mostra enquanto ela está ativa. |

Uma janela com algo a perder devolve `True` de `must_ask()` e pergunta em `ask_to_close()`; o ícone de fechar, Ctrl+F4, *Fechar todas* e a saída do programa passam por eles.

## Teclas

As teclas do desktop agem sobre a janela ativa:

| Tecla | O que faz |
|---|---|
| Ctrl+F5 | Tamanho e posição: as setas movem, Shift+setas redimensionam, Enter mantém, Esc desfaz |
| Alt+Z | Amplia, ou volta ao tamanho anterior |
| F9, Shift+F9 | A janela seguinte ou a anterior |
| Ctrl+F4 | Fecha |
| Alt+0 | A lista de janelas ([WindowManagerDialog](window-manager-dialog.md)) |
| Alt+Shift+F1 .. F9 | A janela com esse número |

Arrastar o título a move, arrastar a alça a redimensiona, um clique em `[■]` a fecha.

## Veja também

- [`Window` na referência da biblioteca](../../../reference/navml/widgets/window/window.md#window)
- [Desktop](desktop.md), [WindowStrip](window-strip.md), [WindowManagerDialog](window-manager-dialog.md)
- [Janelas e menus](../10-windows-and-menus.md)
