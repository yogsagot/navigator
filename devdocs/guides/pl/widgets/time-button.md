<!-- source: 5f9aca1879be -->
# TimeButton

Przycisk `▐↓▌` obok wiersza godziny i rozwijany przez niego `TimePicker`: mała tarcza zegara z godzinami, minutami
i sekundami obok siebie oraz strzałką nad i pod każdą z nich. Przycisk odczytuje swój wiersz według `time_format`,
otwiera się na tej godzinie (albo na bieżącej) i zapisuje wybraną godzinę z powrotem w tej samej pisowni.
[TimeField](time-field.md) to podpis, wiersz i ten przycisk w jednym.

![Wiersz godziny z selektorem rozwiniętym na 09:30:00](../../en/widgets/shots/time-button.svg)

## W znacznikach

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.masked_line import MaskedLine, mask_for
from navml.widgets.dialog.time_button import TimeButton

#: A time line and its picker, laid out by hand.
MeetingDialog(Dialog):
    modal_width: 40
    modal_height: 8
    title: "Meeting"

    Label:
        x: 2
        y: 2
        width: 10
        text: "~B~egins at"
        link: hour

    MaskedLine:
        id: hour
        x: 13
        y: 2
        width: 10
        mask: mask_for("%H:%M:%S")

    TimeButton:
        id: picker
        x: 23
        y: 2
        width: 3
        height: 1
        link: hour
        time_format: "%H:%M:%S"
```

`link` wskazuje wiersz, który przycisk odczytuje i wypełnia. Alt+Down w wierszu rozwija selektor, tak jak kliknięcie
przycisku.

## W Pythonie

<!-- shot: 44x14 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.masked_line import MaskedLine, mask_for
from navml.widgets.dialog.time_button import TimeButton


def example() -> Dialog:
    dialog = Dialog(title="Meeting", modal_width=40, modal_height=8)
    hour = MaskedLine(parent=dialog, x=13, y=2, width=10, mask=mask_for("%H:%M:%S"), value="09:30:00")
    Label(parent=dialog, x=2, y=2, width=10, text="~B~egins at", link=hour)
    TimeButton(parent=dialog, x=23, y=2, width=3, height=1, link=hour, time_format="%H:%M:%S")
    return dialog
```

`button.open()` rozwija selektor z kodu; zwraca `TimePicker` albo `None`, gdy wiersz nie może przyjąć godziny.

## TimePicker

| Właściwość `TimePicker` | Domyślnie | Co to jest |
|---|---|---|
| `values` | `(0, 0, 0)` | Godziny, minuty i sekundy, zawsze w formacie 24-godzinnym. |
| `column` | `0` | Którą z nich zmieniają klawisze: 0, 1 lub 2. |
| `seconds` | `True` | Czy sekundy są pokazywane i zmieniane. |
| `twelve` | `False` | Czy godzina jest pokazywana od 1 do 12, z kolumną `am`/`pm` na końcu. |

Przycisk ustawia `seconds` i `twelve` na podstawie swojego formatu: `%S` pokazuje sekundy, `%p` kolumnę `am`/`pm`.

## Właściwości

| Właściwość | Domyślnie | Co to jest |
|---|---|---|
| `link` | `None` | Wiersz, który przycisk odczytuje i wypełnia. |
| `time_format` | `"%H:%M:%S"` | Jak wiersz zapisuje godzinę, w dyrektywach `strftime`. |

## Klawisze

W wierszu:

| Klawisz | Co robi |
|---|---|
| Alt+Down | Rozwija selektor |
| Up, Down | Zmienia godzinę o pozycję pod karetką |

W selektorze:

| Klawisz | Co robi |
|---|---|
| Left, Right, Tab, Shift+Tab | Wybiera godziny, minuty lub sekundy |
| Up, Down | Zmienia wybraną wartość o jeden, z zawijaniem |
| PgUp, PgDn | Zmienia ją o dziesięć |
| dwie cyfry | Ustawiają ją i przechodzą do następnej |
| N | Teraz |
| A, P | Przed południem lub po południu, na tarczy 12-godzinnej |
| Enter | Wybiera: godzina trafia do wiersza |
| Esc | Zamyka, zostawiając wiersz bez zmian |

Kliknięcie liczby ją wybiera, kliknięcie `▲` lub `▼` ją zmienia, a kółko myszy nad liczbą zmienia właśnie ją.

## Zobacz też

- [`TimeButton` w dokumentacji biblioteki](../../../reference/navml/widgets/dialog/time_button/time_button.md#timebutton)
- [TimeField](time-field.md), [DateButton](date-button.md), [MaskedLine](masked-line.md)
- [Okna dialogowe i kontrolki](../09-dialogs-and-controls.md)
