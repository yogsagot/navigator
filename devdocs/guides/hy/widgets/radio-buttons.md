<!-- source: 6d035ea79436 -->
# RadioButtons

Ընտրությունների սյունակ, որոնցից ճիշտ մեկն է վերցված. Turbo Vision-ի `TRadioButtons`-ը։ Նրա `value`-ն վերցվածի ինդեքսն է։ [Cluster](cluster.md) է, ինչպես [CheckBoxes](check-boxes.md)-ը։

![Երեք ռադիո կոճակ երկխոսության պատուհանում, երկրորդը վերցված](../../en/widgets/shots/radio-buttons.svg)

## Նշագրման մեջ

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.radio_buttons import RadioButtons

#: How to sort.
SortDialog(Dialog):
    modal_width: 36
    modal_height: 10
    title: "Sort"

    Label:
        x: 2
        y: 2
        width: 10
        text: "~S~ort by"
        link: order

    RadioButtons:
        id: order
        x: 13
        y: 2
        height: 3
        anchors:
            right: 2
        items: ["~N~ame", "Si~z~e", "~D~ate"]
```

## Python-ում

<!-- shot: 42x12 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.radio_buttons import RadioButtons


def example() -> Dialog:
    dialog = Dialog(title="Sort", modal_width=36, modal_height=10)
    order = RadioButtons(parent=dialog, x=13, y=2, width=21, height=3,
                         items=["~N~ame", "Si~z~e", "~D~ate"], value=1)
    Label(parent=dialog, x=2, y=2, width=10, text="~S~ort by", link=order)
    return dialog
```

Կարդացեք պատասխանը որպես ինդեքս կամ որպես նրա մակագրություն.

```python
from navml.widgets.dialog.radio_buttons import RadioButtons

order = RadioButtons(items=["~N~ame", "Si~z~e", "~D~ate"], value=2)
assert order.value == 2 and order.choice == "Date"
```

## Հատկություններ

| Հատկություն | Լռելյայն | Ինչ է այն |
|---|---|---|
| `items` | `[]` | Մակագրությունները, յուրաքանչյուրը՝ ըստ ցանկության `~A~` տառով։ |
| `value` | `0` | Վերցված տարրի ինդեքսը։ |
| `sel` | `0` | Տարրը, որի վրա է ստեղնաշարը. այստեղ այն շարժելը վերցնում է նաև տարրը։ |
| `enable_mask` | `-1` | Տարրերը, որոնք կարելի է վերցնել, յուրաքանչյուրը մեկ բիթ. մաքրված բիթը տարրը մոխրագույն է դարձնում։ |
| `tooltips` | `[]` | Յուրաքանչյուր տարրի հուշումը (tooltip)՝ `items`-ին համապատասխան։ |
| `choice` | | Վերցված մակագրությունը՝ առանց իր `~` նշանի (միայն կարդալու)։ |

`height`-ի տեղավորածից ավելի շատ շարքերը շարունակվում են մեկ այլ սյունակում։

## Ստեղներ

| Ստեղն | Ինչ է անում |
|---|---|
| Up, Down, Home, End | Շարժվել և վերցնել այն տարրը, որին տեղափոխվել եք |
| Left, Right | Հաջորդ սյունակը, երբ դրանք մի քանիսն են |
| Space | Վերցնել տարրը |
| Alt+տառ, տառ | Վերցնել այն տարրը, որի մակագրությունը նշում է այն |

Սեղմումը վերցնում է ցուցիչի տակի տարրը։

## Տե՛ս նաև

- [`RadioButtons` գրադարանի տեղեկատուում](../../../reference/navml/widgets/dialog/radio_buttons/radio_buttons.md#radiobuttons)
- [CheckBoxes](check-boxes.md), [ChoiceField](choice-field.md), [Cluster](cluster.md)
- [Երկխոսության պատուհաններ և կառավարման տարրեր](../09-dialogs-and-controls.md)
