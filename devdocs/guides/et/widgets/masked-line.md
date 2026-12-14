<!-- source: 10fdcd9cbfc8 -->
# MaskedLine

Rida, mille numbritel on kindlad kohad: kuupäev, kellaaeg, faili režiim. Eraldajad on rea osa ja neid ei saa üle
kirjutada; sisse läheb ainult number ja ainult numbri jaoks mõeldud kohta. All on [InputLine](input-line.md), nii et
see asub seal, kus see asuks.

![Kaks maskiga rida dialoogiaknas: kuupäev ja kaheksandsüsteemis faili režiim](../../en/widgets/shots/masked-line.svg)

## Märgistuses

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

`mask` on kuju: `9` on koht numbrile, `A` koht 12-tunnise kellaaja `am`/`pm` tähele `a` või `p` ja kõik muu
joonistatakse sellisena, nagu see on, ning astutakse üle. `mask_for("%d-%m-%Y")` (samas moodulis) tuletab maski
`strftime`-vormingust.

## Pythonis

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

`value` on kogu tekst koos eraldajatega. Tühi rida jääb tühjaks, kuni sinna sisestatakse number; pärast seda on tühi
koht tühik, seega kontrollige `value` enne, kui seda kuupäevana loete.

## Omadused

| Omadus | Vaikimisi | Mis see on |
|---|---|---|
| `mask` | `""` | Kuju: `9` numbri koht, `A` `am`/`pm` koht, kõik muu literaal. |
| `base` | `10` | Milliseid numbreid koht võtab, `0` kuni `base - 1`; faili režiimi jaoks kaheksa. |
| `page_keys` | `True` | Kas PgUp ja PgDn muudavad kohta kümne võrra; väljas olles antakse need edasi väljapoole. |
| `value` | `""` | Tekst, nagu klassil [InputLine](input-line.md). |

## Klahvid

| Klahv | Mida see teeb |
|---|---|
| Number | Kirjutab üle koha tekstikursori all; tekstikursor liigub järgmisele |
| `a`, `p` | Seab `am`/`pm` koha, ükskõik kus tekstikursor on |
| Left, Right, Home, End | Liigub kohtade vahel |
| Up, Down | Muudab tekstikursori all olevat arvu koha väärtuse võrra, ülekande ja ringiga |
| PgUp, PgDn | Muudab kümme korda rohkem |
| Delete, Backspace | Tühjendab koha tekstikursori all; Backspace astub seejärel tagasi |
| Alt+Down | Avab oma nupu valija klassis [DateField](date-field.md) või [TimeField](time-field.md) |

Kõigist muudest klahvidest keeldutakse, ka tähtedest ja kleepimisest, välja arvatud dialoogiakna enda omad.

## Vaata ka

- [`MaskedLine` teegi teatmikus](../../../reference/navml/widgets/dialog/masked_line/masked_line.md#maskedline)
- [MaskedField](masked-field.md), [DateField](date-field.md), [TimeField](time-field.md), [InputLine](input-line.md)
- [Dialoogiaknad ja juhtelemendid](../09-dialogs-and-controls.md)
