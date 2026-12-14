<!-- source: ff1567019586 -->
# ChoiceLine

Een regel waarin wordt gekozen, nooit getypt: de tekst kan alleen uit een vaste lijst komen, die de knop `▐↓▌` ernaast openklapt. Hij ziet eruit als een [InputLine](input-line.md) en krijgt de focus net zo, zodat een tikfout onmogelijk is. De meeste dialoogvensters gebruiken hem via [ChoiceField](choice-field.md), dat het opschrift en de knop toevoegt.

![Een keuzeregel met "root", met zijn knop om de lijst open te klappen](../../en/widgets/shots/choice-line.svg)

## In opmaak

De lijst hoort bij de knop, een `History` die `choices` krijgt en aan de regel is gekoppeld:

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

`owner.drop()` klapt de lijst vanuit code open; `owner.value` is de keuze.

## Eigenschappen

`ChoiceLine` voegt geen eigenschap toe aan die van [InputLine](input-line.md): `value` is de tekst, een van de `choices` van de knop of waarmee hij gevuld werd. De lijst is de `choices` van de gekoppelde `History`.

## Toetsen

| Toets | Wat het doet |
|---|---|
| Elke toets behalve de onderstaande, Enter inbegrepen | Klapt de lijst open; een afdrukbare toets begint ook de zoekactie erin, zodat `ro` op `root` uitkomt |
| Tab, Shift+Tab, Esc, Alt+letter | Overgelaten aan het dialoogvenster |
| Up, Down | Overgelaten aan het dialoogvenster |

Een klik klapt de lijst ook open; plakken wordt geweigerd. In de opengeklapte lijst neemt Enter of een dubbelklik het item over en laat Esc de regel zoals hij was.

## Zie ook

- [`ChoiceLine` in de bibliotheekreferentie](../../../reference/navml/widgets/dialog/choice_line/choice_line.md#choiceline)
- [ChoiceField](choice-field.md), [HistoryList](history-list.md), [DropDown](drop-down.md)
- [Dialoogvensters en besturingselementen](../09-dialogs-and-controls.md)
