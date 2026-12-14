<!-- source: ca7062c22550 -->
# MenuBox

Um menu aberto: uma coluna de entradas com moldura, com uma delas selecionada, desenhada como o `TMenuBox.Draw` do
Turbo Vision a desenha. Uma [MenuBar](menu-bar.md) faz descer uma sob a sua legenda e um [PopupMenu](popup-menu.md)
abre uma em qualquer lugar; um `MenuBox` é o que eles desenham, e não recebe teclas próprias.

![Uma caixa de menu intitulada "Edit", a segunda entrada selecionada e uma acinzentada](../../en/widgets/shots/menu-box.svg)

Uma aplicação raramente cria uma caixa ela mesma: escreve o [SubMenu](menu-bar.md#submenu-menuitem-e-menuline) e
deixa uma barra ou um pop-up abri-lo. Crie uma diretamente para desenhar um menu que não recebe o teclado, como uma
pré-visualização.

## Na marcação

O que uma caixa mostra são as entradas de um `SubMenu`; a caixa em si é criada por quem a abre:

```nml
from navml.widgets.dialog.commands import ClipboardCopy, ClipboardCut, ClipboardPaste
from navml.widgets.menu.menu_item import MenuItem
from navml.widgets.menu.menu_line import MenuLine
from navml.widgets.menu.sub_menu import SubMenu

#: The entries an Edit box shows.
EditMenu(SubMenu):
    text: "~E~dit"
    MenuItem: text='Cu~t~', command=ClipboardCut
    MenuItem: text='~C~opy', command=ClipboardCopy
    MenuItem: text='~P~aste', command=ClipboardPaste
```

## Em Python

<!-- shot: 32x10 -->
```python
from navml.widgets.dialog.commands import ClipboardCopy, ClipboardCut, ClipboardPaste, SelectAll
from navml.widgets.menu.menu_box import MenuBox
from navml.widgets.menu.sub_menu import SubMenu


def example() -> MenuBox:
    menu = SubMenu(text="~E~dit")
    menu.add_item("Cu~t~", ClipboardCut, key="Shift-Del")
    menu.add_item("~C~opy", ClipboardCopy, key="Ctrl-Ins")
    menu.add_item("~P~aste", ClipboardPaste, key="Shift-Ins").disabled = True
    menu.add_line()
    menu.add_item("Select ~a~ll", SelectAll)
    box = MenuBox(menu, title="Edit")
    width, height = MenuBox.measure(menu, title="Edit")
    box.pin_rect(2, 1, width, height)    # a box keeps the size it is opened with
    box.current = 1
    return box
```

`MenuBox.measure(menu)` é o `(width, height)` que uma caixa para *menu* ocupa: a entrada mais larga mais seis, a sua
tecla e dois espaços, nunca menos que dez; uma linha por entrada e duas para a moldura. Uma caixa aberta mais baixa
que isso rola, com `▲` e `▼` na moldura onde há entradas ocultas.

## Propriedades

| Nome | Padrão | O que é |
|---|---|---|
| `menu` | `None` | O `SubMenu` mostrado; o primeiro argumento do construtor. |
| `current` | `-1` | A entrada selecionada, um índice em `entries()`; -1 para nenhuma. |
| `title` | `""` | Uma legenda centralizada na moldura superior; a caixa se alarga para contê-la. |
| `footer` | `""` | Uma legenda centralizada na moldura inferior. |
| `behind` | `None` | O widget de cujo ponto de vista se decide quais entradas estão ativadas. |
| `shadow` | `True` | Projeta a sombra do Turbo Vision. |

Uma entrada fica acinzentada quando está `disabled` ou quando nada consegue executar o seu comando a partir de
`behind`; uma opção ligada é marcada com `√`. As suas partes para uma folha de estilos: `MenuBox::item` e
`MenuBox::hotkey`, cada uma com `:selected` e `:disabled`.

## Teclas

Nenhuma: a barra ou o pop-up que a abriu move `current` e escolhe. `step(delta)`, `move(delta)` e `page(delta)` são
como eles a movem, pulando os separadores.

## Veja também

- [`MenuBox` na referência da biblioteca](../../../reference/navml/widgets/menu/menu_box/menu_box.md#menubox)
- [MenuBar](menu-bar.md), [PopupMenu](popup-menu.md), [ContextMenu](context-menu.md)
- [Janelas e menus](../10-windows-and-menus.md)
