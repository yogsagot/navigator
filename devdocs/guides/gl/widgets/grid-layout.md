<!-- source: 579f523063ca -->
# GridLayout

Fillos en celas iguais, cun número fixo de columnas de ancho, enchidas fila a fila. Non pinta nada por si mesma:
só coloca os seus fillos, polo que aquí se mostra suxeitando un teclado numérico de botóns nunha caixa de diálogo.

![Unha caixa de diálogo con nove botóns nunha grade de tres por tres](../../en/widgets/shots/grid-layout.svg)

## En marcado

Os fillos non levan `x`, `y` nin tamaño: a disposición dálle unha cela a cada un. A propia disposición colócase coma
calquera outro fillo da caixa de diálogo.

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

Un fillo engadido despois (`keys.add(...)`) ou un oculto (`button.visible = False`) reorganiza os demais: un fillo
oculto non recibe cela.

## Propiedades

| Propiedade | Por defecto | Que é |
|---|---|---|
| `columns` | `1` | Cantas celas por fila. Hai tantas filas como necesiten os fillos visibles. |
| `spacing` | `0` | Celas baleiras entre dúas columnas e entre dúas filas. |

Todas as columnas son igual de anchas e todas as filas igual de altas; as celas que sobran da división van ás
últimas columnas e filas. Non hai celas que abarquen varias nin tamaños por columna, e as indicacións `basis` e
`grow` dos fillos ignóranse.

## Vexa tamén

- [`GridLayout` na referencia da biblioteca](../../../reference/navml/widgets/layout/grid_layout/grid_layout.md#gridlayout)
- [HorizontalLayout](horizontal-layout.md), [VerticalLayout](vertical-layout.md), [DockLayout](dock-layout.md),
  [StackLayout](stack-layout.md)
- [Caixas de diálogo e controis](../09-dialogs-and-controls.md#disposicións)
