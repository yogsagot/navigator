<!-- source: 150e2eb92d86 -->
# Spacer

ცარიელი ადგილი: ვიჯეტი, რომელიც თავის არეს თავისი ფონით ავსებს და სხვა არაფრით. განლაგებაში ის დარჩენილ ადგილს
იკავებს და მეზობლებს ერთმანეთისგან აშორებს. აქ ის *Help*-ს ღილაკების მწკრივის მარცხნივ ტოვებს, ხოლო *OK*-სა და
*Cancel*-ს — მარჯვნივ.

![დიალოგი, რომლის ღილაკები ერთმანეთისგან დაშორებულია: Help მარცხნივ, OK და Cancel მარჯვნივ](../../en/widgets/shots/spacer.svg)

## მარკირებაში

ღილაკები ითხოვენ თავიანთ სიგანეს (`basis`) და დანარჩენიდან წილს არ ითხოვენ (`grow: 0`); სპეისერი არაფერს ამბობს,
ამიტომ ის იზრდება.

```nml
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText
from navml.widgets.layout.horizontal_layout import HorizontalLayout
from navml.widgets.spacer import Spacer

#: Buttons of its own, apart.
SaveDialog(Dialog):
    modal_width: 50
    modal_height: 8
    title: "Save"
    buttons: "none"

    StaticText:
        x: 2
        y: 2
        width: 46
        text: "Save the changes to readme.txt?"

    HorizontalLayout:
        x: 2
        y: 4
        width: 46
        height: 2
        spacing: 1

        Button:
            text: "~H~elp"
            style:
                basis: 10
                grow: 0
        Spacer:
        Button:
            text: "~O~K"
            default: True
            style:
                basis: 10
                grow: 0
        Button:
            text: "~C~ancel"
            style:
                basis: 10
                grow: 0
```

## Python-ში

<!-- shot: 56x10 -->
```python
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText
from navml.widgets.layout.horizontal_layout import HorizontalLayout
from navml.widgets.spacer import Spacer


def example() -> Dialog:
    dialog = Dialog(title="Save", buttons="none", modal_width=50, modal_height=8)
    StaticText(parent=dialog, x=2, y=2, width=46, text="Save the changes to readme.txt?")
    row = HorizontalLayout(parent=dialog, x=2, y=4, width=46, height=2, spacing=1)
    for caption in ("~H~elp", None, "~O~K", "~C~ancel"):
        if caption is None:
            Spacer(parent=row)                       # grows: the room between
        else:
            button = Button(caption, parent=row, default=caption == "~O~K")
            button.merge_style({"basis": 10, "grow": 0})
    return dialog
```

## თვისებები

საკუთარი არცერთი. ის თავისი გამოთვლილი სტილის ფონით იხატება, ამიტომ მისი შეღებვა სტილების ცხრილის წესს ან
`inline_style`-ს შეუძლია; განლაგებაში ის იღებს მინიშნებებს `basis` და `grow`, რომლებსაც ნებისმიერი შვილი იღებს
(`grow` არის 1, თუ სხვა რამ არ არის მითითებული).

`Spacer` მხოლოდ Python-შია დაწერილი: ჩვეულებრივი `Widget`-ის ქვეკლასი მეთოდით `render`, მარკირების ნახევრის გარეშე.
ეს არის მხოლოდ Python-ზე დაწერილი კომპონენტის ყველაზე პატარა მაგალითი.

## იხილეთ აგრეთვე

- [`Spacer` ბიბლიოთეკის ცნობარში](../../../reference/navml/widgets/spacer/spacer.md#spacer)
- [HorizontalLayout](horizontal-layout.md), [VerticalLayout](vertical-layout.md), [ButtonRow](button-row.md)
- [კომპონენტები](../08-components.md)
