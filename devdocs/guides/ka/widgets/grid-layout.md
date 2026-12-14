<!-- source: 579f523063ca -->
# GridLayout

შვილები თანაბარ უჯრებში, სვეტების ფიქსირებული რაოდენობის სიგანით, სტრიქონ-სტრიქონ შევსებული. თავად არაფერს ხატავს: მხოლოდ თავის შვილებს ათავსებს, ამიტომ აქ ის დიალოგში ღილაკების კლავიატურას ატარებს.

![დიალოგური ფანჯარა ცხრა ღილაკით, სამი სამზე ბადეში](../../en/widgets/shots/grid-layout.svg)

## მარკირებაში

შვილები არ იღებენ `x`-ს, `y`-ს ან ზომას: განლაგება თითოეულს უჯრას აძლევს. თავად განლაგება ისე თავსდება, როგორც დიალოგის ნებისმიერი სხვა შვილი.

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

## Python-ში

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

მოგვიანებით დამატებული შვილი (`keys.add(...)`) ან დამალული (`button.visible = False`) დანარჩენებს თავიდან ალაგებს: დამალული შვილი უჯრას არ იღებს.

## თვისებები

| თვისება | ნაგულისხმევი | რა არის |
|---|---|---|
| `columns` | `1` | რამდენი უჯრაა სტრიქონში. სტრიქონები იმდენია, რამდენიც ხილულ შვილებს სჭირდებათ. |
| `spacing` | `0` | ცარიელი უჯრები ორ სვეტს შორის და ორ სტრიქონს შორის. |

ყოველი სვეტი ერთნაირი სიგანისაა და ყოველი სტრიქონი ერთნაირი სიმაღლის; გაყოფის შემდეგ დარჩენილი უჯრები ბოლო სვეტებსა და სტრიქონებს ერგება. გაერთიანებული უჯრები და ცალკეული სვეტის ზომები არ არსებობს, ხოლო შვილების მინიშნებები `basis` და `grow` უგულებელყოფილია.

## იხილეთ აგრეთვე

- [`GridLayout` ბიბლიოთეკის ცნობარში](../../../reference/navml/widgets/layout/grid_layout/grid_layout.md#gridlayout)
- [HorizontalLayout](horizontal-layout.md), [VerticalLayout](vertical-layout.md), [DockLayout](dock-layout.md), [StackLayout](stack-layout.md)
- [დიალოგები და მართვის ელემენტები](../09-dialogs-and-controls.md#განლაგებები)
