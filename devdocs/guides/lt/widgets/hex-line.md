<!-- source: 3ba862d1356b -->
# HexLine

Kitos eilutės teksto baitai šešioliktainėmis poromis, redaguojami šešioliktainiu pavidalu: DOS Navigator `THexLine`,
kurį peržiūros programos langelis *Paieška* deda po *Ieškoti*. Ji rodo ir redaguoja [InputLine](input-line.md),
kurią nurodo jos `link`, tekstą; rašymas bet kurioje iš jų keičia abi.

![Dialogo langas su teksto eilute, o po ja – tas pats tekstas šešioliktainiais baitais](../../en/widgets/shots/hex-line.svg)

## Žymėjime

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

## Python kalba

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

`data` laiko baitus. Tai tekstas koduote `encoding`, tačiau šešioliktainis redagavimas gali sukurti baitų, kurie toje
koduotėje nėra tekstas (`FF` UTF-8 koduotėje): `data` juos išsaugo, o teksto eilutė rodo `U+FFFD` vietoj to, kas
neiškoduojama. Kai jums reikia baitų, skaitykite `data`, o ne tekstą.

## Savybės

| Savybė | Numatytoji reikšmė | Kas tai yra |
|---|---|---|
| `link` | `None` | `InputLine`, kurios tekstą ši rodo; žymėjime – `id` iš to paties dokumento. |
| `encoding` | `"utf-8"` | Kaip tekstas užrašomas baitais. |
| `data` | `b""` | Baitai, keičiami visi iš karto po kiekvieno redagavimo. |
| `cursor` | `0` | Baitas, ant kurio yra žymeklis. |
| `low` | `False` | Ar žymeklis yra ant jaunesniojo baito pusbaičio. |

## Klavišai

| Klavišas | Ką jis daro |
|---|---|
| `0`-`9`, `A`-`F` | Nustato vyresnįjį pusbaitį, tada jaunesnįjį, tada pereina toliau; už pabaigos pirmiau pridedamas baitas `00` |
| Left, Right | Pereina per pusbaitį |
| Backspace | Ištrina baitą prieš žymeklį (esantį po žymekliu, kai šis ant jaunesniojo pusbaičio) |
| Delete | Ištrina baitą po žymekliu |
| Up | Ankstesnis valdymo elementas, kaip Shift+Tab |

Bet kuris kitas spausdinamas klavišas praryjamas. Tab, Enter ir Esc priklauso dialogo langui. Abu žymekliai seka
vienas kitą, o eilutė lieka iš kairės į dešinę ir veidrodiniame ekrane.

## Taip pat žr.

- [`HexLine` bibliotekos žinyne](../../../reference/navml/widgets/dialog/hex_line/hex_line.md#hexline)
- [InputLine](input-line.md), [MaskedLine](masked-line.md)
- [Dialogo langai ir valdymo elementai](../09-dialogs-and-controls.md)
