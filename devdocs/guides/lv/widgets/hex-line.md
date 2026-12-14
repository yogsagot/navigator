<!-- source: 3ba862d1356b -->
# HexLine

Citas rindas teksta baiti kā heksadecimāli pāri, rediģējami kā heksadecimāli skaitļi: DOS Navigator `THexLine`, ko
skatītāja lodziņš *Meklēt* novieto zem lauka *Meklēt*. Tā rāda un rediģē tās [InputLine](input-line.md) tekstu, ko
nosauc tās `link`; rakstīšana jebkurā no tām maina abas.

![Dialogs ar teksta rindu un zem tās tas pats teksts kā heksadecimāli baiti](../../en/widgets/shots/hex-line.svg)

## Iezīmēšanā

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

`data` glabā baitus. Tie ir teksts kodējumā `encoding`, taču heksadecimāls labojums var radīt baitus, kas tajā nav
teksts (`FF` UTF-8 kodējumā): `data` tos patur, un teksta rinda rāda `U+FFFD` tam, ko nevar atkodēt. Nolasiet `data`,
nevis tekstu, ja jums vajag tieši baitus.

## Īpašības

| Īpašība | Noklusējums | Kas tā ir |
|---|---|---|
| `link` | `None` | `InputLine`, kuras tekstu šī rāda; iezīmēšanā -- `id` no tā paša dokumenta. |
| `encoding` | `"utf-8"` | Kā teksts izskatās baitos. |
| `data` | `b""` | Baiti, kas katrā labojumā tiek aizstāti pilnībā. |
| `cursor` | `0` | Baits, uz kura ir kursors. |
| `low` | `False` | Vai kursors ir uz baita zemākā pusbaita. |

## Taustiņi

| Taustiņš | Ko tas dara |
|---|---|
| `0`-`9`, `A`-`F` | Iestata augstāko pusbaitu, tad zemāko, tad virzās tālāk; aiz beigām vispirms tiek pievienots baits `00` |
| Left, Right | Pārvietojas par pusbaitu |
| Backspace | Dzēš iepriekšējo baitu (to, kas zem kursora, ja kursors ir uz zemākā pusbaita) |
| Delete | Dzēš baitu zem kursora |
| Up | Iepriekšējā vadīkla, kā Shift+Tab |

Jebkurš cits drukājams taustiņš tiek norīts. Tab, Enter un Esc pieder dialogam. Abi kursori seko viens otram, un
rinda paliek no kreisās uz labo arī spoguļotā ekrānā.

## Skatīt arī

- [`HexLine` bibliotēkas rokasgrāmatā](../../../reference/navml/widgets/dialog/hex_line/hex_line.md#hexline)
- [InputLine](input-line.md), [MaskedLine](masked-line.md)
- [Dialogi un vadīklas](../09-dialogs-and-controls.md)
