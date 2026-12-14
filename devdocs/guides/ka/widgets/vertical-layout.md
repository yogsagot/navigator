<!-- source: 61af99a2ba22 -->
# VerticalLayout

შვილები ერთმანეთის ქვეშ, ზემოდან ქვემოთ, თითოეული განლაგების სიგანისა. განლაგება თავად ითვლის ყოველი შვილის
სიმაღლეს, ამიტომ მისი შვილები `y`-ს, `height`-ს ან `anchors`-ს არ იღებენ: თითოეული ადგილს სტილის მინიშნებებით
`basis` და `grow` ითხოვს. განლაგება თავად არაფერს ხატავს.

![წარწერიანი შეყვანის ხაზების სვეტი, ძირში ღილაკების რიგით](../../en/widgets/shots/vertical-layout.svg)

## მარკირებაში

```nml
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label
from navml.widgets.layout.horizontal_layout import HorizontalLayout
from navml.widgets.layout.vertical_layout import VerticalLayout

#: A column of captions and lines, then a row of buttons kept at the foot.
ConnectDialog(Dialog):
    modal_width: 40
    modal_height: 12
    title: "Connect"
    buttons: "none"

    VerticalLayout:
        x: 2
        y: 1
        anchors:
            right: 2
            bottom: 1

        Label:
            text: "~H~ost"
            link: host
            style:
                basis: 1
                grow: 0

        InputLine:
            id: host
            style:
                basis: 1
                grow: 0

        Label:
            text: "~U~ser"
            link: user
            style:
                basis: 1
                grow: 0

        InputLine:
            id: user
            style:
                basis: 1
                grow: 0

        #: Nothing in it: it takes the rows left over.
        Label:

        HorizontalLayout:
            spacing: 2
            justify: "center"
            style:
                basis: 2
                grow: 0

            Button:
                text: "~C~onnect"
                default: True
                style:
                    basis: 12
                    grow: 0

            Button:
                text: "Cancel"
                style:
                    basis: 10
                    grow: 0
```

ყოველ შვილს ფიქსირებული basis და `grow: 0` აქვს, გარდა ცარიელი ჭდისა, რომელიც დარჩენილს იკავებს: გაზარდეთ დიალოგის
სიმაღლე და ღილაკები ძირში დარჩება. განლაგება განლაგებაში არის ის, როგორც ყუთი სტრიქონებისა და სვეტებისგან იგება.

## Python-ში

<!-- shot: 46x14 -->
```python
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label
from navml.widgets.layout.horizontal_layout import HorizontalLayout
from navml.widgets.layout.vertical_layout import VerticalLayout

FIXED = {"basis": 1, "grow": 0}


def example() -> Dialog:
    dialog = Dialog(title="Connect", modal_width=40, modal_height=12, buttons="none")
    column = VerticalLayout(parent=dialog, x=2, y=1, width=36, height=9)
    for caption, value in (("~H~ost", "example.org"), ("~U~ser", "guest")):
        line = InputLine(value=value, inline_style=FIXED)
        Label(parent=column, text=caption, link=line, inline_style=FIXED)
        column.add(line)
    Label(parent=column)                                      # grows: the rest
    buttons = HorizontalLayout(parent=column, spacing=2, justify="center",
                               inline_style={"basis": 2, "grow": 0})
    Button("~C~onnect", parent=buttons, default=True, inline_style={"basis": 12, "grow": 0})
    Button("Cancel", parent=buttons, inline_style={"basis": 10, "grow": 0})
    return dialog
```

## თვისებები

| თვისება | ნაგულისხმევი | რა არის |
|---|---|---|
| `spacing` | `0` | ცარიელი სტრიქონები ორ ხილულ შვილს შორის. |
| `justify` | `"start"` | `start`, `center` ან `end`: სად დგანან შვილები, როცა არცერთი არ იზრდება და სვეტს ვერ ავსებენ. |

ყოველ შვილს ორი სტილის მინიშნება აქვს, რომლებსაც განლაგება კითხულობს:

| მინიშნება | ნაგულისხმევი | რა არის |
|---|---|---|
| `basis` | `0` | სტრიქონები, რომლებსაც შვილი ითხოვს; ისინი პირველ რიგში, თანმიმდევრობით ეძლევა. |
| `grow` | `1` | მისი წონა იმაში, რაც ყველა basis-ის მიცემის შემდეგ რჩება; `0` მას basis-ზე ტოვებს. |

დამალული შვილი არც ადგილს იღებს და არც დაშორებას, ასე რომ მისი დამალვა სიცარიელეს ხურავს. შვილი, რომელსაც
სტრიქონები აღარ დარჩა, ნულამდე იკვეცება და წინა შვილებს არ აწვება.

## იხილეთ აგრეთვე

- [`VerticalLayout` ბიბლიოთეკის ცნობარში](../../../reference/navml/widgets/layout/vertical_layout/vertical_layout.md#verticallayout)
- [HorizontalLayout](horizontal-layout.md), [GridLayout](grid-layout.md), [DockLayout](dock-layout.md), [StackLayout](stack-layout.md)
- [დიალოგები და მართვის ელემენტები](../09-dialogs-and-controls.md#განლაგებები)
