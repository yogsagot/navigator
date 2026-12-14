<!-- source: 10fdcd9cbfc8 -->
# MaskedLine

Mstari ambao tarakimu zake zina nafasi zisizobadilika: tarehe, saa, ruhusa za faili. Vitenganishi ni sehemu ya mstari na haviwezi kuandikwa juu yake; tarakimu pekee ndiyo huingia, mahali palipotengwa kwa ajili ya moja. Chini yake ni [InputLine](input-line.md), kwa hiyo hukaa mahali ambapo InputLine ingekaa.

![Mistari miwili yenye kiolezo katika kisanduku cha mazungumzo: tarehe na ruhusa za faili kwa msingi wa nane](../../en/widgets/shots/masked-line.svg)

## Katika markup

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

`mask` ni umbo: `9` ni nafasi ya tarakimu, `A` ni nafasi ya `a` au `p` ya `am`/`pm` ya saa ya mfumo wa saa 12, na kingine chochote huchorwa kama kilivyo na kurukwa. `mask_for("%d-%m-%Y")` (katika moduli hiyo hiyo) hutoa kimoja kutoka kwenye muundo wa `strftime`.

## Katika Python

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

`value` ni maandishi yote, vitenganishi vikiwemo. Mstari mtupu hubaki mtupu hadi tarakimu iingie; baada ya hapo nafasi iliyo wazi ni kiweka nafasi (space), kwa hiyo kagua `value` kabla ya kuisoma kama tarehe.

## Sifa

| Sifa | Chaguomsingi | Ni nini |
|---|---|---|
| `mask` | `""` | Umbo: `9` nafasi ya tarakimu, `A` nafasi ya `am`/`pm`, kingine chochote ni herufi halisi. |
| `base` | `10` | Tarakimu ambazo nafasi hupokea, `0` hadi `base - 1`; nane kwa ruhusa za faili. |
| `page_keys` | `True` | Kama PgUp na PgDn hubadilisha nafasi kwa hatua ya kumi; zikizimwa, hupita nje. |
| `value` | `""` | Maandishi, kama ya [InputLine](input-line.md). |

## Vitufe

| Kitufe | Hufanya nini |
|---|---|
| Tarakimu | Huandika juu ya nafasi iliyo chini ya kishale cha kuandika; kishale huendelea kwenye inayofuata |
| `a`, `p` | Huweka nafasi ya `am`/`pm`, popote kishale kilipo |
| Left, Right, Home, End | Husogea kati ya nafasi |
| Up, Down | Hubadilisha nambari iliyo chini ya kishale kwa thamani ya nafasi hiyo, ikibeba na kuzunguka |
| PgUp, PgDn | Hubadilisha kwa mara kumi ya hiyo |
| Delete, Backspace | Huifuta nafasi iliyo chini ya kishale; kisha Backspace hurudi nyuma |
| Alt+Down | Hukunjua kichaguzi cha kitufe chake, katika [DateField](date-field.md) au [TimeField](time-field.md) |

Kila kitufe kingine kinakataliwa, herufi na kubandika vikiwemo, isipokuwa vile vya kisanduku cha mazungumzo chenyewe.

## Tazama pia

- [`MaskedLine` katika marejeo ya maktaba](../../../reference/navml/widgets/dialog/masked_line/masked_line.md#maskedline)
- [MaskedField](masked-field.md), [DateField](date-field.md), [TimeField](time-field.md), [InputLine](input-line.md)
- [Visanduku vya mazungumzo na vidhibiti](../09-dialogs-and-controls.md)
