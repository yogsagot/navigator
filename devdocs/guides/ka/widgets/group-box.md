<!-- source: 9e5d10a7bc22 -->
# GroupBox

სათაურიანი ერთმაგი ჩარჩო ერთმანეთთან დაკავშირებული მართვის ელემენტების გარშემო, როგორც DOS Navigator-ის
*სისტემის ინფორმაცია* ხატავდა თავის ყუთებს: Turbo Vision-ის ჩარჩოიანი ხედი ჭდით ზედა ხაზზე. ის არასოდეს იღებს
კლავიატურას; მას შიგნით მყოფი მართვის ელემენტები იღებს.

![ჯგუფის ყუთი სათაურით Options ორი ალმის გარშემო](../../en/widgets/shots/group-box.svg)

## მარკირებაში

შვილები ყუთის საკუთარ კოორდინატებში თავსდება; ჩარჩო თითოეულ მხარეს გარე სტრიქონსა და სვეტს იკავებს, ასე რომ
პირველი თავისუფალი უჯრა არის `x: 1`, `y: 1`.

```nml
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.group_box import GroupBox

#: Choose how to search.
SearchDialog(Dialog):
    modal_width: 40
    modal_height: 10
    title: "Search"

    GroupBox:
        x: 2
        y: 2
        height: 4
        anchors:
            right: 2
        title: "~O~ptions"

        CheckBoxes:
            id: options
            x: 1
            y: 1
            height: 2
            anchors:
                right: 1
            items: ["~C~ase sensitive", "~W~hole words"]
```

## Python-ში

<!-- shot: 44x12 -->
```python
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.group_box import GroupBox


def example() -> Dialog:
    dialog = Dialog(title="Search", modal_width=40, modal_height=10)
    box = GroupBox(parent=dialog, x=2, y=2, width=36, height=4, title="~O~ptions")
    CheckBoxes(parent=box, x=1, y=1, width=34, height=2, items=["~C~ase sensitive", "~W~hole words"])
    return dialog
```

## თვისებები

| თვისება | ნაგულისხმევი | რა არის |
|---|---|---|
| `title` | `""` | წარწერა ზედა კიდეზე, ორი უჯრით შეწეული, ორივე მხარეს ცარიელი ადგილით; `~A~` ნაწილი სწრაფი ღილაკის ფერით იხატება. ცარიელი: წარწერის გარეშე. |

| სტილის თვისება | ნაგულისხმევი | რა არის |
|---|---|---|
| `border` | `single` | ჩარჩოს სიმბოლოები: ყუთების სიმბოლოთა ნაკრებებიდან ერთ-ერთი (`single`, `double`...). |

მისი ნაწილებია `title` და `shortcut`, რათა სტილების ცხრილმა შეღებოს წარწერა და მისი გამოყოფილი ასო.

## იხილეთ აგრეთვე

- [`GroupBox` ბიბლიოთეკის ცნობარში](../../../reference/navml/widgets/dialog/group_box/group_box.md#groupbox)
- [Dialog](dialog.md), [CheckBoxes](check-boxes.md), [RadioButtons](radio-buttons.md)
- [სტილების ცხრილები](../06-stylesheets.md)
