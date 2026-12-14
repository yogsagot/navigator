<!-- source: 3ba862d1356b -->
# HexLine

Baiti za maandishi ya mstari mwingine kama jozi za hex, zinazohaririwa kama hex: `THexLine` ya DOS Navigator, ambayo kisanduku cha *Tafuta* cha kitazamaji huiweka chini ya sehemu ya *Tafuta* (Search for). Huonyesha na kuhariri maandishi ya [InputLine](input-line.md) ambayo `link` yake inaitaja; kuandika katika yoyote kati ya hizo hubadilisha zote mbili.

![Kisanduku cha mazungumzo chenye mstari wa maandishi na, chini yake, maandishi yaleyale kama baiti za hex](../../en/widgets/shots/hex-line.svg)

## Katika markup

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

## Katika Python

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

`data` hushikilia baiti. Ni maandishi katika `encoding`, lakini uhariri wa hex unaweza kutengeneza baiti zisizo maandishi katika usimbaji huo (`FF` katika UTF-8): `data` huzihifadhi, na mstari wa maandishi huonyesha `U+FFFD` kwa kile kisichoweza kusimbuliwa. Soma `data`, si maandishi, wakati baiti ndizo unazotaka.

## Sifa

| Sifa | Chaguomsingi | Ni nini |
|---|---|---|
| `link` | `None` | `InputLine` ambayo maandishi yake huonyeshwa na hii; katika markup, `id` kutoka hati ileile. |
| `encoding` | `"utf-8"` | Usimbaji wa maandishi kuwa baiti. |
| `data` | `b""` | Baiti, zinazobadilishwa zote kwa kila uhariri. |
| `cursor` | `0` | Baiti ambayo kishale kiko juu yake. |
| `low` | `False` | Kama kishale kiko kwenye nusu-baiti (nibble) ya chini ya baiti. |

## Vitufe

| Kitufe | Hufanya nini |
|---|---|
| `0`-`9`, `A`-`F` | Huweka nusu-baiti ya juu, kisha ya chini, kisha husonga mbele; baada ya mwisho baiti `00` huongezwa kwanza |
| Left, Right | Husonga nusu-baiti moja |
| Backspace | Hufuta baiti iliyo kabla (ile iliyo chini ya kishale, kikiwa kwenye nusu-baiti yake ya chini) |
| Delete | Hufuta baiti iliyo chini ya kishale |
| Up | Kidhibiti kilichotangulia, kama Shift+Tab |

Kitufe kingine chochote cha herufi inayochapishwa humezwa. Tab, Enter na Esc ni vya kisanduku cha mazungumzo. Vishale viwili hufuatana, na mstari hubaki kushoto kwenda kulia kwenye skrini iliyogeuzwa kama kioo.

## Tazama pia

- [`HexLine` katika marejeo ya maktaba](../../../reference/navml/widgets/dialog/hex_line/hex_line.md#hexline)
- [InputLine](input-line.md), [MaskedLine](masked-line.md)
- [Visanduku vya mazungumzo na vidhibiti](../09-dialogs-and-controls.md)
