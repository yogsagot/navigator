<!-- source: 579f523063ca -->
# GridLayout

Զավակներ հավասար վանդակներում, լայնությամբ՝ սյունակների հաստատուն քանակ, լցված շարք առ շարք։ Այն ինքն ոչինչ չի նկարում. միայն տեղադրում է իր զավակներին, ուստի այստեղ ցույց է տրված երկխոսության պատուհանում կոճակների ստեղնահարթակ պահելիս։

![Երկխոսության պատուհան՝ ինը կոճակով երեքը երեքի ցանցում](../../en/widgets/shots/grid-layout.svg)

## Նշագրման մեջ

Զավակները չեն ստանում `x`, `y` կամ չափ. դասավորությունը յուրաքանչյուրին վանդակ է տալիս։ Դասավորությունն ինքը տեղադրվում է ինչպես երկխոսության պատուհանի ցանկացած այլ զավակ։

```nml
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.layout.grid_layout import GridLayout

#: A keypad.
KeypadDialog(Dialog):
    modal_width: 34
    modal_height: 14
    title: "Keypad"
    buttons: "ok"

    GridLayout:
        id: keys
        x: 2
        y: 2
        width: 30
        height: 8
        columns: 3
        spacing: 1

        Button:
            text: "~7~"
        Button:
            text: "~8~"
        Button:
            text: "~9~"
        Button:
            text: "~4~"
        Button:
            text: "~5~"
        Button:
            text: "~6~"
        Button:
            text: "~1~"
        Button:
            text: "~2~"
        Button:
            text: "~3~"
```

## Python-ում

<!-- shot: 40x16 -->
```python
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.layout.grid_layout import GridLayout


def example() -> Dialog:
    dialog = Dialog(title="Keypad", buttons="ok", modal_width=34, modal_height=14)
    keys = GridLayout(parent=dialog, x=2, y=2, width=30, height=8, columns=3, spacing=1)
    for digit in "789456123":
        Button(f"~{digit}~", parent=keys)
    return dialog
```

Ավելի ուշ ավելացված զավակը (`keys.add(...)`) կամ թաքցվածը (`button.visible = False`) վերադասավորում է մնացածներին. թաքցված զավակը վանդակ չի ստանում։

## Հատկություններ

| Հատկություն | Լռելյայն | Ինչ է այն |
|---|---|---|
| `columns` | `1` | Քանի վանդակ մեկ շարքում։ Շարքերը այնքան են, որքան պետք է տեսանելի զավակներին։ |
| `spacing` | `0` | Դատարկ վանդակներ երկու սյունակների միջև և երկու շարքերի միջև։ |

Յուրաքանչյուր սյունակ նույնքան լայն է, որքան մյուսները, և յուրաքանչյուր շարք՝ նույնքան բարձր. բաժանումից մնացած վանդակները գնում են վերջին սյունակներին և շարքերին։ Չկան միավորումներ (span) և սյունակ առ սյունակ չափեր, և զավակների `basis` և `grow` հուշումներն անտեսվում են։

## Տե՛ս նաև

- [`GridLayout` գրադարանի տեղեկատուում](../../../reference/navml/widgets/layout/grid_layout/grid_layout.md#gridlayout)
- [HorizontalLayout](horizontal-layout.md), [VerticalLayout](vertical-layout.md), [DockLayout](dock-layout.md), [StackLayout](stack-layout.md)
- [Երկխոսության պատուհաններ և կառավարման տարրեր](../09-dialogs-and-controls.md#դասավորություններ)
