<!-- source: 2dc25dfcc489 -->
# PopupMenu

Uma caixa de menu aberta sozinha, em qualquer lugar, que responde com a entrada escolhida: o `TMenuPopup` do Turbo
Vision, o que o DOS Navigator executava para oferecer as letras de unidade sobre um painel. Ele roda como uma caixa
de diálogo: `execute()` devolve o `MenuItem` escolhido, ou None para Esc.

![Um pop-up intitulado "Go to" com o seu submenu Recent aberto ao lado](../../en/widgets/shots/popup-menu.svg)

As suas entradas não precisam de comando: o pop-up responde com o item, e quem chamou age a partir dele. Um item que
indica um comando fica acinzentado enquanto nada puder executá-lo.

## Na marcação

As entradas são um `SubMenu`, declarado como qualquer menu; o pop-up é criado e executado a partir do Python:

```nml
from navml.widgets.menu.menu_item import MenuItem
from navml.widgets.menu.menu_line import MenuLine
from navml.widgets.menu.sub_menu import SubMenu

#: Where Go to can take a panel.
GoToMenu(SubMenu):
    text: "Go to"
    footer: "Ins add"
    MenuItem: text='~1~ /home/user'
    MenuItem: text='~2~ /etc'
    MenuItem: text='~3~ /var/log'
    MenuLine:
    SubMenu: text='~R~ecent'
        id: recent
        MenuItem: text='/srv/backup'
        MenuItem: text='/tmp'
```

## Em Python

<!-- shot: 50x12 -->
```python
from navml.widgets.menu.popup_menu import PopupMenu
from navml.widgets.menu.sub_menu import SubMenu


def example() -> PopupMenu:
    menu = SubMenu()
    for key, path in enumerate(("/home/user", "/etc", "/var/log"), 1):
        menu.add_item(f"~{key}~ {path}")
    menu.add_line()
    recent = menu.add_submenu("~R~ecent")
    recent.add_item("/srv/backup")
    recent.add_item("/tmp")
    # The box's corner at 4, 1; Recent (entry 4) opened, its first entry selected.
    return PopupMenu(menu, 4, 1, title="Go to", submenu=(4, 0))
```

Execute-o a partir de uma tarefa que o tratador inicia, nunca aguardado dentro do tratador, e leia a resposta:

```python
from navml.widgets.menu.popup_menu import PopupMenu


async def go_to(app, menu, panel) -> None:
    popup = PopupMenu(menu, 4, 1, title="Go to", keys=("insert",))
    chosen = await popup.execute(app)
    if popup.pressed == "insert":
        ...                                    # Ins closed it on popup.selected
    elif chosen is not None:
        panel.path = chosen.text.split(" ", 1)[-1]
```

## Propriedades

Todas são do construtor: `PopupMenu(menu, x, y, *, ...)`.

| Argumento | Padrão | O que é |
|---|---|---|
| `menu` | um `SubMenu` vazio | As entradas. |
| `x`, `y` | `0`, `0` | O canto superior esquerdo da caixa na tela; trazido de volta para ela se não couber. |
| `current` | `-1` | A entrada selecionada quando ele abre; -1 para a primeira que possa ser. |
| `title`, `footer` | `""` | Legendas nas molduras superior e inferior da caixa. |
| `behind` | `None` | O widget de cujo ponto de vista se decide se o comando de uma entrada está ativado. |
| `keys` | `()` | Teclas que fecham a caixa na entrada selecionada; `pressed` diz qual, `selected` onde. |
| `buttons` | `("left",)` | Os botões do mouse que escolhem; um menu de contexto acrescenta `"right"`. |
| `submenu` | `None` | `(index, current)`: um submenu da primeira caixa a abrir de imediato, e a sua entrada a selecionar. |
| `hints` | `()` | O que a barra de teclas diz enquanto ele está aberto, como pares `(label, caption)`. |
| `help_topic` | `""` | O que F1 mostra quando a entrada selecionada não indica nenhum tópico. |

Depois que ele fecha, `selected` é o índice da entrada que estava selecionada e `pressed` a tecla de `keys` que o
fechou, ou None. Uma caixa mais alta que a tela é cortada nela e rola.

## Teclas

| Tecla | O que faz |
|---|---|
| Up, Down, Home, End | Move, pulando os separadores e dando a volta |
| PgUp, PgDn | A altura de uma caixa, quando ela rola |
| Enter, a letra marcada | Escolhe; um submenu abre ao lado da sua entrada |
| Right, Left | Abre o submenu selecionado; fecha a caixa de cima |
| Esc | Fecha a caixa de cima; a última responde None |
| F1 | Ajuda: o `help_topic` da entrada selecionada |

Um clique escolhe aquilo sobre o que é solto; um clique fora de todas as caixas fecha o pop-up.

## Veja também

- [`PopupMenu` na referência da biblioteca](../../../reference/navml/widgets/menu/popup_menu/popup_menu.md#popupmenu)
- [MenuBox](menu-box.md), [ContextMenu](context-menu.md), [MenuBar](menu-bar.md)
- [Janelas e menus](../10-windows-and-menus.md)
