<!-- source: 150e2eb92d86 -->
# Spacer

מקום ריק: ווידג'ט שממלא את השטח שלו ברקע שלו ותו לא. בתוך פריסה הוא תופס את המקום שנשאר ודוחק את שכניו זה מזה. כאן הוא שומר את *Help* בצד שמאל של שורת כפתורים ואת *OK* ו-*Cancel* בצד ימין.

![תיבת דו-שיח שהכפתורים שלה מרוחקים: Help משמאל, OK ו-Cancel מימין](../../en/widgets/shots/spacer.svg)

## בסימון

הכפתורים מבקשים את הרוחב שלהם (`basis`) ושום חלק מהשאר (`grow: 0`); ה-Spacer אינו אומר דבר, ולכן הוא גדל.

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

## ב-Python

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

## מאפיינים

אין לו מאפיינים משלו. הוא מצויר ברקע של הסגנון שנקבע לו, כך שכלל בגיליון סגנונות או `inline_style` יכולים לצבוע אותו; בתוך פריסה הוא מקבל את רמזי `basis` ו-`grow` שכל ילד מקבל (`grow` הוא 1, אלא אם נקבע אחרת).

`Spacer` כתוב ב-Python בלבד: תת-מחלקה רגילה של `Widget` עם `render`, בלי חצי סימון. זו הדוגמה הקטנה ביותר לרכיב שהוא Python בלבד.

## ראו גם

- [`Spacer` בתיעוד הספרייה](../../../reference/navml/widgets/spacer/spacer.md#spacer)
- [HorizontalLayout](horizontal-layout.md), [VerticalLayout](vertical-layout.md), [ButtonRow](button-row.md)
- [רכיבים](../08-components.md)
