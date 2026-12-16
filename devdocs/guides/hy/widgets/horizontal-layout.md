<!-- source: c5561b764015 -->
# HorizontalLayout

Զավակները կողք կողքի՝ ձախից աջ, յուրաքանչյուրը դասավորության բարձրությամբ։ Դասավորությունն ինքն է հաշվում յուրաքանչյուր զավակի լայնությունը, ուստի նրա զավակները չեն ստանում `x`, `width` կամ `anchors`․ յուրաքանչյուրը տեղ է խնդրում `basis` և `grow` ոճի հուշումներով։ Դասավորությունն ինքը ոչինչ չի նկարում։

![Որոնման շարք՝ պիտակ, մնացած տեղը զբաղեցնող մուտքագրման տող և կոճակ](../../en/widgets/shots/horizontal-layout.svg)

## Նշագրման մեջ

```nml
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label
from navml.widgets.layout.horizontal_layout import HorizontalLayout

#: A search row: the label and the button keep their size, the input line takes the rest.
SearchDialog(Dialog):
    modal_width: 50
    modal_height: 9
    title: "Search"
    buttons: "ok-cancel"

    HorizontalLayout:
        x: 2
        y: 2
        height: 1
        spacing: 1
        anchors:
            right: 2

        Label:
            text: "~F~ind"
            link: pattern
            style:
                basis: 5
                grow: 0

        InputLine:
            id: pattern

        Button:
            text: "~N~ext"
            flat: True
            style:
                basis: 10
                grow: 0
```

Ձգեք երկխոսության պատուհանը, և կմեծանա միայն մուտքագրման տողը։ Զավակը, որը ոչինչ չի ասում, ունի `grow: 1` և մնացածը հավասարապես բաժանում է իր եղբայրների հետ։ Ոճերի աղյուսակի կանոնը դա ասում է միանգամից ամբողջ դասի համար՝ `Dialog Button { basis: 10; grow: 0 }`։

Յուրաքանչյուր զավակ դասավորության բարձրությունն ունի։ Շարքը մեկ տող բարձր է, ուստի կոճակը `flat` է, քանի որ կոճակի ստվերին երկրորդ շարք է պետք։

## Python-ում

<!-- shot: 56x11 -->
```python
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label
from navml.widgets.layout.horizontal_layout import HorizontalLayout


def example() -> Dialog:
    dialog = Dialog(title="Search", modal_width=50, modal_height=9)
    row = HorizontalLayout(parent=dialog, x=2, y=2, width=46, height=1, spacing=1)
    pattern = InputLine(value="*.py")
    Label(parent=row, text="~F~ind", link=pattern, inline_style={"basis": 5, "grow": 0})
    row.add(pattern)
    Button("~N~ext", parent=row, flat=True, inline_style={"basis": 10, "grow": 0})
    return dialog
```

Արդեն կառուցված վիջեթի վրա `merge_style({"basis": 10, "grow": 0})`-ը հուշումներն ավելացնում է նրա ունեցածին։

## Հատկություններ

| Հատկություն | Լռելյայն | Ինչ է այն |
|---|---|---|
| `spacing` | `0` | Դատարկ բջիջներ երկու տեսանելի զավակների միջև։ |
| `justify` | `"start"` | `start`, `center` կամ `end`՝ որտեղ են կանգնում զավակները, երբ նրանցից ոչ մեկը չի մեծանում, և նրանք չեն լցնում շարքը։ |

Յուրաքանչյուր զավակ ունի երկու ոճի հուշում, որոնք կարդում է դասավորությունը․

| Հուշում | Լռելյայն | Ինչ է այն |
|---|---|---|
| `basis` | `0` | Բջիջները, որոնք խնդրում է զավակը, տրվում են առաջինը, ըստ հերթականության։ |
| `grow` | `1` | Նրա կշիռը այն բանում, ինչ մնում է բոլոր basis-ները տալուց հետո․ `0`-ն այն պահում է իր basis-ի չափով։ |

Թաքցված զավակը ոչ տեղ է ստանում, ոչ էլ միջակայք։ Զավակի ոճը փոխելը կամ այն թաքցնելը նորից դասավորում է մնացածը։

## Տե՛ս նաև

- [`HorizontalLayout` գրադարանի տեղեկատուում](../../../reference/navml/widgets/layout/horizontal_layout/horizontal_layout.md#horizontallayout)
- [VerticalLayout](vertical-layout.md), [GridLayout](grid-layout.md), [DockLayout](dock-layout.md), [Field](field.md)
- [Երկխոսության պատուհաններ և կառավարման տարրեր](../09-dialogs-and-controls.md#դասավորություններ)
