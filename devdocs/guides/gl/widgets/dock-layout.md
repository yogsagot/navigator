<!-- source: c47ab470ac06 -->
# DockLayout

Os fillos acoplados contra os bordos, e o que quede no medio, enchido. Cada fillo indica onde coa súa indicación de
estilo `dock` e canto de groso co seu `basis`. Non pinta nada por si mesmo; aquí contén dúas listas e dúas liñas de
texto nunha caixa de diálogo.

![Unha caixa de diálogo cunha liña acoplada arriba, outra abaixo, unha lista á esquerda e unha lista que enche o resto](../../en/widgets/shots/dock-layout.svg)

## En marcado

As indicacións van no bloque `style:` do fillo. Os fillos dos bordos recortan as súas franxas do que queda na orde
en que aparecen, así que o primeiro `top` é o de máis arriba e un `left` despois del comeza debaixo del.

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.list_viewer import ListViewer
from navml.widgets.dialog.static_text import StaticText
from navml.widgets.layout.dock_layout import DockLayout

#: A browser: folders on the left, their files filling the rest.
BrowseDialog(Dialog):
    modal_width: 50
    modal_height: 15
    title: "Browse"
    buttons: "ok"

    DockLayout:
        x: 2
        y: 2
        width: 46
        height: 8

        StaticText:
            text: "/home/user"
            style:
                dock: top
                basis: 1

        StaticText:
            text: "3 folders, 4 files"
            style:
                dock: bottom
                basis: 1

        ListViewer:
            id: folders
            items: ["bin", "docs", "src"]
            style:
                dock: left
                basis: 14

        ListViewer:
            id: files
            items: ["LICENSE", "Makefile", "README.md", "setup.cfg"]
```

## En Python

As mesmas indicacións danse con `merge_style`, cun mapeamento ou cunha cadea de declaracións:

<!-- shot: 56x17 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.list_viewer import ListViewer
from navml.widgets.dialog.static_text import StaticText
from navml.widgets.layout.dock_layout import DockLayout


def example() -> Dialog:
    dialog = Dialog(title="Browse", buttons="ok", modal_width=50, modal_height=15)
    dock = DockLayout(parent=dialog, x=2, y=2, width=46, height=8)
    path = StaticText(parent=dock, text="/home/user")
    path.merge_style({"dock": "top", "basis": 1})
    count = StaticText(parent=dock, text="3 folders, 4 files")
    count.merge_style("dock: bottom; basis: 1")
    folders = ListViewer(parent=dock, items=["bin", "docs", "src"])
    folders.merge_style({"dock": "left", "basis": 14})
    ListViewer(parent=dock, items=["LICENSE", "Makefile", "README.md", "setup.cfg"])  # fills the rest
    return dialog
```

## Indicacións, lidas de cada fillo

| Indicación | Por defecto | Que é |
|---|---|---|
| `dock` | `fill` | `top`, `bottom`, `left`, `right`, `fill` ou `none`. |
| `basis` | `0` | O grosor do fillo contra o seu bordo: filas para `top` e `bottom`, columnas para `left` e `right`. |

- Todo fillo `fill` recibe **o mesmo** rectángulo sobrante, así que varios deles son capas, os posteriores pintados
  sobre os anteriores; colócanse despois de todos os bordos, sexa cal sexa o lugar que ocupen entre os fillos.
- `none` deixa a xeometría do fillo tal como está: para algo que flota sobre o resto.
- Un fillo oculto non recibe franxa, e os demais ocupan o seu espazo.

A disposición non ten propiedades propias.

## Vexa tamén

- [`DockLayout` na referencia da biblioteca](../../../reference/navml/widgets/layout/dock_layout/dock_layout.md#docklayout)
- [StackLayout](stack-layout.md), [HorizontalLayout](horizontal-layout.md), [VerticalLayout](vertical-layout.md),
  [GridLayout](grid-layout.md)
- [Caixas de diálogo e controis](../09-dialogs-and-controls.md#disposicións)
