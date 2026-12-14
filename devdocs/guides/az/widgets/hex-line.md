<!-- source: 3ba862d1356b -->
# HexLine

Başqa bir sətrin mətninin baytları hex cütləri kimi, hex kimi də redaktə olunur: DOS Navigator-un `THexLine`-ı; baxışın *Tap* pəncərəsi onu *Axtarılan* sətrinin altına qoyur. O, `link`-in adlandırdığı [InputLine](input-line.md)-ın mətnini göstərir və redaktə edir; hər hansında yazmaq ikisini də dəyişir.

![Mətn sətri və onun altında eyni mətn hex baytları kimi olan dialoq](../../en/widgets/shots/hex-line.svg)

## Nişanlamada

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

## Python-da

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

`data` baytları saxlayır. Onlar `encoding`-dəki mətndir, lakin hex redaktəsi orada mətn olmayan baytlar yarada bilər (UTF-8-də `FF`): `data` onları saxlayır, mətn sətri isə dekodlaşdırılmayan yerdə `U+FFFD` göstərir. Sizə baytlar lazımdırsa, mətni deyil, `data`-nı oxuyun.

## Xassələr

| Xassə | Standart | Nədir |
|---|---|---|
| `link` | `None` | Mətnini bunun göstərdiyi `InputLine`; nişanlamada eyni sənəddən bir `id`. |
| `encoding` | `"utf-8"` | Mətnin baytlarda hansı kodlaşdırmada olduğu. |
| `data` | `b""` | Baytlar, hər redaktədə bütövlükdə əvəz olunur. |
| `cursor` | `0` | Kursorun durduğu bayt. |
| `low` | `False` | Kursorun baytın aşağı yarımbaytında olub-olmadığı. |

## Düymələr

| Düymə | Nə edir |
|---|---|
| `0`-`9`, `A`-`F` | Əvvəl yuxarı yarımbaytı, sonra aşağısını təyin edir, sonra irəli keçir; sondan o yana əvvəlcə `00` baytı əlavə olunur |
| Left, Right | Bir yarımbayt keçir |
| Backspace | Əvvəlki baytı silir (aşağı yarımbaytda olarkən kursorun altındakını) |
| Delete | Kursorun altındakı baytı silir |
| Up | Əvvəlki idarəetmə elementi, Shift+Tab kimi |

Çap olunan hər başqa düymə udulur. Tab, Enter və Esc dialoqundur. İki kursor bir-birini izləyir və güzgülənmiş ekranda sətir soldan sağa qalır.

## Həmçinin baxın

- [`HexLine` kitabxana arayışında](../../../reference/navml/widgets/dialog/hex_line/hex_line.md#hexline)
- [InputLine](input-line.md), [MaskedLine](masked-line.md)
- [Dialoqlar və idarəetmə elementləri](../09-dialogs-and-controls.md)
