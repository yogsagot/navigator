<!-- source: 3ba862d1356b -->
# HexLine

Байтовете на текста на друг ред като шестнайсетични двойки, редактирани в шестнайсетичен вид: `THexLine` на DOS
Navigator, който кутията *Търсене* на визуализатора поставя под *Търсене на*. Показва и редактира текста на
[InputLine](input-line.md), посочен от неговия `link`; въвеждането в който и да е от двата променя и двата.

![Диалогов прозорец с текстов ред и под него същият текст като шестнайсетични байтове](../../en/widgets/shots/hex-line.svg)

## В маркирането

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

## В Python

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

`data` съдържа байтовете. Те са текстът в `encoding`, но шестнайсетична редакция може да създаде байтове, които не
са текст в нея (`FF` в UTF-8): `data` ги запазва, а текстовият ред показва `U+FFFD` за онова, което не се декодира.
Четете `data`, а не текста, когато ви трябват байтовете.

## Свойства

| Свойство | По подразбиране | Какво е |
|---|---|---|
| `link` | `None` | `InputLine`, чийто текст показва този ред; в маркирането `id` от същия документ. |
| `encoding` | `"utf-8"` | Какво е текстът в байтове. |
| `data` | `b""` | Байтовете, заменяни изцяло при всяка редакция. |
| `cursor` | `0` | Байтът, на който е курсорът. |
| `low` | `False` | Дали курсорът е на младшия полубайт на байта. |

## Клавиши

| Клавиш | Какво прави |
|---|---|
| `0`-`9`, `A`-`F` | Задава старшия полубайт, после младшия, после продължава напред; след края първо се добавя байт `00` |
| Left, Right | Премества с един полубайт |
| Backspace | Изтрива байта преди курсора (онзи под курсора, ако е на младшия му полубайт) |
| Delete | Изтрива байта под курсора |
| Up | Предишната контрола, като Shift+Tab |

Всеки друг печатаем клавиш се поглъща. Tab, Enter и Esc са на диалоговия прозорец. Двата курсора се следват един
друг, а редът остава отляво надясно на огледален екран.

## Вижте също

- [`HexLine` в справочника на библиотеката](../../../reference/navml/widgets/dialog/hex_line/hex_line.md#hexline)
- [InputLine](input-line.md), [MaskedLine](masked-line.md)
- [Диалогови прозорци и контроли](../09-dialogs-and-controls.md)
