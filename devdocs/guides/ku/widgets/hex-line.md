<!-- source: 3ba862d1356b -->
# HexLine

Baytên nivîsa rêzeke din wek cotên hex, wek hex tên guherandin: `THexLine`-a DOS Navigator-ê, ku qutiya *Bibîne* ya
nîşanderê wê dixe bin *Lê bigere*. Ew nivîsa wê [InputLine](input-line.md)-ê nîşan dide û diguherîne ku `link`-a wê
navê wê dide; nivîsandin di yekê ji wan de herduyan diguherîne.

![Diyalogek bi rêzeke nivîsê û, di bin wê de, heman nivîs wek baytên hex](../../en/widgets/shots/hex-line.svg)

## Di nîşankirinê de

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

## Di Python-ê de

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

`data` baytan digire. Ew nivîs bi `encoding` in, lê guherandineke hex dikare baytên ku tê de ne nivîs in çêke (`FF` di
UTF-8 de): `data` wan diparêze, û rêza nivîsê ji bo ya ku nayê vekodkirin `U+FFFD` nîşan dide. Gava ku tu baytan
dixwazî, `data` bixwîne, ne nivîsê.

## Taybetmendî

| Taybetmendî | Pêşdanasîn | Çi ye |
|---|---|---|
| `link` | `None` | Ew `InputLine` ku ev nivîsa wê nîşan dide; di nîşankirinê de, `id`-ek ji heman belgeyê. |
| `encoding` | `"utf-8"` | Nivîs bi baytan çi ye. |
| `data` | `b""` | Bayt, di her guherandinê de bi tevahî tên guhertin. |
| `cursor` | `0` | Bayta ku nîşanker li ser e. |
| `low` | `False` | Gelo nîşanker li ser nîv-bayta (nibble) nizm a baytê ye. |

## Bişkojk

| Bişkojk | Çi dike |
|---|---|
| `0`-`9`, `A`-`F` | Nîv-bayta bilind, paşê ya nizm datîne, paşê gavekê pêş ve diçe; piştî dawiyê pêşî bayteke `00` tê zêdekirin |
| Left, Right | Nîv-baytekê diçe |
| Backspace | Bayta berê jê dibe (ya di bin nîşankerê de, gava li ser nîv-bayta wê ya nizm be) |
| Delete | Bayta di bin nîşankerê de jê dibe |
| Up | Kontrola berê, wek Shift+Tab |

Her bişkojkeke din a çapkirî tê daqurtandin. Tab, Enter û Esc yên diyalogê ne. Herdu nîşanker li pey hev diçin, û rêz
li ser ekraneke neynikî jî ji çepê ber bi rastê dimîne.

## Binêre jî

- [`HexLine` di referansa pirtûkxaneyê de](../../../reference/navml/widgets/dialog/hex_line/hex_line.md#hexline)
- [InputLine](input-line.md), [MaskedLine](masked-line.md)
- [Diyalog û kontrol](../09-dialogs-and-controls.md)
