<!-- source: 10fdcd9cbfc8 -->
# MaskedLine

Një rresht shifrat e të cilit kanë vende të fiksuara: një datë, një orë, një mënyrë skedari. Ndarësit janë pjesë e
rreshtit dhe nuk mund të mbishkruhen; hyn vetëm një shifër, në një vend për të. Poshtë tij është një
[InputLine](input-line.md), kështu që qëndron aty ku do të qëndronte ai.

![Dy rreshta me maskë në një kuti dialogu: një datë dhe një mënyrë skedari oktale](../../en/widgets/shots/masked-line.svg)

## Në shënjim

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

`mask` është forma: `9` është vendi për një shifër, `A` vendi për `a` ose `p` të `am`/`pm` të një ore 12-orëshe, dhe
çdo gjë tjetër vizatohet ashtu siç është dhe kapërcehet. `mask_for("%d-%m-%Y")` (në të njëjtin modul) nxjerr një të
tillë nga një format `strftime`.

## Në Python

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

`value` është i gjithë teksti, përfshirë ndarësit. Një rresht bosh mbetet bosh derisa të hyjë një shifër; pas kësaj
një vend i zbrazët është një hapësirë, prandaj kontrollojeni `value` përpara se ta lexoni si datë.

## Vetitë

| Vetia | Parazgjedhja | Çfarë është |
|---|---|---|
| `mask` | `""` | Forma: `9` vendi i një shifre, `A` një vend `am`/`pm`, çdo gjë tjetër tekst i mirëfilltë. |
| `base` | `10` | Cilat shifra pranon një vend, nga `0` deri në `base - 1`; tetë për një mënyrë skedari. |
| `page_keys` | `True` | Nëse PgUp dhe PgDn e ndryshojnë vendin me dhjetë; kur është fikur, ato kalojnë jashtë. |
| `value` | `""` | Teksti, si ai i [InputLine](input-line.md). |

## Tastet

| Tasti | Çfarë bën |
|---|---|
| Një shifër | Mbishkruan vendin nën kursorin e tekstit; kursori kalon te tjetri |
| `a`, `p` | Vendos vendin `am`/`pm`, kudo që të jetë kursori |
| Left, Right, Home, End | Lëvizin ndërmjet vendeve |
| Up, Down | Ndryshojnë numrin nën kursor me vlerën e vendit, me bartje dhe rrotullim |
| PgUp, PgDn | Ndryshojnë me dhjetëfishin e saj |
| Delete, Backspace | Zbrazin vendin nën kursor; Backspace pastaj kthehet një hap pas |
| Alt+Down | Hap zgjedhësin e butonit të tij, në një [DateField](date-field.md) ose një [TimeField](time-field.md) |

Çdo tast tjetër refuzohet, përfshirë shkronjat dhe ngjitjet, përveç atyre të vetë kutisë së dialogut.

## Shihni edhe

- [`MaskedLine` në referencën e bibliotekës](../../../reference/navml/widgets/dialog/masked_line/masked_line.md#maskedline)
- [MaskedField](masked-field.md), [DateField](date-field.md), [TimeField](time-field.md), [InputLine](input-line.md)
- [Kutitë e dialogut dhe kontrollet](../09-dialogs-and-controls.md)
