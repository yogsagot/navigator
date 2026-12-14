<!-- source: ae6b7e0dd26f -->
# ButtonRow

დიალოგის საკუთარი ღილაკების მწკრივი: ყოველი ღილაკი ერთი სიგანისაა, ერთმანეთისგან ორი უჯრით დაშორებული და
ცენტრირებული. ეს არის [HorizontalLayout](horizontal-layout.md), რომელიც ათავსებს ღილაკებს, რომლებსაც დიალოგი სხვა
შემთხვევაში ხელით განალაგებდა.

![დიალოგი საკუთარი სამი ღილაკის მწკრივით: Replace, Skip და Cancel](../../en/widgets/shots/button-row.svg)

## მარკირებაში

```nml
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.button_row import ButtonRow
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText

#: Ask what to do with a file that is already there.
OverwriteDialog(Dialog):
    modal_width: 50
    modal_height: 8
    title: "Copy"
    buttons: "none"
    buttons_row: (replace, skip, abandon)

    StaticText:
        x: 2
        y: 2
        anchors:
            right: 2
        text: "readme.txt is already there."

    ButtonRow:
        anchors:
            left: 0
            right: 0
            bottom: 2
        Button:
            id: replace
            text: "~R~eplace"
            default: True
            on_click: root.close("replace")
        Button:
            id: skip
            text: "~S~kip"
            on_click: root.close("skip")
        Button:
            id: abandon
            text: "Cancel"
            on_click: root.close(None)
```

`buttons: "none"` აშორებს დიალოგის საკუთარ OK-სა და Cancel-ს; მათ ნაცვლად `buttons_row` ამ ღილაკებს ჩამოთვლის,
ასე რომ ისინი ტაბულაციის რიგში ბოლოს მოდიან, როგორც დიალოგის საკუთარი მოვიდოდნენ.

## Python-ში

<!-- shot: 56x10 -->
```python
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.button_row import ButtonRow
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText


def example() -> Dialog:
    dialog = Dialog(title="Copy", buttons="none", modal_width=50, modal_height=8)
    StaticText(parent=dialog, x=2, y=2, width=46, text="readme.txt is already there.")
    row = ButtonRow(parent=dialog, x=0, y=4, width=50)
    Button("~R~eplace", parent=row, default=True)
    Button("~S~kip", parent=row)
    Button("Cancel", parent=row)
    return dialog
```

## თვისებები

| თვისება | ნაგულისხმევი | რა არის |
|---|---|---|
| `button_width` | `11` | რამდენ უჯრას იღებს თითო ღილაკი (ცხრა ზედაპირსა და მარკერებზე, ერთი ჩრდილზე, ერთი ჰაერზე); `0` თითოეულს მისი წარწერის მიხედვით ზომავს. |
| `spacing` | `2` | უჯრები ორ ღილაკს შორის. |
| `justify` | `"center"` | სად დგას მწკრივი; არაფერი იზრდება, ამიტომ ღილაკები ცენტრში რჩება. |

მწკრივი ორი სტრიქონის სიმაღლისაა, თუ სხვა რამ არ არის მითითებული. შვილის საკუთარი `basis` (და `grow`) მის
`style:`-ში `button_width`-ზე უპირატესია, ხოლო დამალული ღილაკი თავის ადგილს თმობს, რომ დანარჩენები ცენტრში დარჩნენ.

## იხილეთ აგრეთვე

- [`ButtonRow` ბიბლიოთეკის ცნობარში](../../../reference/navml/widgets/dialog/button_row/button_row.md#buttonrow)
- [Button](button.md), [Dialog](dialog.md), [HorizontalLayout](horizontal-layout.md)
- [დიალოგები და მართვის ელემენტები](../09-dialogs-and-controls.md)
