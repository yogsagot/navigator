<!-- source: 3ba862d1356b -->
# HexLine

Başka bir satırın metninin baytları, onaltılık çiftler olarak ve onaltılık olarak düzenlenen: DOS Navigator'ın `THexLine`'ı; görüntüleyicinin *Bul* kutusu bunu *Aranan*'ın altına koyar. `link`'inin adlandırdığı [InputLine](input-line.md)'ın metnini gösterir ve düzenler; ikisinden birine yazmak ikisini de değiştirir.

![Bir metin satırı ve altında aynı metnin onaltılık baytları bulunan bir iletişim kutusu](../../en/widgets/shots/hex-line.svg)

## İşaretleme dilinde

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

## Python'da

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

`data` baytları tutar. Bunlar metnin `encoding` içindeki hâlidir, ama onaltılık bir düzenleme o kodlamada metin olmayan baytlar üretebilir (UTF-8'de `FF`): `data` onları saklar ve metin satırı çözülemeyen yerde `U+FFFD` gösterir. İstediğiniz baytlarsa metni değil, `data`'yı okuyun.

## Özellikler

| Özellik | Varsayılan | Nedir |
|---|---|---|
| `link` | `None` | Metnini bunun gösterdiği `InputLine`; işaretlemede, aynı belgeden bir `id`. |
| `encoding` | `"utf-8"` | Metnin bayt olarak hangi kodlamada olduğu. |
| `data` | `b""` | Baytlar; her düzenlemede bütünüyle değiştirilir. |
| `cursor` | `0` | İmlecin üzerinde olduğu bayt. |
| `low` | `False` | İmlecin baytın alt yarım baytında (nibble) olup olmadığı. |

## Tuşlar

| Tuş | Ne yapar |
|---|---|
| `0`-`9`, `A`-`F` | Önce üst yarım baytı, sonra alt yarım baytı ayarlar, sonra ilerler; sonun ötesinde önce bir `00` baytı eklenir |
| Left, Right | Bir yarım bayt ilerler |
| Backspace | Önceki baytı siler (alt yarım bayttayken imlecin altındakini) |
| Delete | İmlecin altındaki baytı siler |
| Up | Shift+Tab gibi, önceki denetim öğesi |

Yazdırılabilir başka her tuş yutulur. Tab, Enter ve Esc iletişim kutusunundur. İki imleç birbirini izler ve satır, aynalanmış bir ekranda da soldan sağa kalır.

## Ayrıca bakınız

- [`HexLine`, kütüphane başvurusunda](../../../reference/navml/widgets/dialog/hex_line/hex_line.md#hexline)
- [InputLine](input-line.md), [MaskedLine](masked-line.md)
- [İletişim kutuları ve denetim öğeleri](../09-dialogs-and-controls.md)
