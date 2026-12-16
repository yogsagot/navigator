<!-- source: 3ba862d1356b -->
# HexLine

Cytys rindys teksta baiti kai hex puori, rediģeiti kai hex: DOS Navigator `THexLine`, kuru skotuoja meklēšonys lūdzeņš *Meklēt* līk zam lauka *Meklēt*. Jei ruoda i rediģej tuos [InputLine](input-line.md) tekstu, kuru nūsauc juos `link`; raksteišona vīnā nu jūs maina obejis.

![Dialogs ar teksta rindu i zam juos tū pošu tekstu kai hex baitus](../../en/widgets/shots/hex-line.svg)

## Īzeimēšonā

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

## Python kodā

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

`data` tur baitus. Tī ir teksts kodiejumā `encoding`, tok hex rediģēšona var radeit baitus, kas tymā nav teksts (`FF` UTF-8 kodiejumā): `data` jūs patur, a teksta rinda ruoda `U+FFFD` tam, kū navar atkodēt. Nūlosit `data`, na tekstu, kod jums vajag tīši baitus.

## Eipašeibys

| Eipašeiba | Nūklusiejums | Kas tys ir |
|---|---|---|
| `link` | `None` | `InputLine`, kuruos tekstu itei ruoda; īzeimēšonā `id` nu tuo poša dokumenta. |
| `encoding` | `"utf-8"` | Kai teksts izaskota baitūs. |
| `data` | `b""` | Baiti, kotrā rediģējumā aizvītuoti vysi. |
| `cursor` | `0` | Baits, iz kura ir kursors. |
| `low` | `False` | Voi kursors ir iz baita zamuokuo pusbaita. |

## Tausteni

| Tausteņs | Kū dora |
|---|---|
| `0`-`9`, `A`-`F` | Īstota augstuokū pusbaitu, tod zamuokū, tod īt tuoļuok; aiz gola vyspyrms teik pīlikts baits `00` |
| Left, Right | Par pusbaitu |
| Backspace | Dzēš baitu pyrma (tū, kas zam kursora, ja kursors ir iz juo zamuokuo pusbaita) |
| Delete | Dzēš baitu zam kursora |
| Up | Īprīkšejuo vadeikla, kai Shift+Tab |

Kotrs cyts drukojams tausteņs teik nūreits. Tab, Enter i Esc pīdar dialogam. Obi kursori sekoj ūtrs ūtram, i rinda palīk nu kreisuos iz lobū ari spoguļuotā ekranā.

## Verīs ari

- [`HexLine` bibliotekys rūkysgruomotā](../../../reference/navml/widgets/dialog/hex_line/hex_line.md#hexline)
- [InputLine](input-line.md), [MaskedLine](masked-line.md)
- [Dialogi i vadeiklys](../09-dialogs-and-controls.md)
