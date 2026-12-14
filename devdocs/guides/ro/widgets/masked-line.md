<!-- source: 10fdcd9cbfc8 -->
# MaskedLine

O linie ale cărei cifre au locuri fixe: o dată, o oră, un mod de fișier. Separatoarele fac parte din linie și nu pot fi
suprascrise; intră doar o cifră, într-un loc pentru una. Dedesubt este o [InputLine](input-line.md), așa că stă acolo
unde ar sta aceasta.

![Două linii cu mască într-o casetă de dialog: o dată și un mod de fișier în octal](../../en/widgets/shots/masked-line.svg)

## În marcaj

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

`mask` este forma: `9` este un loc pentru o cifră, `A` un loc pentru `a` sau `p` din `am`/`pm` al unei ore în format de
12 ore, iar orice altceva este desenat ca atare și sărit. `mask_for("%d-%m-%Y")` (din același modul) derivă o mască
dintr-un format `strftime`.

## În Python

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

`value` este tot textul, inclusiv separatoarele. O linie goală rămâne goală până intră o cifră; după aceea, un loc gol
este un spațiu, așa că verificați `value` înainte de a o citi ca dată.

## Proprietăți

| Proprietate | Implicit | Ce este |
|---|---|---|
| `mask` | `""` | Forma: `9` locul unei cifre, `A` un loc `am`/`pm`, orice altceva un literal. |
| `base` | `10` | Ce cifre ia un loc, de la `0` la `base - 1`; opt pentru un mod de fișier. |
| `page_keys` | `True` | Dacă PgUp și PgDn modifică locul cu zece; dezactivată, ele trec mai departe în afară. |
| `value` | `""` | Textul, ca la [InputLine](input-line.md). |

## Taste

| Tastă | Ce face |
|---|---|
| O cifră | Suprascrie locul de sub cursorul de text; cursorul trece la următorul |
| `a`, `p` | Setează locul `am`/`pm`, oriunde ar fi cursorul de text |
| Left, Right, Home, End | Mută între locuri |
| Up, Down | Modifică numărul de sub cursorul de text cu valoarea locului, cu transport și revenire la capăt |
| PgUp, PgDn | Modifică de zece ori pe atât |
| Delete, Backspace | Golește locul de sub cursorul de text; Backspace apoi face un pas înapoi |
| Alt+Down | Desfășoară selectorul butonului său, într-un [DateField](date-field.md) sau un [TimeField](time-field.md) |

Orice altă tastă este refuzată, inclusiv literele și lipirile, în afară de cele ale casetei de dialog.

## Vedeți și

- [`MaskedLine` în referința bibliotecii](../../../reference/navml/widgets/dialog/masked_line/masked_line.md#maskedline)
- [MaskedField](masked-field.md), [DateField](date-field.md), [TimeField](time-field.md), [InputLine](input-line.md)
- [Casete de dialog și controale](../09-dialogs-and-controls.md)
