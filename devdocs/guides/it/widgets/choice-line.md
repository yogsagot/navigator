<!-- source: ff1567019586 -->
# ChoiceLine

Una riga in cui si sceglie, mai si scrive: il suo testo può venire solo da un elenco fisso, che il pulsante `▐↓▌`
accanto fa scendere. Ha l'aspetto di una [InputLine](input-line.md) e prende il focus come lei, quindi un errore di
battitura non può capitare. La maggior parte delle finestre di dialogo la usa attraverso
[ChoiceField](choice-field.md), che aggiunge la didascalia e il pulsante.

![Una riga di scelta che contiene "root", con il suo pulsante a discesa](../../en/widgets/shots/choice-line.svg)

## Nel markup

L'elenco appartiene al pulsante, una `History` a cui si danno le `choices` e collegata alla riga:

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

## In Python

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

`owner.drop()` fa scendere l'elenco dal codice; `owner.value` è la scelta.

## Proprietà

`ChoiceLine` non aggiunge alcuna proprietà a quelle di [InputLine](input-line.md): `value` è il testo, una delle
`choices` del pulsante o quello con cui è stata inizializzata. L'elenco sono le `choices` della `History` collegata.

## Tasti

| Tasto | Cosa fa |
|---|---|
| Qualsiasi tasto tranne quelli qui sotto, Enter compreso | Fa scendere l'elenco; un tasto stampabile avvia anche la sua ricerca, così `ro` arriva su `root` |
| Tab, Shift+Tab, Esc, Alt+lettera | Lasciati alla finestra di dialogo |
| Up, Down | Lasciati alla finestra di dialogo |

Anche un clic fa scendere l'elenco; un incolla viene rifiutato. Nell'elenco aperto, Enter o un doppio clic prende la
voce ed Esc lascia la riga com'era.

## Vedi anche

- [`ChoiceLine` nel riferimento della libreria](../../../reference/navml/widgets/dialog/choice_line/choice_line.md#choiceline)
- [ChoiceField](choice-field.md), [HistoryList](history-list.md), [DropDown](drop-down.md)
- [Finestre di dialogo e controlli](../09-dialogs-and-controls.md)
