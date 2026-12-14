<!-- source: b45439e2b546 -->
# Spinner

Viena šūna, kas griežas, kamēr notiek darbs: darbam, kura beigas nevar paredzēt, lai lodziņš ar uzrakstu
*Lasa failu* neizskatītos pēc programmas, kas uzkārusies. Tā pati virzās uz priekšu ik pēc `interval` milisekundēm,
kamēr ir ekrānā.

![Lodziņš, kas lasa failu, blakus ziņojumam griežas indikators](../../en/widgets/shots/spinner.svg)

## Iezīmēšanā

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

## Python kodā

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

Tā sāk griezties, kad tiek piestiprināta, un apstājas, kad tiek noņemta: nekas nav jāsāk vai jāaptur ar roku.
Iestatiet `interval` uz `0`, lai to apturētu, vai paslēpiet to (`visible`), kad darbs ir paveikts.

## Īpašības

| Īpašība | Noklusējums | Kas tā ir |
|---|---|---|
| `interval` | `100` | Milisekundes starp kadriem; `0` vai mazāk to aptur. |
| `frame` | `0` | Kurš kadrs ir redzams; tas skaitās uz augšu bezgalīgi, šūna to rāda pēc moduļa no kopas garuma. |

| Stila īpašība | Noklusējums | Kas tā ir |
|---|---|---|
| `frames` | `auto` | Rakstzīmes, caur kurām tā griežas: `auto` un `dos` (`▌▀▐▄`), `braille` (`⠋⠙⠹…`) vai `ascii`. |

Tās pašas vērtības piešķir pēc izveides (`spinner.interval = 0`), nevis nodod kā atslēgvārdus.

## Skatīt arī

- [`Spinner` bibliotēkas rokasgrāmatā](../../../reference/navml/widgets/spinner/spinner.md#spinner)
- [ProgressBar](progress-bar.md) darbam, kura garums ir zināms
- [Timer](timer.md), kas darbojas uz tā paša pulksteņa
