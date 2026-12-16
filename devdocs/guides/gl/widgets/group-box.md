<!-- source: 9e5d10a7bc22 -->
# GroupBox

Un marco simple con título arredor de controis relacionados, como debuxaba as súas caixas a *Información do sistema*
de DOS Navigator: a vista con marco de Turbo Vision cunha etiqueta na súa liña superior. Nunca toma o teclado; tómano
os controis de dentro.

![Unha caixa de grupo titulada Options arredor de dúas caixas de verificación](../../en/widgets/shots/group-box.svg)

## En marcado

Os fillos colócanse nas coordenadas propias da caixa; o marco ocupa a fila e a columna exteriores de cada lado, así que
a primeira cela libre é `x: 1`, `y: 1`.

```nml
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.group_box import GroupBox

#: Choose how to search.
SearchDialog(Dialog):
    modal_width: 40
    modal_height: 10
    title: "Search"

    GroupBox:
        x: 2
        y: 2
        height: 4
        anchors:
            right: 2
        title: "~O~ptions"

        CheckBoxes:
            id: options
            x: 1
            y: 1
            height: 2
            anchors:
                right: 1
            items: ["~C~ase sensitive", "~W~hole words"]
```

## En Python

<!-- shot: 44x12 -->
```python
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.group_box import GroupBox


def example() -> Dialog:
    dialog = Dialog(title="Search", modal_width=40, modal_height=10)
    box = GroupBox(parent=dialog, x=2, y=2, width=36, height=4, title="~O~ptions")
    CheckBoxes(parent=box, x=1, y=1, width=34, height=2, items=["~C~ase sensitive", "~W~hole words"])
    return dialog
```

## Propiedades

| Propiedade | Por defecto | Que é |
|---|---|---|
| `title` | `""` | O rótulo no bordo superior, dúas celas para dentro, cun espazo en branco a cada lado; un tramo `~A~` debúxase na cor de atallo. Baleiro: sen rótulo. |

| Propiedade de estilo | Por defecto | Que é |
|---|---|---|
| `border` | `single` | Os caracteres do marco: un dos xogos de caracteres de caixa (`single`, `double`...). |

As súas partes son `title` e `shortcut`, para que unha folla de estilos colore o rótulo e a súa letra resaltada.

## Vexa tamén

- [`GroupBox` na referencia da biblioteca](../../../reference/navml/widgets/dialog/group_box/group_box.md#groupbox)
- [Dialog](dialog.md), [CheckBoxes](check-boxes.md), [RadioButtons](radio-buttons.md)
- [Follas de estilos](../06-stylesheets.md)
