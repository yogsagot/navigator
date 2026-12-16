<!-- source: b45439e2b546 -->
# Spinner

Şaneyek ku dema kar berdewam dike dizivire: ji bo karekî ku nayê zanîn kengî diqede, da ku qutiyeke ku dibêje *Reading
file* mîna bernameyeke daliqandî xuya neke. Ew bi xwe, her `interval` mîlîçirkeyan, pêş ve diçe, dema ku li ser
ekranê ye.

![Qutiyek ku pelekê dixwîne, spinnerek li kêleka peyama wê dizivire](../../en/widgets/shots/spinner.svg)

## Di nîşankirinê de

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

## Di Python-ê de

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

Dema mount dibe dest bi zivirînê dike û dema tê rakirin radiweste: tiştek nîne ku bi destan were destpêkirin an
rawestandin. `interval`-ê bike `0` da ku bisekine, an gava kar qediya wê veşêre (`visible`).

## Taybetmendî

| Taybetmendî | Pêşdanasîn | Çi ye |
|---|---|---|
| `interval` | `100` | Mîlîçirkeyên di navbera çarçoveyan de; `0` an kêmtir wê disekinîne. |
| `frame` | `0` | Kîjan çarçove xuya dibe; ew her û her zêde dibe, şane wê li gorî modulo-ya dirêjahiya komê nîşan dide. |

| Taybetmendiya şêwazê | Pêşdanasîn | Çi ye |
|---|---|---|
| `frames` | `auto` | Tîpên ku pê dizivire: `auto` û `dos` (`▌▀▐▄`), `braille` (`⠋⠙⠹…`) an `ascii`. |

Nirxên wê yên xwe piştî avakirinê tên dayîn (`spinner.interval = 0`), ne wekî keyword tên şandin.

## Binêre jî

- [`Spinner` di referansa pirtûkxaneyê de](../../../reference/navml/widgets/spinner/spinner.md#spinner)
- [ProgressBar](progress-bar.md) ji bo karekî ku dirêjahiya wê tê zanîn
- [Timer](timer.md), ku li ser heman saetê dixebite
