<!-- source: 2dc25dfcc489 -->
# PopupMenu

Unha caixa do menú aberta por si soa, en calquera lugar, que responde coa entrada escollida: o `TMenuPopup` de Turbo
Vision, o que executaba DOS Navigator para ofrecer as letras de unidade sobre un panel. Execútase como unha caixa de
diálogo: `execute()` devolve o `MenuItem` escollido, ou None con Esc.

![Un menú emerxente titulado «Go to» co seu submenú Recent aberto ao lado](../../en/widgets/shots/popup-menu.svg)

As súas entradas non precisan ningunha orde: o menú emerxente responde coa entrada, e quen o chamou actúa en
consecuencia. Unha entrada que si nomea unha orde aparece en gris mentres nada poida executala.

## En marcado

As entradas son un `SubMenu`, declarado coma calquera menú; o menú emerxente créase e execútase desde Python:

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

## En Python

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

Execúteo desde unha tarefa que inicia o manexador, nunca agardándoo dentro do manexador, e lea a resposta:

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

## Propiedades

Todas son do construtor: `PopupMenu(menu, x, y, *, ...)`.

| Argumento | Por defecto | Que é |
|---|---|---|
| `menu` | un `SubMenu` baleiro | As entradas. |
| `x`, `y` | `0`, `0` | A esquina superior esquerda da caixa na pantalla; móvese de volta a ela se non cabe. |
| `current` | `-1` | A entrada seleccionada ao abrirse; -1 para a primeira que poida selo. |
| `title`, `footer` | `""` | Rótulos nos marcos superior e inferior da caixa. |
| `behind` | `None` | O widget desde cuxo punto de vista se decide se a orde dunha entrada está activada. |
| `keys` | `()` | Teclas que pechan a caixa sobre a entrada seleccionada; `pressed` di cal, `selected` onde. |
| `buttons` | `("left",)` | Os botóns do rato que escollen; un menú contextual engade `"right"`. |
| `submenu` | `None` | `(index, current)`: un submenú da primeira caixa que se abre de inmediato, e a entrada que nel se selecciona. |
| `hints` | `()` | O que di a barra de teclas mentres está aberto, como pares `(label, caption)`. |
| `help_topic` | `""` | O que mostra F1 cando a entrada seleccionada non nomea ningún tema. |

Despois de pecharse, `selected` é o índice da entrada que estaba seleccionada e `pressed` a tecla de `keys` que o
pechou, ou None. Unha caixa máis alta ca pantalla recórtase a ela e desprázase.

## Teclas

| Tecla | Que fai |
|---|---|
| Up, Down, Home, End | Moverse, saltando os separadores e dando a volta |
| PgUp, PgDn | A altura dunha caixa, cando se despraza |
| Enter, a letra marcada | Escoller; un submenú ábrese ao lado da súa entrada |
| Right, Left | Abrir o submenú seleccionado; pechar a caixa superior |
| Esc | Pechar a caixa superior; a última responde None |
| F1 | Axuda: o `help_topic` da entrada seleccionada |

Un clic escolle aquilo sobre o que se solta o botón; unha pulsación fóra de todas as caixas pecha o menú emerxente.

## Vexa tamén

- [`PopupMenu` na referencia da biblioteca](../../../reference/navml/widgets/menu/popup_menu/popup_menu.md#popupmenu)
- [MenuBox](menu-box.md), [ContextMenu](context-menu.md), [MenuBar](menu-bar.md)
- [Xanelas e menús](../10-windows-and-menus.md)
