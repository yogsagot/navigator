<!-- source: ff1567019586 -->
# ChoiceLine

Redak u koji se bira, a nikad ne tipka: tekst mu može doći samo sa stalnog popisa, koji otvara gumb `▐↓▌` pokraj
njega. Izgleda i prima fokus kao [InputLine](input-line.md), pa se tipfeler ne može dogoditi. Većina dijaloških
okvira koristi ga kroz [ChoiceField](choice-field.md), koji dodaje natpis i gumb.

![Redak izbora s vrijednošću „root“ i njegovim gumbom za otvaranje popisa](../../en/widgets/shots/choice-line.svg)

## U označavanju

Popis pripada gumbu, `History` koji ima `choices` i povezan je s retkom:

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

## U Pythonu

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

`owner.drop()` otvara popis iz koda; `owner.value` je izbor.

## Svojstva

`ChoiceLine` ne dodaje nijedno svojstvo onima klase [InputLine](input-line.md): `value` je tekst, jedan od gumbovih
`choices` ili ono čime je dobio početnu vrijednost. Popis je `choices` povezanog `History`.

## Tipke

| Tipka | Što radi |
|---|---|
| Bilo koja tipka osim ovih dolje, uključujući Enter | Otvara popis; ispisiva tipka pokreće i njegovo pretraživanje, pa `ro` dolazi na `root` |
| Tab, Shift+Tab, Esc, Alt+slovo | Prepuštene dijaloškom okviru |
| Up, Down | Prepuštene dijaloškom okviru |

Klik također otvara popis; lijepljenje se odbija. U otvorenom popisu Enter ili dvoklik preuzima stavku, a Esc
ostavlja redak kakav je bio.

## Vidi također

- [`ChoiceLine` u referentnom priručniku knjižnice](../../../reference/navml/widgets/dialog/choice_line/choice_line.md#choiceline)
- [ChoiceField](choice-field.md), [HistoryList](history-list.md), [DropDown](drop-down.md)
- [Dijaloški okviri i kontrole](../09-dialogs-and-controls.md)
