<!-- source: ff1567019586 -->
# ChoiceLine

Una línea en la que se elige, nunca se escribe: su texto solo puede venir de una lista fija, que despliega el botón
`▐↓▌` que tiene al lado. Se ve y toma el foco como una [InputLine](input-line.md), así que no puede haber una errata.
La mayoría de los cuadros de diálogo la usan a través de [ChoiceField](choice-field.md), que añade el título y el
botón.

![Una línea de elección con "root", junto a su botón de despliegue](../../en/widgets/shots/choice-line.svg)

## En el marcado

La lista pertenece al botón, un `History` al que se le dan `choices` y que se enlaza con la línea:

```nml
from navml.widgets.dialog.choice_line import ChoiceLine
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.history import History
from navml.widgets.dialog.label import Label

#: Give a file to another user.
OwnerDialog(Dialog):
    modal_width: 40
    modal_height: 8
    title: "Owner"

    Label:
        x: 2
        y: 2
        width: 8
        text: "~O~wner"
        link: owner

    ChoiceLine:
        id: owner
        x: 11
        y: 2
        width: 24

    History:
        x: 35
        y: 2
        width: 3
        height: 1
        link: owner
        choices: ["root", "daemon", "www-data", "nobody"]
```

## En Python

<!-- shot: 46x10 -->
```python
from navml.widgets.dialog.choice_line import ChoiceLine
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.history import History
from navml.widgets.dialog.label import Label


def example() -> Dialog:
    dialog = Dialog(title="Owner", modal_width=40, modal_height=8)
    owner = ChoiceLine(parent=dialog, x=11, y=2, width=24, value="root")
    History(parent=dialog, x=35, y=2, width=3, height=1, link=owner,
            choices=["root", "daemon", "www-data", "nobody"])
    Label(parent=dialog, x=2, y=2, width=8, text="~O~wner", link=owner)
    return dialog
```

`owner.drop()` despliega la lista desde el código; `owner.value` es lo elegido.

## Propiedades

`ChoiceLine` no añade ninguna propiedad a las de [InputLine](input-line.md): `value` es el texto, uno de los
`choices` del botón o el valor con que se inicializó. La lista es el `choices` del `History` enlazado.

## Teclas

| Tecla | Qué hace |
|---|---|
| Cualquier tecla salvo las de abajo, Enter incluida | Despliega la lista; una tecla imprimible además inicia su búsqueda, así que `ro` llega a `root` |
| Tab, Shift+Tab, Esc, Alt+letra | Se dejan al cuadro de diálogo |
| Up, Down | Se dejan al cuadro de diálogo |

Un clic también despliega la lista; un pegado se rechaza. En la lista desplegada, Enter o un doble clic toma la
entrada y Esc deja la línea como estaba.

## Véase también

- [`ChoiceLine` en la referencia de la biblioteca](../../../reference/navml/widgets/dialog/choice_line/choice_line.md#choiceline)
- [ChoiceField](choice-field.md), [HistoryList](history-list.md), [DropDown](drop-down.md)
- [Cuadros de diálogo y controles](../09-dialogs-and-controls.md)
