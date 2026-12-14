<!-- source: b45439e2b546 -->
# Spinner

Jedna buňka, která se otáčí, dokud práce probíhá: pro práci, jejíž konec nelze určit, aby okno s textem *Čtení
souboru* nevypadalo jako zamrzlý program. Posouvá se samo, každých `interval` milisekund, dokud je na obrazovce.

![Okno čtoucí soubor, vedle jeho zprávy se otáčí indikátor činnosti](../../en/widgets/shots/spinner.svg)

## Ve značkování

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

## V Pythonu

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

Otáčet se začne, když je připojen, a přestane, když je odstraněn: nic se nespouští ani nezastavuje ručně. Nastavte
`interval` na `0`, aby se zastavil, nebo jej po dokončení práce skryjte (`visible`).

## Vlastnosti

| Vlastnost | Výchozí | Co to je |
|---|---|---|
| `interval` | `100` | Milisekundy mezi snímky; `0` nebo méně jej zastaví. |
| `frame` | `0` | Který snímek se ukazuje; počítá neustále nahoru, buňka jej ukazuje modulo délky sady. |

| Vlastnost stylu | Výchozí | Co to je |
|---|---|---|
| `frames` | `auto` | Znaky, kterými se otáčí: `auto` a `dos` (`▌▀▐▄`), `braille` (`⠋⠙⠹…`) nebo `ascii`. |

Jeho vlastní hodnoty se přiřazují po konstrukci (`spinner.interval = 0`), nepředávají se jako klíčové argumenty.

## Viz také

- [`Spinner` v referenční příručce knihovny](../../../reference/navml/widgets/spinner/spinner.md#spinner)
- [ProgressBar](progress-bar.md) pro práci, jejíž délka je známa
- [Timer](timer.md), který běží na stejných hodinách
