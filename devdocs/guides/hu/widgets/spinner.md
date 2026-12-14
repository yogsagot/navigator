<!-- source: b45439e2b546 -->
# Spinner

Egyetlen cella, amely forog, amíg a munka zajlik: olyan munkához, amelynek a vége nem látható előre, hogy egy
*Reading file* feliratú doboz ne tűnjön lefagyott programnak. Magától lép tovább, minden `interval`
ezredmásodpercben, amíg a képernyőn van.

![Egy fájlt olvasó doboz, az üzenete mellett forgó jelzővel](../../en/widgets/shots/spinner.svg)

## A jelölőnyelvben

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

## Pythonban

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

Csatlakoztatáskor kezd forogni, és eltávolításkor áll meg: semmit sem kell kézzel elindítani vagy leállítani.
Állítsa az `interval` értékét `0`-ra, hogy megálljon, vagy rejtse el (`visible`), amint a munka kész.

## Tulajdonságok

| Tulajdonság | Alapérték | Mi ez |
|---|---|---|
| `interval` | `100` | Ezredmásodpercek két képkocka között; `0` vagy kevesebb megállítja. |
| `frame` | `0` | Melyik képkocka látszik; a végtelenségig számol felfelé, a cella a készlet hosszával vett maradékát mutatja. |

| Stílustulajdonság | Alapérték | Mi ez |
|---|---|---|
| `frames` | `auto` | A karakterek, amelyeken végigforog: `auto` és `dos` (`▌▀▐▄`), `braille` (`⠋⠙⠹…`) vagy `ascii`. |

A saját értékeit létrehozás után kell megadni (`spinner.interval = 0`), nem kulcsszóként átadni.

## Lásd még

- [`Spinner` a könyvtári referenciában](../../../reference/navml/widgets/spinner/spinner.md#spinner)
- [ProgressBar](progress-bar.md) olyan munkához, amelynek hossza ismert
- [Timer](timer.md), amely ugyanazon az órán fut
