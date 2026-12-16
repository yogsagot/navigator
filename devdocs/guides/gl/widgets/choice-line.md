<!-- source: ff1567019586 -->
# ChoiceLine

Unha liña na que se escolle, nunca na que se escribe: o seu texto só pode vir dunha lista fixa, que desprega o botón
`▐↓▌` que ten ao lado. Ten o aspecto dunha [InputLine](input-line.md) e toma o foco coma ela, así que non pode haber
erros de tecleo. A maioría das caixas de diálogo úsana a través de [ChoiceField](choice-field.md), que engade o
rótulo e o botón.

![Unha liña de escolla que contén "root", co seu botón para despregar](../../en/widgets/shots/choice-line.svg)

## En marcado

A lista pertence ao botón, un `History` ao que se lle dan `choices` e que se liga á liña:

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

`owner.drop()` desprega a lista desde o código; `owner.value` é a escolla.

## Propiedades

`ChoiceLine` non engade ningunha propiedade ás de [InputLine](input-line.md): `value` é o texto, un dos `choices` do
botón ou o valor co que se inicializou. A lista son os `choices` do `History` ligado.

## Teclas

| Tecla | Que fai |
|---|---|
| Calquera tecla agás as de embaixo, Enter incluída | Desprega a lista; unha tecla imprimible tamén inicia a súa busca, así que `ro` chega a `root` |
| Tab, Shift+Tab, Esc, Alt+letra | Quedan para a caixa de diálogo |
| Up, Down | Quedan para a caixa de diálogo |

Un clic tamén desprega a lista; pegar texto rexéitase. Na lista despregada, Enter ou un dobre clic toman a entrada e
Esc deixa a liña como estaba.

## Vexa tamén

- [`ChoiceLine` na referencia da biblioteca](../../../reference/navml/widgets/dialog/choice_line/choice_line.md#choiceline)
- [ChoiceField](choice-field.md), [HistoryList](history-list.md), [DropDown](drop-down.md)
- [Caixas de diálogo e controis](../09-dialogs-and-controls.md)
