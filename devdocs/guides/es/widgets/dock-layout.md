<!-- source: c47ab470ac06 -->
# DockLayout

Hijos acoplados contra los bordes, y lo que queda en medio, ocupado. Cada hijo dice dónde con su indicación de estilo
`dock` y con qué grosor con su `basis`. No pinta nada por sí misma; aquí contiene dos listas y dos líneas de texto en
un diálogo.

![Un cuadro de diálogo con una línea acoplada arriba, otra abajo, una lista a la izquierda y una lista que ocupa el resto](../../en/widgets/shots/dock-layout.svg)

## En el marcado

Las indicaciones van en el bloque `style:` del hijo. Los hijos de borde recortan sus franjas de lo que queda en el
orden en que aparecen, así que el primer `top` es el de más arriba y un `left` posterior empieza por debajo de él.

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

Las mismas indicaciones se dan con `merge_style`, un diccionario o una cadena de declaraciones:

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

## Indicaciones, leídas de cada hijo

| Indicación | Predeterminado | Qué es |
|---|---|---|
| `dock` | `fill` | `top`, `bottom`, `left`, `right`, `fill` o `none`. |
| `basis` | `0` | El grosor del hijo contra su borde: filas para `top` y `bottom`, columnas para `left` y `right`. |

- Todos los hijos `fill` reciben **el mismo** rectángulo sobrante, así que varios de ellos son capas, los posteriores
  pintados sobre los anteriores; se colocan después de todos los bordes, en cualquier lugar que ocupen entre los hijos.
- `none` deja intacta la geometría del hijo: para algo que flota sobre el resto.
- Un hijo oculto no recibe franja, y los demás ocupan su espacio.

La disposición no tiene propiedades propias.

## Véase también

- [`DockLayout` en la referencia de la biblioteca](../../../reference/navml/widgets/layout/dock_layout/dock_layout.md#docklayout)
- [StackLayout](stack-layout.md), [HorizontalLayout](horizontal-layout.md), [VerticalLayout](vertical-layout.md),
  [GridLayout](grid-layout.md)
- [Cuadros de diálogo y controles](../09-dialogs-and-controls.md#disposiciones)
