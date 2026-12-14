<!-- source: 579f523063ca -->
# GridLayout

Dzieci w równych komórkach, w stałej liczbie kolumn, wypełniane wiersz po wierszu. Sam niczego nie rysuje: tylko
rozmieszcza swoje dzieci, dlatego pokazano go tu z klawiaturą numeryczną z przycisków w oknie dialogowym.

![Okno dialogowe z dziewięcioma przyciskami w siatce trzy na trzy](../../en/widgets/shots/grid-layout.svg)

## W znacznikach

Dzieci nie dostają `x`, `y` ani rozmiaru: układ daje każdemu komórkę. Sam układ umieszcza się jak każde inne dziecko
okna dialogowego.

```nml
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.layout.grid_layout import GridLayout

#: A keypad.
KeypadDialog(Dialog):
    modal_width: 34
    modal_height: 14
    title: "Keypad"
    buttons: "ok"

    GridLayout:
        id: keys
        x: 2
        y: 2
        width: 30
        height: 8
        columns: 3
        spacing: 1

        Button:
            text: "~7~"
        Button:
            text: "~8~"
        Button:
            text: "~9~"
        Button:
            text: "~4~"
        Button:
            text: "~5~"
        Button:
            text: "~6~"
        Button:
            text: "~1~"
        Button:
            text: "~2~"
        Button:
            text: "~3~"
```

## W Pythonie

<!-- shot: 40x16 -->
```python
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.layout.grid_layout import GridLayout


def example() -> Dialog:
    dialog = Dialog(title="Keypad", buttons="ok", modal_width=34, modal_height=14)
    keys = GridLayout(parent=dialog, x=2, y=2, width=30, height=8, columns=3, spacing=1)
    for digit in "789456123":
        Button(f"~{digit}~", parent=keys)
    return dialog
```

Dziecko dodane później (`keys.add(...)`) albo ukryte (`button.visible = False`) przestawia pozostałe: ukryte dziecko
nie dostaje komórki.

## Właściwości

| Właściwość | Domyślnie | Co to jest |
|---|---|---|
| `columns` | `1` | Ile komórek przypada na wiersz. Wierszy jest tyle, ile potrzebują widoczne dzieci. |
| `spacing` | `0` | Puste komórki między dwiema kolumnami i między dwoma wierszami. |

Każda kolumna jest tak samo szeroka jak pozostałe, a każdy wiersz tak samo wysoki; komórki, które zostają z
dzielenia, przypadają ostatnim kolumnom i wierszom. Nie ma łączenia komórek ani rozmiarów dla poszczególnych kolumn, a
wskazówki `basis` i `grow` dzieci są pomijane.

## Zobacz też

- [`GridLayout` w dokumentacji biblioteki](../../../reference/navml/widgets/layout/grid_layout/grid_layout.md#gridlayout)
- [HorizontalLayout](horizontal-layout.md), [VerticalLayout](vertical-layout.md), [DockLayout](dock-layout.md),
  [StackLayout](stack-layout.md)
- [Okna dialogowe i kontrolki](../09-dialogs-and-controls.md#układy)
