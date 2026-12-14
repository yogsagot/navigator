<!-- source: 420e7b47ef62 -->
# StackLayout

Todos os filhos sobre a área inteira, um em cima do outro. A ordem dos filhos é a ordem em que se empilham: o primeiro é desenhado primeiro. Ele mesmo não desenha nada. Mostre uma camada por vez vinculando o `visible` das outras; aqui os botões de opção escolhem qual lista a pilha mostra.

![Uma caixa de diálogo com dois botões de opção sobre uma lista: a pilha mostra a lista que o primeiro botão escolhe](../../en/widgets/shots/stack-layout.svg)

## Na marcação

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.list_viewer import ListViewer
from navml.widgets.dialog.radio_buttons import RadioButtons
from navml.widgets.layout.stack_layout import StackLayout

#: One list or the other, in the same place.
ViewDialog(Dialog):
    modal_width: 40
    modal_height: 14
    title: "View"
    buttons: "ok"

    RadioButtons:
        id: view
        x: 2
        y: 2
        width: 36
        height: 1
        items: ["~F~olders", "F~i~les"]

    StackLayout:
        x: 2
        y: 4
        width: 36
        height: 5

        ListViewer:
            items: ["bin", "docs", "src"]
            visible: view.value == 0

        ListViewer:
            items: ["LICENSE", "Makefile", "README.md"]
            visible: view.value == 1
```

## Em Python

`bind` é aquilo em que uma linha de marcação como `visible: view.value == 0` é compilada:

<!-- shot: 46x16 -->
```python
from navkit.reactive import bind
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.list_viewer import ListViewer
from navml.widgets.dialog.radio_buttons import RadioButtons
from navml.widgets.layout.stack_layout import StackLayout


def example() -> Dialog:
    dialog = Dialog(title="View", buttons="ok", modal_width=40, modal_height=14)
    view = RadioButtons(parent=dialog, x=2, y=2, width=36, height=1, items=["~F~olders", "F~i~les"])
    stack = StackLayout(parent=dialog, x=2, y=4, width=36, height=5)
    folders = ListViewer(parent=stack, items=["bin", "docs", "src"])
    files = ListViewer(parent=stack, items=["LICENSE", "Makefile", "README.md"])
    folders.visible = bind(lambda w: view.value == 0)
    files.visible = bind(lambda w: view.value == 1)
    return dialog
```

Uma camada oculta fica fora do desenho e fora da ordem de tabulação, então o teclado só alcança a que está à mostra.

## Propriedades

O layout não tem propriedades próprias, e as dicas `basis` e `grow` dos filhos são ignoradas: uma camada não tem parte a pedir. Cada filho visível recebe o retângulo inteiro do layout.

## Veja também

- [`StackLayout` na referência da biblioteca](../../../reference/navml/widgets/layout/stack_layout/stack_layout.md#stacklayout)
- [TabView](tab-view.md), que mostra uma página por vez por trás de abas
- [DockLayout](dock-layout.md), [GridLayout](grid-layout.md), [HorizontalLayout](horizontal-layout.md)
- [Valores reativos](../04-reactive.md)
