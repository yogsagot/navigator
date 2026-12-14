<!-- source: ff1567019586 -->
# ChoiceLine

Řádek, do kterého se vybírá, nikdy nepíše: jeho text může pocházet jen z pevného seznamu, který rozbalí tlačítko
`▐↓▌` vedle něj. Vypadá a přebírá fokus jako [InputLine](input-line.md), takže překlep nemůže nastat. Většina
dialogových oken ho používá prostřednictvím [ChoiceField](choice-field.md), který přidá popisek a tlačítko.

![Řádek výběru s hodnotou „root“ a tlačítkem pro rozbalení](../../en/widgets/shots/choice-line.svg)

## Ve značkování

Seznam patří tlačítku, objektu `History`, který dostane `choices` a je propojen s řádkem:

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

`owner.drop()` rozbalí seznam z kódu; `owner.value` je provedená volba.

## Vlastnosti

`ChoiceLine` nepřidává k vlastnostem [InputLine](input-line.md) žádnou: `value` je text, jedna z položek `choices`
tlačítka nebo to, čím byl řádek předvyplněn. Seznam tvoří `choices` propojeného `History`.

## Klávesy

| Klávesa | Co dělá |
|---|---|
| Jakákoli klávesa kromě níže uvedených, včetně Enter | Rozbalí seznam; tisknutelná klávesa v něm navíc začne hledat, takže `ro` skončí na `root` |
| Tab, Shift+Tab, Esc, Alt+písmeno | Ponechány dialogovému oknu |
| Up, Down | Ponechány dialogovému oknu |

Seznam rozbalí i kliknutí; vložení ze schránky je odmítnuto. V rozbaleném seznamu Enter nebo dvojklik převezme
položku a Esc ponechá řádek, jak byl.

## Viz také

- [`ChoiceLine` v referenční příručce knihovny](../../../reference/navml/widgets/dialog/choice_line/choice_line.md#choiceline)
- [ChoiceField](choice-field.md), [HistoryList](history-list.md), [DropDown](drop-down.md)
- [Dialogová okna a ovládací prvky](../09-dialogs-and-controls.md)
