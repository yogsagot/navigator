<!-- source: ab11515117ab -->
# CheckBoxes

Իրարից անկախ միացված/անջատված նշատուփերի սյունակ՝ Turbo Vision-ի `TCheckBoxes`-ը։ Նրա `value` արժեքը մեկ թիվ է՝ յուրաքանչյուր տարրի համար մեկ բիթ, այնպես որ երեք նշատուփ, որոնցից նշված են առաջինը և վերջինը, տալիս են `0b101`։ Սա [Cluster](cluster.md) է, ինչպես [RadioButtons](radio-buttons.md)-ը։

![Երեք նշատուփ երկխոսության պատուհանում․ առաջինը և վերջինը նշված են, մեջտեղինը՝ խառը վիճակում](../../en/widgets/shots/check-boxes.svg)

## Նշագրման մեջ

```nml
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog

#: How to copy.
CopyOptions(Dialog):
    modal_width: 40
    modal_height: 10
    title: "Copy"

    CheckBoxes:
        id: options
        x: 2
        y: 2
        height: 3
        anchors:
            right: 2
        items: ["Copy ~a~ccess rights", "Follow ~l~inks", "~V~erify the copy"]
        tooltips: ["Keep the files' modes and owners", "", "Read each file back after writing it"]
```

Նշումները նախապես տվեք Python-ից՝ որպես թիվ՝ `dialog.options.value = 0b101`։

## Python-ում

<!-- shot: 46x12 -->
```python
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog


def example() -> Dialog:
    dialog = Dialog(title="Copy", modal_width=40, modal_height=10)
    CheckBoxes(parent=dialog, x=2, y=2, width=36, height=3,
               items=["Copy ~a~ccess rights", "Follow ~l~inks", "~V~erify the copy"],
               value=0b101, mixed=0b010)
    return dialog
```

Հետ կարդացեք ըստ բիթի կամ ըստ մակագրության․

```python
from navml.widgets.dialog.check_boxes import CheckBoxes

options = CheckBoxes(items=["Copy ~a~ccess rights", "Follow ~l~inks"], value=0b01)
assert options.chosen(0) and not options.chosen(1)
assert options.checked == ("Copy access rights",)
```

`mixed` հատկությունը նշատուփը ցույց է տալիս `[?]` տեսքով՝ ոչ միացված, ոչ անջատված․ դա մեկ երկխոսության պատուհան է մի քանի բանի համար, որոնք իրար հետ չեն համընկնում։ Այդպիսի բիթը `value`-ում անջատված է։ Սեղմումը այն դարձնում է միացված, իսկ `tristate`-ում նշված բիթը կարող է նորից վերադառնալ `[?]` վիճակին։

## Հատկություններ

| Հատկություն | Լռելյայն | Ինչ է այն |
|---|---|---|
| `items` | `[]` | Մակագրությունները, յուրաքանչյուրը՝ ըստ ցանկության `~A~` տառով։ |
| `value` | `0` | Նշված նշատուփերը՝ *i*-րդ բիթը *i*-րդ տարրի համար։ |
| `mixed` | `0` | `[?]` տեսքով ցուցադրվող նշատուփերը։ |
| `tristate` | `0` | Նշատուփերը, որոնք սեղմումը կարող է վերադարձնել `[?]` վիճակին։ |
| `sel` | `0` | Տարրը, որի վրա է ստեղնաշարը․ այն տեղափոխելը ոչինչ չի նշում։ |
| `enable_mask` | `-1` | Տարրերը, որոնք կարելի է փոխել, յուրաքանչյուրին՝ մեկ բիթ․ զրոյացված բիթը տարրը մոխրագույն է դարձնում։ |
| `tooltips` | `[]` | Յուրաքանչյուր տարրի հուշումը (tooltip)՝ `items`-ին համապատասխան։ |
| `checked` | | Նշված մակագրությունները՝ առանց `~` նշանների (միայն կարդալու համար)։ |

`height`-ից ավելի շարքերը շարունակվում են հաջորդ սյունակում։ Նշանները հետևում են հավելվածի `--marks` դրոշին (`[X]`, `[■]`...) կամ `look` ոճի հատկությանը։

## Ստեղներ

| Ստեղն | Ինչ է անում |
|---|---|
| Up, Down, Home, End | Տեղափոխվում է տարրերի միջև |
| Left, Right | Հաջորդ սյունակը, երբ դրանք մի քանիսն են |
| Space | Նշում կամ հանում է տարրի նշումը |
| Alt+տառ, տառ | Նշում կամ հանում է այն տարրի նշումը, որի մակագրությունը նշում է այդ տառը |

Մկնիկով սեղմումը նշում է ցուցիչի տակ գտնվող տարրը։

## Տե՛ս նաև

- [`CheckBoxes` գրադարանի տեղեկատուում](../../../reference/navml/widgets/dialog/check_boxes/check_boxes.md#checkboxes)
- [RadioButtons](radio-buttons.md), [Cluster](cluster.md), [GroupBox](group-box.md)
- [Երկխոսության պատուհաններ և կառավարման տարրեր](../09-dialogs-and-controls.md)
