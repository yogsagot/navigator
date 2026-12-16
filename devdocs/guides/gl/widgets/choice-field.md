<!-- source: 5cc31465d886 -->
# ChoiceField

Un rótulo, unha [ChoiceLine](choice-line.md) e o botón `▐↓▌` que desprega as súas opcións, nunha fila: un
[Field](field.md) cuxo valor só pode ser un dunha lista fixa. Só marcado, unha `HorizontalLayout` de tres.

![Dous campos de escolla nunha caixa de diálogo, propietario «root» e grupo «staff»](../../en/widgets/shots/choice-field.svg)

## En marcado

```nml
from navml.widgets.dialog.choice_field import ChoiceField
from navml.widgets.dialog.dialog import Dialog

#: Give a file to another user and group.
OwnerDialog(Dialog):
    modal_width: 44
    modal_height: 10
    title: "Owner"

    ChoiceField:
        id: owner
        y: 2
        anchors:
            left: 2
            right: 2
        label_text: "~O~wner"
        label_width: 8
        choices: ["root", "daemon", "www-data", "nobody"]

    ChoiceField:
        id: group
        y: 4
        anchors:
            left: 2
            right: 2
        label_text: "~G~roup"
        label_width: 8
        choices: ["root", "staff", "users"]
```

## En Python

<!-- shot: 50x12 -->
```python
from navml.widgets.dialog.choice_field import ChoiceField
from navml.widgets.dialog.dialog import Dialog


def example() -> Dialog:
    dialog = Dialog(title="Owner", modal_width=44, modal_height=10)
    owner = ChoiceField(parent=dialog, x=2, y=2, width=40, label_text="~O~wner", label_width=8)
    owner.choices = ["root", "daemon", "www-data", "nobody"]
    owner.value = "root"
    group = ChoiceField(parent=dialog, x=2, y=4, width=40, label_text="~G~roup", label_width=8)
    group.choices = ["root", "staff", "users"]
    group.value = "staff"
    return dialog
```

`value` e `choices` son alias dos da liña e do botón, así que quen o chama nunca ten que entrar dentro:
`dialog.owner.value`. Un alias só chega ao seu destino cando o campo xa construíu os seus fillos, así que asígneos
despois de construílo, non como argumentos por palabra clave do construtor.

## Propiedades

| Propiedade | Por defecto | Que é |
|---|---|---|
| `label_text` | `""` | O rótulo, cunha letra `~A~` que pon o foco na liña. |
| `label_width` | `12` | As columnas que ocupa o rótulo antes da liña. |
| `value` | `""` | O texto da liña: un de `choices`, ou aquilo co que se inicializou. |
| `choices` | `[]` | O que desprega o botón. |
| `key` | `""` | O que edita, polo nome, para unha páxina que inicializa e recolle os seus campos. |

Ten unha fila de alto; non escriba `height: 1` nel. Os fillos son `caption`, `entry` e `history`.

## Teclas

As de [ChoiceLine](choice-line.md): toda tecla agás Tab, Shift+Tab, Esc, Up, Down e Alt+letra desprega a lista, e
unha imprimible busca nela. Alt e a letra do rótulo poñen o teclado na liña.

## Vexa tamén

- [`ChoiceField` na referencia da biblioteca](../../../reference/navml/widgets/dialog/choice_field/choice_field.md#choicefield)
- [ChoiceLine](choice-line.md), [Field](field.md), [DropDown](drop-down.md)
- [Caixas de diálogo e controis](../09-dialogs-and-controls.md)
