<!-- source: b45439e2b546 -->
# Spinner

Jedna komórka, która się obraca, dopóki trwa praca: dla pracy, której końca nie da się przewidzieć, żeby okienko z
napisem *Odczyt pliku* nie wyglądało jak zawieszony program. Przesuwa się sama co `interval` milisekund, dopóki jest
na ekranie.

![Okienko odczytujące plik, obok komunikatu obracający się wskaźnik](../../en/widgets/shots/spinner.svg)

## W znacznikach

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

## W Pythonie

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

Zaczyna się obracać po zamontowaniu i przestaje po usunięciu: niczego nie trzeba uruchamiać ani zatrzymywać ręcznie.
Żeby go zatrzymać, należy ustawić `interval` na `0` albo ukryć go (`visible`) po zakończeniu pracy.

## Właściwości

| Właściwość | Domyślnie | Co to jest |
|---|---|---|
| `interval` | `100` | Milisekundy między klatkami; `0` lub mniej go zatrzymuje. |
| `frame` | `0` | Która klatka jest pokazywana; licznik rośnie bez końca, a komórka pokazuje go modulo długość zestawu. |

| Właściwość stylu | Domyślnie | Co to jest |
|---|---|---|
| `frames` | `auto` | Znaki, przez które się obraca: `auto` i `dos` (`▌▀▐▄`), `braille` (`⠋⠙⠹…`) albo `ascii`. |

Jego własne wartości przypisuje się po utworzeniu (`spinner.interval = 0`), a nie przekazuje jako argumenty nazwane.

## Zobacz też

- [`Spinner` w dokumentacji biblioteki](../../../reference/navml/widgets/spinner/spinner.md#spinner)
- [ProgressBar](progress-bar.md) dla pracy o znanej długości
- [Timer](timer.md), który działa na tym samym zegarze
