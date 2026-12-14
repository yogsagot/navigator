<!-- source: 3ba862d1356b -->
# HexLine

بايتات نص سطر آخر بصورة أزواج ست عشرية، تُحرَّر بالست عشري: `THexLine` من DOS Navigator، الذي يضعه مربع *بحث* في العارض تحت *بحث عن*. يعرض ويحرّر نص [InputLine](input-line.md) الذي يسمّيه `link` الخاص به؛ والكتابة في أي منهما تغيّر الاثنين.

![مربع حوار فيه سطر نص، وتحته النص نفسه بايتات ست عشرية](../../en/widgets/shots/hex-line.svg)

## في الترميز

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

## في Python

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

`data` يحمل البايتات. وهي النص بالترميز `encoding`، لكن التحرير الست عشري قد يصنع بايتات ليست نصا فيه (`FF` في UTF-8): يحتفظ بها `data`، ويُظهر سطر النص `U+FFFD` مكان ما لا يُفك ترميزه. اقرأ `data`، لا النص، حين تكون البايتات هي ما تريده.

## الخصائص

| الخاصية | القيمة الافتراضية | ما هي |
|---|---|---|
| `link` | `None` | الـ `InputLine` الذي يعرض هذا نصه؛ في الترميز، `id` من المستند نفسه. |
| `encoding` | `"utf-8"` | ما يكون عليه النص بايتات. |
| `data` | `b""` | البايتات، تُستبدل كاملة عند كل تحرير. |
| `cursor` | `0` | البايت الذي عليه المؤشر. |
| `low` | `False` | هل المؤشر على نصف البايت الأدنى. |

## المفاتيح

| المفتاح | ما يفعله |
|---|---|
| `0`-`9`, `A`-`F` | يضبط نصف البايت الأعلى، ثم الأدنى، ثم يتقدم خطوة؛ وبعد النهاية يُضاف بايت `00` أولا |
| Left، Right | خطوة بمقدار نصف بايت |
| Backspace | يحذف البايت الذي قبله (أو الذي تحت المؤشر، إن كان على نصفه الأدنى) |
| Delete | يحذف البايت الذي تحت المؤشر |
| Up | عنصر التحكم السابق، كـ Shift+Tab |

أي مفتاح قابل للطباعة غير ذلك يُبتلع. أما Tab وEnter وEsc فلمربع الحوار. يتبع المؤشران أحدهما الآخر، ويبقى السطر من اليسار إلى اليمين على الشاشة المعكوسة.

## انظر أيضا

- [`HexLine` في مرجع المكتبة](../../../reference/navml/widgets/dialog/hex_line/hex_line.md#hexline)
- [InputLine](input-line.md)، [MaskedLine](masked-line.md)
- [مربعات الحوار وعناصر التحكم](../09-dialogs-and-controls.md)
