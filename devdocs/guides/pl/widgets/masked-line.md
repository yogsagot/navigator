<!-- source: 10fdcd9cbfc8 -->
# MaskedLine

Wiersz, którego cyfry mają stałe miejsca: data, godzina, tryb pliku. Separatory są częścią wiersza i nie można ich
nadpisać; wchodzi tylko cyfra, w miejsce przeznaczone dla cyfry. Pod spodem to [InputLine](input-line.md), więc stoi
tam, gdzie stałby on.

![Dwa wiersze z maską w oknie dialogowym: data i ósemkowy tryb pliku](../../en/widgets/shots/masked-line.svg)

## W znacznikach

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.masked_line import MaskedLine

#: Set a file's date and mode.
StampDialog(Dialog):
    modal_width: 36
    modal_height: 11
    title: "Stamp"

    Label:
        x: 2
        y: 2
        width: 8
        text: "~D~ate"
        link: date

    MaskedLine:
        id: date
        x: 11
        y: 2
        width: 12
        mask: "99-99-9999"

    Label:
        x: 2
        y: 4
        width: 8
        text: "~M~ode"
        link: mode

    MaskedLine:
        id: mode
        x: 11
        y: 4
        width: 6
        mask: "9999"
        base: 8
```

`mask` to kształt: `9` to miejsce na cyfrę, `A` miejsce na `a` lub `p` z `am`/`pm` godziny w formacie 12-godzinnym,
a wszystko inne jest rysowane jako ono samo i przeskakiwane. `mask_for("%d-%m-%Y")` (w tym samym module) wyprowadza
maskę z formatu `strftime`.

## W Pythonie

<!-- shot: 42x13 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.masked_line import MaskedLine


def example() -> Dialog:
    dialog = Dialog(title="Stamp", modal_width=36, modal_height=11)
    date = MaskedLine(parent=dialog, x=11, y=2, width=12, mask="99-99-9999", value="31-12-1999")
    mode = MaskedLine(parent=dialog, x=11, y=4, width=6, mask="9999", base=8, value="0644")
    Label(parent=dialog, x=2, y=2, width=8, text="~D~ate", link=date)
    Label(parent=dialog, x=2, y=4, width=8, text="~M~ode", link=mode)
    return dialog
```

`value` to cały tekst, łącznie z separatorami. Pusty wiersz pozostaje pusty, dopóki nie wejdzie cyfra; potem puste
miejsce jest spacją, więc przed odczytaniem `value` jako daty trzeba ją sprawdzić.

## Właściwości

| Właściwość | Domyślnie | Co to jest |
|---|---|---|
| `mask` | `""` | Kształt: `9` miejsce na cyfrę, `A` miejsce na `am`/`pm`, wszystko inne to literał. |
| `base` | `10` | Jakie cyfry przyjmuje miejsce, od `0` do `base - 1`; osiem dla trybu pliku. |
| `page_keys` | `True` | Czy PgUp i PgDn zmieniają miejsce o dziesięć; wyłączone przekazują klawisze dalej na zewnątrz. |
| `value` | `""` | Tekst, jak w [InputLine](input-line.md). |

## Klawisze

| Klawisz | Co robi |
|---|---|
| Cyfra | Nadpisuje miejsce pod karetką; karetka przechodzi do następnego |
| `a`, `p` | Ustawia miejsce `am`/`pm`, gdziekolwiek jest karetka |
| Left, Right, Home, End | Przechodzi między miejscami |
| Up, Down | Zmienia liczbę pod karetką o wartość miejsca, z przeniesieniem i zawijaniem |
| PgUp, PgDn | Zmienia o dziesięciokrotność tego |
| Delete, Backspace | Czyści miejsce pod karetką; Backspace potem cofa się o krok |
| Alt+Down | Rozwija selektor swojego przycisku w [DateField](date-field.md) lub [TimeField](time-field.md) |

Każdy inny klawisz jest odrzucany, łącznie z literami i wklejaniem, poza klawiszami samego okna dialogowego.

## Zobacz też

- [`MaskedLine` w dokumentacji biblioteki](../../../reference/navml/widgets/dialog/masked_line/masked_line.md#maskedline)
- [MaskedField](masked-field.md), [DateField](date-field.md), [TimeField](time-field.md), [InputLine](input-line.md)
- [Okna dialogowe i kontrolki](../09-dialogs-and-controls.md)
