<!-- source: cb0792a55b81 -->
# ContextMenu

Il menu proprio di un widget, aperto dove l'utente lo indica: un clic destro, il tasto Menu o Shift+F10. Una
deviazione: DOS Navigator e Turbo Vision non ne avevano. Due pezzi: `ContextMenu`, un
[SubMenu](menu-bar.md#submenu-menuitem-e-menuline) dichiarato come figlio del widget a cui appartiene, che non entra
mai nella barra dei menu; e `ContextMenuHost`, il mixin che lo apre in un [PopupMenu](popup-menu.md) ed esegue dall'host
il comando scelto.

![Un elenco in una finestra con il suo menu contestuale aperto sopra una riga](../../en/widgets/shots/context-menu.svg)

## Nel markup

Una [Window](window.md) non ha bisogno di un mixin: il suo `local_menu` è il menu che apre. Indica lì un figlio
`ContextMenu`, oppure un `SubMenu` che mostra anche la barra, così i due sono un solo elenco:

```nml
from navml.commands import CloseWindow, NextWindow, ZoomWindow
from navml.widgets.menu.context_menu import ContextMenu
from navml.widgets.menu.menu_item import MenuItem
from navml.widgets.menu.menu_line import MenuLine
from navml.widgets.window import Window

#: A window whose right click offers its own commands.
NotesWindow(Window):
    title: "Notes"
    local_menu: notes_menu

    ContextMenu:
        id: notes_menu
        MenuItem: text='~Z~oom', command=ZoomWindow
        MenuItem: text='~N~ext', command=NextWindow
        MenuLine:
        MenuItem: text='~C~lose', command=CloseWindow
```

Una [InputLine](input-line.md) ha di suo *Taglia*, *Copia*, *Incolla*, *Pulisci* e *Seleziona tutto*.

## In Python

Ogni altro widget include il mixin `ContextMenuHost` e tiene un figlio `ContextMenu`:

<!-- shot: 46x12 -->
```python
from navml.widgets import ContextMenu, ContextMenuHost, ListViewer, Window
from navml.widgets.dialog.commands import ClipboardCopy, SelectAll


class FileList(ContextMenuHost, ListViewer):
    def __init__(self, **kwargs) -> None:
        super().__init__(**kwargs)
        menu = ContextMenu(parent=self)
        menu.add_item("~C~opy", ClipboardCopy, "Ctrl-Ins")
        menu.add_line()
        menu.add_item("Select ~a~ll", SelectAll)

    def prepare_context(self, x: int, y: int) -> None:
        index = self.index_at(x, y)          # move to the row clicked first
        if index is not None:
            self.cursor = index


def example() -> Window:
    window = Window(title="Files", x=2, y=1, width=36, height=10)
    files = FileList(parent=window, framed=False)
    files.pin_edges(left=1, right=1, top=1, bottom=1)
    files.items = ["notes.txt", "report.pdf", "photo.jpg", "backup.tar"]
    window.first_focus = files
    return window
```

Il comando scelto viene eseguito dall'host, non da ciò che aveva la tastiera, quindi rispondono i gestori `on_*` e i
`commands:` dell'host.

## Gli hook

Un host può ridefinire questi; ciascuno ha un comportamento predefinito.

| Metodo | Predefinito | Che cos'è |
|---|---|---|
| `context_menu()` | il primo figlio `ContextMenu` visibile | Il menu da mostrare ora, oppure None per nessuno. Ridefiniscilo per costruirne uno che dipende da ciò che sta sotto il puntatore. |
| `prepare_context(x, y)` | nulla | Sposta il cursore proprio dell'host su un clic, prima che il riquadro si apra. |
| `context_point()` | sotto il cursore di testo, altrimenti `(1, 1)` | Dove la tastiera apre il riquadro. |
| `context_focus` | `True` | Se aprire il menu dà la tastiera all'host. |

Un host che dà al tasto destro un altro significato restituisce None da `context_menu()` per un clic.

Altro codice aggiunge voci a ogni host di una classe con `contribute(HostClass, add)`, dove `add(host, menu)` le
aggiunge; vengono tolte di nuovo quando il riquadro si chiude, e `withdraw()` ritira il contributo.

## Tasti

| Tasto | Cosa fa |
|---|---|
| clic destro | Prepara al puntatore, poi vi apre il menu |
| Menu, Shift+F10 | Il comando `ShowContextMenu`: lo apre in `context_point()` |

Nel riquadro, i tasti sono quelli di un [PopupMenu](popup-menu.md), e sceglie anche il tasto destro.

## Vedi anche

- [`ContextMenu` nel riferimento della libreria](../../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenu),
  [`ContextMenuHost`](../../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenuhost)
- [PopupMenu](popup-menu.md), [MenuBox](menu-box.md), [Window](window.md)
- [Finestre e menu](../10-windows-and-menus.md)
