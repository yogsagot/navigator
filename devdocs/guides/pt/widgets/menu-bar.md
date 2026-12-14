<!-- source: ca34f140d756 -->
# MenuBar

A fileira de menus ao longo do topo da tela: o `TMenuBar` do Turbo Vision. F10 ou Alt+letra abre um menu.
Os seus menus são [SubMenus](#submenu-menuitem-e-menuline); cada um contém itens, separadores e outros submenus.

![Uma barra de menus com o seu menu File aberto](../../en/widgets/shots/menu-bar.svg)

## Na marcação

Os menus são escritos como uma árvore. A forma em linha mantém cada entrada em uma só linha:

```nml
from navml.commands import CascadeWindows, CloseWindow, NextWindow, TileWindows, ZoomWindow
from navml.widgets.menu.menu_bar import MenuBar
from navml.widgets.menu.menu_item import MenuItem
from navml.widgets.menu.menu_line import MenuLine
from navml.widgets.menu.sub_menu import SubMenu

#: The application's menu.
MainMenu(MenuBar):
    SubMenu: text='~F~ile'
        id: file
        MenuItem: text='~O~pen...', key='F3'
        MenuItem: text='~S~ave', key='F2'
        MenuLine:
        MenuItem: text='E~x~it', key='Alt-X'
    SubMenu: text='~W~indow'
        id: window
        tooltip: "Arrange and switch windows"
        MenuItem: text='~Z~oom', command=ZoomWindow
        MenuItem: text='~N~ext', command=NextWindow
        MenuLine:
        MenuItem: text='~T~ile', command=TileWindows
        MenuItem: text='C~a~scade', command=CascadeWindows
        MenuLine:
        MenuItem: text='~C~lose', command=CloseWindow
```

Dê a todo submenu um `id`: é assim que o Python o encontra (`main_menu.window`).
Os itens de File ainda não indicam nenhum comando, por isso aparecem acinzentados: dê a cada um o `command=` de um que
a sua aplicação trate, como faz o exemplo em Python abaixo.

## Em Python

`MenuBar` e `SubMenu` compartilham os mesmos métodos para montar e alterar menus. Uma âncora (`before=`, `after=`) é
uma entrada, a sua legenda em inglês sem os tis, ou um comando.

<!-- shot: 60x10 -->
```python
from navkit.commands import Command
from navml.commands import NextWindow, ZoomWindow
from navml.widgets.menu.menu_bar import MenuBar


class Open(Command):
    title = "Open"


class Save(Command):
    title = "Save"


class SaveAs(Command):
    title = "Save as"


class Exit(Command):
    title = "Exit"


def example() -> MenuBar:
    bar = MenuBar(width=60, height=1)
    file = bar.add_submenu("~F~ile")
    file.add_item("~O~pen...", Open, key="F3")
    file.add_item("~S~ave", Save, key="F2")
    file.add_line()
    file.add_item("E~x~it", Exit, key="Alt-X")
    file.add_item("Save ~a~s...", SaveAs, after="Save")
    window = bar.add_submenu("~W~indow")
    window.add_item("~Z~oom", ZoomWindow)
    window.add_item("~N~ext", NextWindow)
    return bar
```

Um item fica ativado enquanto algo na aplicação puder executar o seu comando: um bloco `commands:`, ou um tratador
`on_<command>` no widget com o foco ou em um dos seus pais.

As entradas podem ser alteradas enquanto a aplicação roda:

```python
from navml.widgets.menu.menu_bar import MenuBar

bar = MenuBar()
file = bar.add_submenu("~F~ile")
file.add_item("~O~pen", key="F3")
file.add_item("~Q~uit")
file.entry("Open").disabled = True    # greyed whatever its command says
file.entry("Quit").hidden = True      # left out of the box
file.remove_entry("Open")
```

## SubMenu, MenuItem e MenuLine

| Widget | O que é | As suas linhas |
|---|---|---|
| `SubMenu` | Uma caixa de menu, na barra ou dentro de outro menu | `text`, `id`, `tooltip`, `help_topic`; `after`/`before` quando uma janela o acrescenta à barra |
| `MenuItem` | Uma entrada que pede um comando | `text`, `command`, `key`, `tooltip`, `help_topic`, `ticked` |
| `MenuLine` | Um separador | nenhuma |

- Um item cujo comando nada consegue executar agora fica acinzentado; um item sem `command` fica sempre acinzentado
  em uma barra de menus (um [PopupMenu](popup-menu.md) responde com ele em vez disso).
- `key` só é mostrado enquanto nenhuma tabela de teclas vincula o comando; uma tecla vinculada é lida do vínculo.
- Um ✓ ao lado de um item é o `checks()` do comando; `ticked: True` o marca de qualquer forma.

## Teclas

| Tecla | O que faz |
|---|---|
| F10 | Abre o primeiro menu |
| Alt+letra | Abre o menu cuja legenda marca essa letra |
| Left, Right | O menu vizinho |
| Up, Down, Home, End | Move no menu aberto |
| Enter, letra | Executa o item destacado, ou o marcado |
| Esc | Fecha o menu |

## Veja também

- [`MenuBar` na referência da biblioteca](../../../reference/navml/widgets/menu/menu_bar/menu_bar.md#menubar)
- [MenuBox](menu-box.md), [PopupMenu](popup-menu.md), [ContextMenu](context-menu.md)
- [Janelas e menus](../10-windows-and-menus.md)
