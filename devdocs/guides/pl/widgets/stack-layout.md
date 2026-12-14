<!-- source: 420e7b47ef62 -->
# StackLayout

Każde dziecko na całym obszarze, jedno na drugim. Kolejność dzieci to kolejność ich nakładania: pierwsze jest
rysowane jako pierwsze. Sam układ niczego nie rysuje. Aby pokazywać jedną warstwę naraz, wiąże się `visible`
pozostałych; tu przyciski opcji wybierają, którą listę pokazuje stos.

![Okno dialogowe z dwoma przyciskami opcji nad listą: stos pokazuje listę wybraną pierwszym przyciskiem](../../en/widgets/shots/stack-layout.svg)

## W znacznikach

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

## W Pythonie

`bind` to to, do czego kompiluje się wiersz znaczników taki jak `visible: view.value == 0`:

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

Ukryta warstwa nie jest rysowana i nie należy do kolejności tabulacji, więc klawiatura dociera tylko do pokazanej.

## Właściwości

Układ nie ma własnych właściwości, a wskazówki `basis` i `grow` jego dzieci są pomijane: warstwa nie ma udziału,
o który mogłaby prosić. Każde widoczne dziecko dostaje cały prostokąt układu.

## Zobacz też

- [`StackLayout` w dokumentacji biblioteki](../../../reference/navml/widgets/layout/stack_layout/stack_layout.md#stacklayout)
- [TabView](tab-view.md), który pokazuje jedną stronę naraz za kartami
- [DockLayout](dock-layout.md), [GridLayout](grid-layout.md), [HorizontalLayout](horizontal-layout.md)
- [Wartości reaktywne](../04-reactive.md)
