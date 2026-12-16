<!-- source: 3ba862d1356b -->
# HexLine

Beste lerro baten testuaren byteak pare hamaseitar gisa, hamaseitarrean editatuak: DOS Navigator-en `THexLine`, ikustailearen *Bilatu* koadroak *Bilatu* eremuaren azpian jartzen duena. Bere `link` propietateak izendatzen duen [InputLine](input-line.md) widgetaren testua erakusten eta editatzen du; bietako edozeinetan idazteak biak aldatzen ditu.

![Elkarrizketa-koadro bat testu-lerro batekin eta, haren azpian, testu bera byte hamaseitar gisa](../../en/widgets/shots/hex-line.svg)

## Markaketan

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

## Pythonen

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

`data` propietateak byteak gordetzen ditu. `encoding` kodeketako testua dira, baina edizio hamaseitar batek bertan testu ez diren byteak sor ditzake (`FF` UTF-8an): `data` propietateak gordetzen ditu, eta testu-lerroak `U+FFFD` erakusten du deskodetzen ez denaren ordez. Irakurri `data`, ez testua, byteak behar dituzunean.

## Propietateak

| Propietatea | Lehenetsia | Zer den |
|---|---|---|
| `link` | `None` | Widget honek testua erakusten dion `InputLine` widgeta; markaketan, dokumentu bereko `id` bat. |
| `encoding` | `"utf-8"` | Testua bytetan nola dagoen. |
| `data` | `b""` | Byteak, edizio bakoitzean osorik ordezkatuak. |
| `cursor` | `0` | Kurtsorea zein bytetan dagoen. |
| `low` | `False` | Kurtsorea bytearen nibble baxuan dagoen ala ez. |

## Teklak

| Tekla | Zer egiten duen |
|---|---|
| `0`-`9`, `A`-`F` | Nibble altua ezarri, gero baxua, eta aurrera egin; amaieratik haratago, `00` byte bat gehitzen da lehenik |
| Left, Right | Nibble bat aurrera edo atzera |
| Backspace | Aurreko bytea ezabatu (kurtsorearen azpikoa, haren nibble baxuan dagoenean) |
| Delete | Kurtsorearen azpiko bytea ezabatu |
| Up | Aurreko kontrola, Shift+Tab bezala |

Beste edozein tekla inprimagarri irentsi egiten da. Tab, Enter eta Esc elkarrizketa-koadroarenak dira. Bi kurtsoreek elkarri jarraitzen diote, eta lerroa ezkerretik eskuinera geratzen da pantaila ispilatu batean.

## Ikusi hauek ere

- [`HexLine` liburutegiaren erreferentzian](../../../reference/navml/widgets/dialog/hex_line/hex_line.md#hexline)
- [InputLine](input-line.md), [MaskedLine](masked-line.md)
- [Elkarrizketa-koadroak eta kontrolak](../09-dialogs-and-controls.md)
