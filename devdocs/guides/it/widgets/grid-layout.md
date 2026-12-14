<!-- source: 579f523063ca -->
# GridLayout

Figli in celle uguali, con un numero fisso di colonne, riempite riga per riga. Non disegna nulla da sé: si limita a
collocare i suoi figli, perciò qui è mostrato mentre contiene un tastierino di pulsanti in una finestra di dialogo.

![Una finestra di dialogo con nove pulsanti in una griglia tre per tre](../../en/widgets/shots/grid-layout.svg)

## Nel markup

I figli non ricevono né `x`, né `y`, né dimensioni: il layout assegna a ciascuno una cella. Il layout stesso si
colloca come qualsiasi altro figlio della finestra di dialogo.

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

Un figlio aggiunto in seguito (`keys.add(...)`) o nascosto (`button.visible = False`) ridispone gli altri: un figlio
nascosto non riceve alcuna cella.

## Proprietà

| Proprietà | Predefinito | Che cos'è |
|---|---|---|
| `columns` | `1` | Quante celle per riga. Le righe sono tante quante ne servono ai figli visibili. |
| `spacing` | `0` | Celle vuote tra due colonne e tra due righe. |

Ogni colonna è larga quanto le altre e ogni riga alta quanto le altre; le celle che avanzano dalla divisione vanno
alle ultime colonne e righe. Non ci sono celle unite né dimensioni per colonna, e le indicazioni `basis` e `grow` dei
figli vengono ignorate.

## Vedi anche

- [`GridLayout` nel riferimento della libreria](../../../reference/navml/widgets/layout/grid_layout/grid_layout.md#gridlayout)
- [HorizontalLayout](horizontal-layout.md), [VerticalLayout](vertical-layout.md), [DockLayout](dock-layout.md),
  [StackLayout](stack-layout.md)
- [Finestre di dialogo e controlli](../09-dialogs-and-controls.md#layout)
