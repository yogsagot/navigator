<!-- source: b45439e2b546 -->
# Spinner

Një qelizë që rrotullohet ndërsa puna vazhdon: për punë fundi i së cilës nuk mund të parashikohet, që një kuti që thotë
*Reading file* të mos duket si një program i ngecur. Ecën vetë përpara, çdo `interval` milisekonda, sa kohë që është
në ekran.

![Një kuti që lexon një skedar, me një spinner që rrotullohet pranë mesazhit](../../en/widgets/shots/spinner.svg)

## Në shënjim

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText
from navml.widgets.spinner import Spinner

#: Work of unknown length.
ReadingBox(Dialog):
    modal_width: 34
    modal_height: 5
    title: ""
    buttons: "none"

    Spinner:
        id: spinner
        x: 9
        y: 2
        width: 1
        height: 1

    StaticText:
        x: 11
        y: 2
        width: 20
        text: "Reading file"
```

## Në Python

<!-- shot: 40x10 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText
from navml.widgets.spinner import Spinner


def example() -> Dialog:
    dialog = Dialog(title="", buttons="none", modal_width=34, modal_height=5)
    Spinner(parent=dialog, x=9, y=2, width=1, height=1)
    StaticText(parent=dialog, x=11, y=2, width=20, text="Reading file")
    return dialog
```

Fillon të rrotullohet kur montohet dhe ndalet kur hiqet: asgjë për t'u nisur ose ndalur me dorë. Vendosni `interval` në
`0` për ta mbajtur të palëvizur, ose fshiheni (`visible`) sapo të mbarojë puna.

## Vetitë

| Vetia | Parazgjedhja | Çfarë është |
|---|---|---|
| `interval` | `100` | Milisekondat mes kuadrove; `0` ose më pak e mban të palëvizur. |
| `frame` | `0` | Cili kuadër po shfaqet; numëron lart pa fund, qeliza e shfaq atë sipas modulit të gjatësisë së grupit. |

| Vetia e stilit | Parazgjedhja | Çfarë është |
|---|---|---|
| `frames` | `auto` | Shenjat nëpër të cilat rrotullohet: `auto` dhe `dos` (`▌▀▐▄`), `braille` (`⠋⠙⠹…`) ose `ascii`. |

Vlerat e veta i caktohen pas ndërtimit (`spinner.interval = 0`), nuk jepen si fjalë kyçe.

## Shihni edhe

- [`Spinner` në referencën e bibliotekës](../../../reference/navml/widgets/spinner/spinner.md#spinner)
- [ProgressBar](progress-bar.md) për punë gjatësia e së cilës dihet
- [Timer](timer.md), që punon me të njëjtën orë
