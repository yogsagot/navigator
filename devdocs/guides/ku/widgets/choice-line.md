<!-- source: ff1567019586 -->
# ChoiceLine

Rêzek ku tê de tê hilbijartin, qet nayê nivîsandin: nivîsa wê tenê dikare ji lîsteyeke sabît were, ya ku bişkojka
`▐↓▌` li kêleka wê dadixe. Ew wek [InputLine](input-line.md)-ê xuya dike û fokusê wek wê digire, ji ber vê yekê
xeletiya nivîsandinê nabe. Piraniya diyalogan wê bi rêya [ChoiceField](choice-field.md) bi kar tînin, ku sernav û
bişkojkê lê zêde dike.

![Rêzeke hilbijartinê ku "root" tê de ye, bi bişkojka xwe ya daxistinê](../../en/widgets/shots/choice-line.svg)

## Di nîşankirinê de

Lîste ya bişkojkê ye, `History`-yek ku `choices` jê re hatine dayîn û bi rêzê ve girêdayî ye:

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

## Di Python-ê de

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

`owner.drop()` lîsteyê ji kodê dadixe; `owner.value` hilbijartin e.

## Taybetmendî

`ChoiceLine` tu taybetmendiyê li yên [InputLine](input-line.md)-ê zêde nake: `value` nivîs e, yek ji `choices`-ên
bişkojkê an ya ku pê hatiye destpêkirin. Lîste `choices`-ên `History`-ya girêdayî ye.

## Bişkojk

| Bişkojk | Çi dike |
|---|---|
| Her bişkojk ji bilî yên li jêr, Enter jî tê de | Lîsteyê dadixe; bişkojkeke çapkirî lêgerîna wê jî dide destpêkirin, ji ber vê yekê `ro` digihîje `root` |
| Tab, Shift+Tab, Esc, Alt+tîp | Ji diyalogê re têne hiştin |
| Up, Down | Ji diyalogê re têne hiştin |

Tikandinek jî lîsteyê dadixe; pêvekirin nayê qebûlkirin. Di lîsteya daxistî de, Enter an du tikandin hêmanê digire û
Esc rêzê wek ku bû dihêle.

## Binêre jî

- [`ChoiceLine` di referansa pirtûkxaneyê de](../../../reference/navml/widgets/dialog/choice_line/choice_line.md#choiceline)
- [ChoiceField](choice-field.md), [HistoryList](history-list.md), [DropDown](drop-down.md)
- [Diyalog û kontrol](../09-dialogs-and-controls.md)
