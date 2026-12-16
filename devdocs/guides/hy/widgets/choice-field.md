<!-- source: 5cc31465d886 -->
# ChoiceField

Մակագրություն, [ChoiceLine](choice-line.md) և `▐↓▌` կոճակը, որը բացում է ընտրությունների ցուցակը, մեկ շարքում. [Field](field.md), որի արժեքը կարող է լինել միայն հաստատուն ցուցակի տարրերից մեկը։ Միայն նշագրում է՝ երեքից բաղկացած `HorizontalLayout`։

![Երկու ընտրության դաշտ երկխոսության պատուհանում՝ սեփականատեր «root» և խումբ «staff»](../../en/widgets/shots/choice-field.svg)

## Նշագրման մեջ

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

## Python-ում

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

`value` և `choices` հատկությունները տողի և կոճակի հատկությունների այլանուններն են, այնպես որ կանչողը երբեք ներս չի մտնում. `dialog.owner.value`։ Այլանունը հասնում է իր թիրախին միայն այն բանից հետո, երբ դաշտը կառուցել է իր զավակները, ուստի դրանք նշանակեք դաշտը ստեղծելուց հետո, ոչ թե որպես կոնստրուկտորի անվանված արգումենտներ։

## Հատկություններ

| Հատկություն | Լռելյայն | Ինչ է այն |
|---|---|---|
| `label_text` | `""` | Մակագրությունը՝ մեկ `~A~` տառով, որը ֆոկուսը տալիս է տողին։ |
| `label_width` | `12` | Սյունակները, որ մակագրությունը զբաղեցնում է տողից առաջ։ |
| `value` | `""` | Տողի տեքստը. `choices`-ից մեկը կամ այն, ինչով այն սկզբնավորվել է։ |
| `choices` | `[]` | Այն, ինչ բացում է կոճակը։ |
| `key` | `""` | Ինչ է այն խմբագրում՝ անունով, այն էջի համար, որը սկզբնավորում և հավաքում է իր դաշտերը։ |

Այն մեկ տող բարձրություն ունի. նրա տակ մի գրեք `height: 1`։ Զավակներն են `caption`, `entry` և `history`։

## Ստեղներ

Ինչպես [ChoiceLine](choice-line.md)-ում. Tab-ից, Shift+Tab-ից, Esc-ից, Up-ից, Down-ից և Alt+տառից բացի ցանկացած ստեղն բացում է ցուցակը, իսկ տպվող ստեղնը որոնում է նրանում։ Alt-ը և մակագրության տառը ստեղնաշարը տեղափոխում են տող։

## Տե՛ս նաև

- [`ChoiceField` գրադարանի տեղեկատուում](../../../reference/navml/widgets/dialog/choice_field/choice_field.md#choicefield)
- [ChoiceLine](choice-line.md), [Field](field.md), [DropDown](drop-down.md)
- [Երկխոսության պատուհաններ և կառավարման տարրեր](../09-dialogs-and-controls.md)
