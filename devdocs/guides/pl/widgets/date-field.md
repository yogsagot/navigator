<!-- source: 9a294b3f4fbf -->
# DateField

Podpis, wiersz z datą i przycisk `▐↓▌`, który rozwija kalendarz, by z niego wybrać datę: [Field](field.md), którego
przyciskiem historii jest [DateButton](date-button.md). Wiersz to [MaskedLine](masked-line.md) z cyframi w miejscach,
które wyznacza im `date_format`.

![Pole daty z wartością 15-03-2026 w oknie dialogowym](../../en/widgets/shots/date-field.svg)

## W znacznikach

```nml
from navml.widgets.dialog.date_field import DateField
from navml.widgets.dialog.dialog import Dialog

#: Ask when a task is due.
DueDialog(Dialog):
    modal_width: 40
    modal_height: 8
    title: "Due date"

    DateField:
        id: due
        x: 2
        y: 2
        width: 26
        height: 1
        label_text: "~D~ue on"
        label_width: 10
        date_format: "%d-%m-%Y"
```

W odróżnieniu od [Field](field.md) `DateField` nie ma własnej wysokości: trzeba napisać `height: 1`. `value` to
tekst wiersza, zapisany tak, jak go zapisuje `date_format`. Ustawia się go z Pythona
(`dialog.due.value = "15-03-2026"`) i tak samo odczytuje; `datetime.datetime.strptime(value, format)` zamienia go w
datę.

## W Pythonie

<!-- shot: 44x10 -->
```python
from navml.widgets.dialog.date_field import DateField
from navml.widgets.dialog.dialog import Dialog


def example() -> Dialog:
    dialog = Dialog(title="Due date", modal_width=40, modal_height=8)
    due = DateField(parent=dialog, x=2, y=2, width=26, height=1, label_text="~D~ue on", label_width=10,
                    date_format="%d-%m-%Y")
    due.value = "15-03-2026"    # an alias of the line's value: set once the field is built
    return dialog
```

## Właściwości

| Właściwość | Domyślnie | Co to jest |
|---|---|---|
| `label_text` | `""` | Podpis z jednym fragmentem `~A~`. |
| `label_width` | `12` | Ile kolumn zajmuje podpis, zanim zacznie się wiersz. |
| `date_format` | `"%d-%m-%Y"` | Jak wiersz zapisuje datę, w dyrektywach `strftime`. |
| `value` | `""` | Tekst w wierszu (alias `value` jego `MaskedLine`). |

Jego dzieci mają identyfikatory: `caption` ([Label](label.md)), `entry` ([MaskedLine](masked-line.md)) i `picker`
([DateButton](date-button.md)).

## Klawisze

| Klawisz | Co robi |
|---|---|
| cyfry | Wpisywane w miejsca, które wyznacza im format |
| Up, Down | Zmieniają datę o krok miejsca pod karetką: dzień lub dziesięć, miesiąc lub dziesięć, rok aż do tysiąca |
| Alt+Down | Rozwija kalendarz |
| Alt+litera | Wyróżniona litera podpisu przenosi fokus na wiersz |

Zmiana przenosi się tak jak w kalendarzu: `31-10-2026` plus dzień to `01-11-2026`.

## Zobacz też

- [`DateField` w dokumentacji biblioteki](../../../reference/navml/widgets/dialog/date_field/date_field.md#datefield)
- [DateButton](date-button.md), [TimeField](time-field.md), [MaskedField](masked-field.md), [Field](field.md)
- [Okna dialogowe i kontrolki](../09-dialogs-and-controls.md)
