<!-- source: cb0792a55b81 -->
# ContextMenu

O menu próprio de um widget, aberto onde o usuário aponta para ele: um clique com o botão direito, a tecla Menu ou Shift+F10. Uma divergência: o DOS Navigator e o Turbo Vision não tinham nenhum. São duas peças: `ContextMenu`, um [SubMenu](menu-bar.md#submenu-menuitem-e-menuline) declarado como filho do widget a que pertence, que nunca entra na barra de menus; e `ContextMenuHost`, o mixin que o abre num [PopupMenu](popup-menu.md) e executa a partir do hospedeiro o comando escolhido.

![Uma lista numa janela com o menu de contexto aberto sobre uma linha](../../en/widgets/shots/context-menu.svg)

## Na marcação

Uma [Window](window.md) não precisa de mixin: o seu `local_menu` é o menu que ela abre. Indique ali um filho `ContextMenu`, ou um `SubMenu` que a barra também mostra, para que os dois sejam uma só lista:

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

Um [InputLine](input-line.md) tem os seus próprios *Recortar*, *Copiar*, *Colar*, *Limpar* e *Selecionar tudo*.

## Em Python

Qualquer outro widget mistura `ContextMenuHost` e contém um filho `ContextMenu`:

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

O comando escolhido é executado a partir do hospedeiro, não de onde quer que estivesse o teclado, então são os tratadores `on_*` e os `commands:` do hospedeiro que o respondem.

## Os hooks

Um hospedeiro pode sobrescrever estes; cada um tem um padrão.

| Método | Padrão | O que é |
|---|---|---|
| `context_menu()` | o primeiro filho `ContextMenu` visível | O menu a mostrar agora, ou None para nenhum. Sobrescreva para montar um que dependa do que está sob o ponteiro. |
| `prepare_context(x, y)` | nada | Move o cursor do próprio hospedeiro para o ponto do clique, antes de a caixa abrir. |
| `context_point()` | sob o caret, senão `(1, 1)` | Onde o teclado abre a caixa. |
| `context_focus` | `True` | Se abrir o menu dá o teclado ao hospedeiro. |

Um hospedeiro que dá outro significado ao botão direito devolve None de `context_menu()` para um clique.

Outro código acrescenta entradas a todos os hospedeiros de uma classe com `contribute(HostClass, add)`, em que `add(host, menu)` as acrescenta; elas são retiradas de novo quando a caixa fecha, e `withdraw()` desfaz a contribuição.

## Teclas

| Tecla | O que faz |
|---|---|
| Clique com o botão direito | Prepara no ponteiro e então abre o menu ali |
| Menu, Shift+F10 | O comando `ShowContextMenu`: abre o menu em `context_point()` |

Na caixa, as teclas são as de um [PopupMenu](popup-menu.md), e o botão direito também escolhe.

## Veja também

- [`ContextMenu` na referência da biblioteca](../../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenu), [`ContextMenuHost`](../../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenuhost)
- [PopupMenu](popup-menu.md), [MenuBox](menu-box.md), [Window](window.md)
- [Janelas e menus](../10-windows-and-menus.md)
