<!-- source: 5cc31465d886 -->
# ChoiceField

Una didascalia, una [ChoiceLine](choice-line.md) e il pulsante `▐↓▌` che ne apre le scelte, in una sola riga: un
[Field](field.md) il cui valore può essere soltanto uno di un elenco fisso. Solo markup, un `HorizontalLayout` di tre
widget.

![Due campi a scelta in una finestra di dialogo, proprietario "root" e gruppo "staff"](../../en/widgets/shots/choice-field.svg)

## Nel markup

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

## In Python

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

`value` e `choices` sono alias di quelli della riga e del pulsante, così chi chiama non deve mai frugare all'interno:
`dialog.owner.value`. Un alias raggiunge il suo bersaglio solo quando il campo ha costruito i suoi figli, quindi
assegnali dopo averlo costruito, non come argomenti keyword del costruttore.

## Proprietà

| Proprietà | Predefinito | Che cos'è |
|---|---|---|
| `label_text` | `""` | La didascalia, con una lettera `~A~` che dà il focus alla riga. |
| `label_width` | `12` | Le colonne che la didascalia occupa prima della riga. |
| `value` | `""` | Il testo nella riga: uno di `choices`, o il valore con cui è stata inizializzata. |
| `choices` | `[]` | Ciò che il pulsante fa scendere. |
| `key` | `""` | Ciò che modifica, per nome, per una pagina che inizializza e raccoglie i propri campi. |

È alto una riga; non scrivere `height: 1` sotto di esso. I figli sono `caption`, `entry` e `history`.

## Tasti

Come quelli di [ChoiceLine](choice-line.md): ogni tasto tranne Tab, Shift+Tab, Esc, Up, Down e Alt+lettera apre
l'elenco, e uno stampabile vi cerca. Alt e la lettera della didascalia portano la tastiera nella riga.

## Vedi anche

- [`ChoiceField` nel riferimento della libreria](../../../reference/navml/widgets/dialog/choice_field/choice_field.md#choicefield)
- [ChoiceLine](choice-line.md), [Field](field.md), [DropDown](drop-down.md)
- [Finestre di dialogo e controlli](../09-dialogs-and-controls.md)
