<!-- source: c5561b764015 -->
# HorizontalLayout

შვილები ერთმანეთის გვერდით, მარცხნიდან მარჯვნივ, თითოეული განლაგების სიმაღლისა. განლაგება თავად ითვლის ყოველი
შვილის სიგანეს, ამიტომ მისი შვილები `x`-ს, `width`-ს ან `anchors`-ს არ იღებენ: თითოეული ადგილს სტილის
მინიშნებებით `basis` და `grow` ითხოვს. განლაგება თავად არაფერს ხატავს.

![ძებნის სტრიქონი: ჭდე, შეყვანის ხაზი, რომელიც დარჩენილ ადგილს იკავებს, და ღილაკი](../../en/widgets/shots/horizontal-layout.svg)

## მარკირებაში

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

გაწელეთ დიალოგი და მხოლოდ შეყვანის ხაზი გაიზრდება. შვილს, რომელიც არაფერს ამბობს, აქვს `grow: 1` და დარჩენილს
თავის და-ძმებთან თანაბრად იყოფს. სტილების ცხრილის წესი ამას მთელი კლასისთვის ერთბაშად ამბობს:
`Dialog Button { basis: 10; grow: 0 }`.

ყოველი შვილი განლაგების სიმაღლისაა. სტრიქონი ერთი უჯრის სიმაღლისაა, ამიტომ ღილაკი `flat`-ია, რადგან ღილაკის
ჩრდილს მეორე სტრიქონი სჭირდება.

## Python-ში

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

უკვე აგებულ ვიჯეტზე `merge_style({"basis": 10, "grow": 0})` მინიშნებებს იმას უმატებს, რაც მას უკვე აქვს.

## თვისებები

| თვისება | ნაგულისხმევი | რა არის |
|---|---|---|
| `spacing` | `0` | ცარიელი უჯრები ორ ხილულ შვილს შორის. |
| `justify` | `"start"` | `start`, `center` ან `end`: სად დგანან შვილები, როცა არცერთი არ იზრდება და სტრიქონს ვერ ავსებენ. |

ყოველ შვილს ორი სტილის მინიშნება აქვს, რომლებსაც განლაგება კითხულობს:

| მინიშნება | ნაგულისხმევი | რა არის |
|---|---|---|
| `basis` | `0` | უჯრები, რომლებსაც შვილი ითხოვს; ისინი პირველ რიგში, თანმიმდევრობით ეძლევა. |
| `grow` | `1` | მისი წონა იმაში, რაც ყველა basis-ის მიცემის შემდეგ რჩება; `0` მას basis-ზე ტოვებს. |

დამალული შვილი არც ადგილს იღებს და არც დაშორებას. შვილის სტილის შეცვლა ან დამალვა დანარჩენებს ხელახლა ალაგებს.

## იხილეთ აგრეთვე

- [`HorizontalLayout` ბიბლიოთეკის ცნობარში](../../../reference/navml/widgets/layout/horizontal_layout/horizontal_layout.md#horizontallayout)
- [VerticalLayout](vertical-layout.md), [GridLayout](grid-layout.md), [DockLayout](dock-layout.md), [Field](field.md)
- [დიალოგები და მართვის ელემენტები](../09-dialogs-and-controls.md#განლაგებები)
