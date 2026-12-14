<!-- source: ff1567019586 -->
# ChoiceLine

Una línia que es tria, mai no s'hi escriu: el seu text només pot sortir d'una llista fixa, que desplega el botó `▐↓▌`
del costat. Té l'aspecte d'una [InputLine](input-line.md) i pren el focus com ella, de manera que no hi pot haver cap
error tipogràfic. La majoria de quadres de diàleg la fan servir a través de [ChoiceField](choice-field.md), que hi
afegeix el rètol i el botó.

![Una línia de selecció que conté «root», amb el seu botó per desplegar](../../en/widgets/shots/choice-line.svg)

## En marcatge

La llista pertany al botó, una `History` a la qual es donen `choices` i que està enllaçada amb la línia:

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

`owner.drop()` desplega la llista des del codi; `owner.value` és l'opció triada.

## Propietats

`ChoiceLine` no afegeix cap propietat a les de la [InputLine](input-line.md): `value` és el text, una de les
`choices` del botó o el valor amb què s'ha inicialitzat. La llista són les `choices` de la `History` enllaçada.

## Tecles

| Tecla | Què fa |
|---|---|
| Qualsevol tecla tret de les de sota, Enter inclosa | Desplega la llista; una tecla imprimible també n'inicia la cerca, de manera que `ro` va a parar a `root` |
| Tab, Shift+Tab, Esc, Alt+lletra | Es deixen al quadre de diàleg |
| Up, Down | Es deixen al quadre de diàleg |

Un clic també desplega la llista; s'hi refusa enganxar. A la llista desplegada, Enter o un doble clic prenen l'entrada
i Esc deixa la línia com estava.

## Vegeu també

- [`ChoiceLine` a la referència de la biblioteca](../../../reference/navml/widgets/dialog/choice_line/choice_line.md#choiceline)
- [ChoiceField](choice-field.md), [HistoryList](history-list.md), [DropDown](drop-down.md)
- [Quadres de diàleg i controls](../09-dialogs-and-controls.md)
