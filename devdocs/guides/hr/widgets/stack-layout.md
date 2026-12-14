<!-- source: 420e7b47ef62 -->
# StackLayout

Svako dijete preko cijelog područja, jedno povrh drugoga. Redoslijed djece određuje kako se slažu: prvo se iscrtava
prvo. Sam ne iscrtava ništa. Prikazujte jedan po jedan sloj vezanjem svojstva `visible` ostalih; ovdje izborni gumbi
biraju koji popis složaj prikazuje.

![Dijaloški okvir s dva izborna gumba iznad popisa: složaj prikazuje popis koji odabire prvi gumb](../../en/widgets/shots/stack-layout.svg)

## U označavanju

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

## U Pythonu

`bind` je ono u što se prevodi redak označavanja poput `visible: view.value == 0`:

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

Skriveni sloj je izvan iscrtavanja i izvan redoslijeda tipke Tab, pa tipkovnica uvijek dosiže samo prikazani.

## Svojstva

Raspored nema vlastitih svojstava, a stilski naputci njegove djece `basis` i `grow` zanemaruju se: sloj nema udjela
koji bi tražio. Svako vidljivo dijete dobiva cijeli pravokutnik rasporeda.

## Vidi također

- [`StackLayout` u referentnom priručniku knjižnice](../../../reference/navml/widgets/layout/stack_layout/stack_layout.md#stacklayout)
- [TabView](tab-view.md), koji prikazuje jednu po jednu stranicu iza kartica
- [DockLayout](dock-layout.md), [GridLayout](grid-layout.md), [HorizontalLayout](horizontal-layout.md)
- [Reaktivne vrijednosti](../04-reactive.md)
