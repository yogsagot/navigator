<!-- source: ff1567019586 -->
# ChoiceLine

Տող, որի մեջ ընտրում են, բայց երբեք չեն գրում․ նրա տեքստը կարող է գալ միայն հաստատուն ցուցակից, որը բացում է կողքի `▐↓▌` կոճակը։ Այն [InputLine](input-line.md)-ի տեսքն ունի և նրա պես է ֆոկուս ստանում, այնպես որ վրիպակ հնարավոր չէ։ Երկխոսության պատուհանների մեծ մասն այն օգտագործում է [ChoiceField](choice-field.md)-ի միջոցով, որն ավելացնում է մակագրությունը և կոճակը։

![Ընտրության տող՝ «root» արժեքով և ցուցակը բացող կոճակով](../../en/widgets/shots/choice-line.svg)

## Նշագրման մեջ

Ցուցակը պատկանում է կոճակին՝ `History`, որին տրված է `choices` և որը կապված է տողի հետ․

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

## Python-ում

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

`owner.drop()`-ը ցուցակը բացում է կոդից, `owner.value`-ն ընտրությունն է։

## Հատկություններ

`ChoiceLine`-ը [InputLine](input-line.md)-ի հատկություններին ոչ մի հատկություն չի ավելացնում․ `value`-ն տեքստն է՝ կոճակի `choices`-ից մեկը կամ այն, ինչով այն նախապես լրացվել է։ Ցուցակը կապված `History`-ի `choices`-ն է։

## Ստեղներ

| Ստեղն | Ինչ է անում |
|---|---|
| Ցանկացած ստեղն, բացի ստորև նշվածներից, ներառյալ Enter-ը | Բացում է ցուցակը․ տպվող ստեղնը նաև սկսում է նրա որոնումը, այնպես որ `ro`-ն հասնում է `root`-ին |
| Tab, Shift+Tab, Esc, Alt+տառ | Թողնվում են երկխոսության պատուհանին |
| Up, Down | Թողնվում են երկխոսության պատուհանին |

Մկնիկով սեղմումը նույնպես բացում է ցուցակը, տեղադրումը (paste) մերժվում է։ Բացված ցուցակում Enter-ը կամ կրկնակի սեղմումը վերցնում է գրառումը, իսկ Esc-ը տողը թողնում է այնպես, ինչպես էր։

## Տե՛ս նաև

- [`ChoiceLine` գրադարանի տեղեկատուում](../../../reference/navml/widgets/dialog/choice_line/choice_line.md#choiceline)
- [ChoiceField](choice-field.md), [HistoryList](history-list.md), [DropDown](drop-down.md)
- [Երկխոսության պատուհաններ և կառավարման տարրեր](../09-dialogs-and-controls.md)
