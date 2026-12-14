<!-- source: ff1567019586 -->
# ChoiceLine

Vrstica, v katero se izbira, nikoli tipka: njeno besedilo lahko pride le s stalnega seznama, ki ga spusti gumb
`▐↓▌` ob njej. Videti je kot [InputLine](input-line.md) in tako tudi prevzema fokus, zato tipkarska napaka ni
mogoča. Večina pogovornih oken jo uporablja prek [ChoiceField](choice-field.md), ki doda napis in gumb.

![Izbirna vrstica z vrednostjo „root“ in njenim gumbom za spuščanje seznama](../../en/widgets/shots/choice-line.svg)

## V oznakah

Seznam pripada gumbu, gradniku `History`, ki dobi `choices` in je povezan z vrstico:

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

## V Pythonu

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

`owner.drop()` spusti seznam iz kode; `owner.value` je izbira.

## Lastnosti

`ChoiceLine` lastnostim razreda [InputLine](input-line.md) ne doda nobene: `value` je besedilo, ena od gumbovih
`choices` ali vrednost, s katero je bila vrstica nastavljena. Seznam so `choices` povezanega gradnika `History`.

## Tipke

| Tipka | Kaj naredi |
|---|---|
| Katera koli tipka razen spodnjih, tudi Enter | Spusti seznam; tipka z znakom začne tudi iskanje v njem, zato `ro` pristane na `root` |
| Tab, Shift+Tab, Esc, Alt+črka | Prepuščene pogovornemu oknu |
| Up, Down | Prepuščene pogovornemu oknu |

Seznam spusti tudi klik; lepljenje je zavrnjeno. V spuščenem seznamu Enter ali dvoklik vzame vnos, Esc pa pusti
vrstico takšno, kot je bila.

## Glejte tudi

- [`ChoiceLine` v referenčnem priročniku knjižnice](../../../reference/navml/widgets/dialog/choice_line/choice_line.md#choiceline)
- [ChoiceField](choice-field.md), [HistoryList](history-list.md), [DropDown](drop-down.md)
- [Pogovorna okna in kontrolniki](../09-dialogs-and-controls.md)
