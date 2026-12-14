<!-- source: 3ba862d1356b -->
# HexLine

הבתים של הטקסט של שורה אחרת בתור זוגות הקסדצימליים, שנערכים כהקסדצימלי: ה-`THexLine` של DOS Navigator, שתיבת *חיפוש* של המציג מציבה מתחת ל-*חפש את*. הוא מראה ועורך את הטקסט של ה-[InputLine](input-line.md) שה-`link` שלו מציין; הקלדה באחד מהם משנה את שניהם.

![תיבת דו-שיח עם שורת טקסט, ומתחתיה אותו טקסט בתור בתים הקסדצימליים](../../en/widgets/shots/hex-line.svg)

## בסימון

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.hex_line import HexLine
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label

#: Search for text or bytes.
SearchDialog(Dialog):
    modal_width: 48
    modal_height: 11
    title: "Find"

    Label:
        x: 2
        y: 2
        width: 6
        text: "~T~ext"
        link: text

    InputLine:
        id: text
        x: 9
        y: 2
        anchors:
            right: 2

    Label:
        x: 2
        y: 4
        width: 6
        text: "~H~ex"
        link: bytes

    HexLine:
        id: bytes
        x: 9
        y: 4
        height: 1
        anchors:
            right: 2
        link: text
```

## ב-Python

<!-- shot: 54x13 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.hex_line import HexLine
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label


def example() -> Dialog:
    dialog = Dialog(title="Find", modal_width=48, modal_height=11)
    text = InputLine(parent=dialog, x=9, y=2, width=37, value="Navigator")
    hexes = HexLine(parent=dialog, x=9, y=4, width=37, height=1, link=text)
    Label(parent=dialog, x=2, y=2, width=6, text="~T~ext", link=text)
    Label(parent=dialog, x=2, y=4, width=6, text="~H~ex", link=hexes)
    return dialog
```

`data` מחזיק את הבתים. הם הטקסט בקידוד `encoding`, אבל עריכה הקסדצימלית יכולה ליצור בתים שאינם טקסט בקידוד הזה (`FF` ב-UTF-8): `data` שומר אותם, ושורת הטקסט מראה `U+FFFD` במקום מה שלא מתפענח. קראו את `data`, ולא את הטקסט, כשהבתים הם מה שאתם צריכים.

## מאפיינים

| מאפיין | ברירת מחדל | מה הוא |
|---|---|---|
| `link` | `None` | ה-`InputLine` שאת הטקסט שלו זה מראה; בסימון, `id` מאותו מסמך. |
| `encoding` | `"utf-8"` | איך הטקסט מיוצג בבתים. |
| `data` | `b""` | הבתים, שמוחלפים בשלמותם בכל עריכה. |
| `cursor` | `0` | הבית שהסמן נמצא עליו. |
| `low` | `False` | האם הסמן נמצא על ה-nibble הנמוך של הבית. |

## מקשים

| מקש | מה הוא עושה |
|---|---|
| `0`-`9`, `A`-`F` | קובע את ה-nibble הגבוה, אחר כך את הנמוך, ואז מתקדם; אחרי הסוף נוסף קודם בית `00` |
| Left, Right | צעד של nibble אחד |
| Backspace | מוחק את הבית שלפני הסמן (את זה שתחת הסמן, כשהוא על ה-nibble הנמוך שלו) |
| Delete | מוחק את הבית שתחת הסמן |
| Up | הפקד הקודם, כמו Shift+Tab |

כל מקש אחר של תו מדפיס נבלע. Tab, Enter ו-Esc שייכים לתיבת הדו-שיח. שני הסמנים עוקבים זה אחר זה, והשורה נשארת משמאל לימין גם על מסך משוקף.

## ראו גם

- [`HexLine` בתיעוד הספרייה](../../../reference/navml/widgets/dialog/hex_line/hex_line.md#hexline)
- [InputLine](input-line.md), [MaskedLine](masked-line.md)
- [תיבות דו-שיח ופקדים](../09-dialogs-and-controls.md)
