<!-- source: b45439e2b546 -->
# Spinner

Jedna bunka, ktorá sa točí, kým práca prebieha: pre prácu, ktorej koniec sa nedá určiť, aby rámček s textom *Čítanie
súboru* nevyzeral ako zamrznutý program. Posúva sa sama, každých `interval` milisekúnd, kým je na obrazovke.

![Rámček, ktorý číta súbor, a vedľa jeho správy točiaci sa spinner](../../en/widgets/shots/spinner.svg)

## V značkovaní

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

## V Pythone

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

Začne sa točiť, keď sa pripojí, a zastaví sa, keď sa odstráni: nič netreba spúšťať ani zastavovať ručne. Nastavte
`interval` na `0`, aby stál, alebo ho po skončení práce skryte (`visible`).

## Vlastnosti

| Vlastnosť | Predvolená hodnota | Čo to je |
|---|---|---|
| `interval` | `100` | Milisekundy medzi snímkami; `0` alebo menej ho zastaví. |
| `frame` | `0` | Ktorá snímka sa zobrazuje; počíta donekonečna nahor, bunka ju ukazuje modulo dĺžka sady. |

| Vlastnosť štýlu | Predvolená hodnota | Čo to je |
|---|---|---|
| `frames` | `auto` | Znaky, ktorými sa točí: `auto` a `dos` (`▌▀▐▄`), `braille` (`⠋⠙⠹…`) alebo `ascii`. |

Jeho vlastné hodnoty sa priraďujú po vytvorení (`spinner.interval = 0`), neodovzdávajú sa ako kľúčové slová.

## Pozri tiež

- [`Spinner` v referenčnej príručke knižnice](../../../reference/navml/widgets/spinner/spinner.md#spinner)
- [ProgressBar](progress-bar.md) pre prácu, ktorej dĺžka je známa
- [Timer](timer.md), ktorý beží na rovnakých hodinách
