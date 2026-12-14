<!-- source: 10fdcd9cbfc8 -->
# MaskedLine

Redak čije znamenke imaju stalna mjesta: datum, vrijeme, način pristupa datoteci. Razdjelnici su dio retka i ne mogu
se pretipkati; ulazi samo znamenka, i to na mjesto za znamenku. Ispod je [InputLine](input-line.md), pa stoji ondje
gdje bi stajao i on.

![Dva maskirana retka u dijaloškom okviru: datum i oktalni način pristupa datoteci](../../en/widgets/shots/masked-line.svg)

## U označavanju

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

`mask` je oblik: `9` je mjesto za znamenku, `A` mjesto za `a` ili `p` od `am`/`pm` u 12-satnom vremenu, a sve ostalo
iscrtava se kakvo jest i preskače. `mask_for("%d-%m-%Y")` (u istom modulu) izvodi masku iz formata za `strftime`.

## U Pythonu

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

`value` je cijeli tekst, s razdjelnicima. Prazan redak ostaje prazan dok ne uđe znamenka; nakon toga je prazno mjesto
razmak, pa provjerite `value` prije nego što ga pročitate kao datum.

## Svojstva

| Svojstvo | Zadano | Što je |
|---|---|---|
| `mask` | `""` | Oblik: `9` mjesto za znamenku, `A` mjesto za `am`/`pm`, sve ostalo doslovni znak. |
| `base` | `10` | Koje znamenke mjesto prima, od `0` do `base - 1`; osam za način pristupa datoteci. |
| `page_keys` | `True` | Pomiču li PgUp i PgDn mjesto za deset; isključeno, prosljeđuju se prema van. |
| `value` | `""` | Tekst, kao kod [InputLine](input-line.md). |

## Tipke

| Tipka | Što radi |
|---|---|
| Znamenka | Prepisuje mjesto pod pokazivačem teksta; pokazivač prelazi na sljedeće |
| `a`, `p` | Postavlja mjesto za `am`/`pm`, gdje god bio pokazivač teksta |
| Left, Right, Home, End | Pomiču između mjesta |
| Up, Down | Mijenjaju broj pod pokazivačem teksta za vrijednost mjesta, s prijenosom i kruženjem |
| PgUp, PgDn | Mijenjaju za deset puta toliko |
| Delete, Backspace | Brišu mjesto pod pokazivačem teksta; Backspace zatim ide korak natrag |
| Alt+Down | Otvara birač svog gumba, u [DateField](date-field.md) ili [TimeField](time-field.md) |

Svaka se druga tipka odbija, uključujući slova i lijepljenje, osim tipki samog dijaloškog okvira.

## Vidi također

- [`MaskedLine` u referentnom priručniku knjižnice](../../../reference/navml/widgets/dialog/masked_line/masked_line.md#maskedline)
- [MaskedField](masked-field.md), [DateField](date-field.md), [TimeField](time-field.md), [InputLine](input-line.md)
- [Dijaloški okviri i kontrole](../09-dialogs-and-controls.md)
