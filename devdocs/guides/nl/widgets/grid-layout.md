<!-- source: 579f523063ca -->
# GridLayout

Kinderen in gelijke cellen, een vast aantal kolommen breed, rij voor rij gevuld. Zelf tekent het niets: het plaatst
alleen zijn kinderen, dus hier is het te zien met een toetsenblok van knoppen in een dialoogvenster.

![Een dialoogvenster met negen knoppen in een raster van drie bij drie](../../en/widgets/shots/grid-layout.svg)

## In opmaak

De kinderen krijgen geen `x`, `y` of grootte: de lay-out geeft elk een cel. De lay-out zelf wordt geplaatst zoals elk
ander kind van het dialoogvenster.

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

## In Python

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

Een kind dat later wordt toegevoegd (`keys.add(...)`) of een verborgen kind (`button.visible = False`) schikt de
rest opnieuw: een verborgen kind krijgt geen cel.

## Eigenschappen

| Eigenschap | Standaard | Wat het is |
|---|---|---|
| `columns` | `1` | Hoeveel cellen er in een rij gaan. Er zijn zoveel rijen als de zichtbare kinderen nodig hebben. |
| `spacing` | `0` | Lege cellen tussen twee kolommen, en tussen twee rijen. |

Elke kolom is even breed als elke andere en elke rij even hoog; de cellen die de deling overlaat gaan naar de laatste
kolommen en rijen. Er zijn geen spans en geen afmetingen per kolom, en de hints `basis` en `grow` van de kinderen
worden genegeerd.

## Zie ook

- [`GridLayout` in de bibliotheekreferentie](../../../reference/navml/widgets/layout/grid_layout/grid_layout.md#gridlayout)
- [HorizontalLayout](horizontal-layout.md), [VerticalLayout](vertical-layout.md), [DockLayout](dock-layout.md),
  [StackLayout](stack-layout.md)
- [Dialoogvensters en besturingselementen](../09-dialogs-and-controls.md#lay-outs)
