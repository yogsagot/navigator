<!-- source: 420e7b47ef62 -->
# StackLayout

Kiekvienas vaikas per visą plotą, vienas ant kito. Vaikų tvarka nurodo, kaip jie sudedami: pirmasis piešiamas
pirmas. Pats jis nieko nepiešia. Rodykite po vieną sluoksnį susiedami kitų `visible`; čia perjungikliai parenka,
kurį sąrašą rodo krūva.

![Dialogo langas su dviem perjungikliais virš sąrašo: krūva rodo sąrašą, kurį parenka pirmasis perjungiklis](../../en/widgets/shots/stack-layout.svg)

## Žymėjime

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

## Python kalba

`bind` yra tai, į ką kompiliuojama žymėjimo eilutė, tokia kaip `visible: view.value == 0`:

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

Paslėptas sluoksnis nepiešiamas ir neįtraukiamas į tabuliavimo tvarką, todėl klaviatūra visada pasiekia tik rodomą.

## Savybės

Išdėstymas neturi savų savybių, o jo vaikų užuominos `basis` ir `grow` nepaisomos: sluoksniui nėra kokios dalies
prašyti. Kiekvienam matomam vaikui atiduodamas visas išdėstymo stačiakampis.

## Taip pat žr.

- [`StackLayout` bibliotekos žinyne](../../../reference/navml/widgets/layout/stack_layout/stack_layout.md#stacklayout)
- [TabView](tab-view.md), rodantis po vieną puslapį už kortelių
- [DockLayout](dock-layout.md), [GridLayout](grid-layout.md), [HorizontalLayout](horizontal-layout.md)
- [Reaktyviosios reikšmės](../04-reactive.md)
