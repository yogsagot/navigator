<!-- source: 579f523063ca -->
# GridLayout

Fills en cel·les iguals, amb un nombre fix de columnes d'amplada, omplertes fila per fila. No pinta res per si
mateixa: només col·loca els seus fills, i per això aquí es mostra amb un teclat numèric de botons dins d'un quadre de
diàleg.

![Un quadre de diàleg amb nou botons en una graella de tres per tres](../../en/widgets/shots/grid-layout.svg)

## En marcatge

Els fills no porten `x`, `y` ni mida: la disposició dona una cel·la a cadascun. La disposició mateixa es col·loca com
qualsevol altre fill del quadre de diàleg.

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

## En Python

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

Un fill afegit més tard (`keys.add(...)`) o un d'amagat (`button.visible = False`) reorganitza la resta: un fill
amagat no rep cap cel·la.

## Propietats

| Propietat | Per defecte | Què és |
|---|---|---|
| `columns` | `1` | Quantes cel·les té una fila. Hi ha tantes files com necessiten els fills visibles. |
| `spacing` | `0` | Cel·les buides entre dues columnes i entre dues files. |

Totes les columnes són igual d'amples i totes les files igual d'altes; les cel·les que sobren de la divisió van a les
últimes columnes i files. No hi ha cel·les que n'ocupin diverses ni mides per columna, i les indicacions `basis` i
`grow` dels fills s'ignoren.

## Vegeu també

- [`GridLayout` a la referència de la biblioteca](../../../reference/navml/widgets/layout/grid_layout/grid_layout.md#gridlayout)
- [HorizontalLayout](horizontal-layout.md), [VerticalLayout](vertical-layout.md), [DockLayout](dock-layout.md),
  [StackLayout](stack-layout.md)
- [Quadres de diàleg i controls](../09-dialogs-and-controls.md#disposicions)
