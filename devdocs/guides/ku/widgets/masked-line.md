<!-- source: 10fdcd9cbfc8 -->
# MaskedLine

Rêzek ku reqemên wê cihên sabît hene: dîrokek, demek, moda pelekê. Veqetîner beşek ji rêzê ne û nikarin bi
nivîsandinê werin guhertin; tenê reqemek dikeve, li cihekî ji bo yekê. Di bin de [InputLine](input-line.md)-ek e, ji
ber vê yekê ew li cihê ku yek dê lê be rûdine.

![Du rêzên bi maske di diyalogekê de: dîrokek û moda pelekê ya oktal](../../en/widgets/shots/masked-line.svg)

## Di nîşankirinê de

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

`mask` şikl e: `9` cihek ji bo reqemekê ye, `A` cihek ji bo `a` an `p` ya `am`/`pm`-a demeke 12-saetî, û her tiştê din
wek xwe tê xêz kirin û ser re tê derbas kirin. `mask_for("%d-%m-%Y")` (di heman modulê de) yekê ji formateke
`strftime` derdixe.

## Di Python-ê de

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

`value` hemû nivîs e, veqetîner jî tê de. Rêzeke vala vala dimîne heta ku reqemek bikeve; piştî wê cihekî vala
valahiyek e, ji ber vê yekê berî ku wê wek dîrokê bixwînî `value`-ê kontrol bike.

## Taybetmendî

| Taybetmendî | Pêşdanasîn | Çi ye |
|---|---|---|
| `mask` | `""` | Şikl: `9` cihê reqemekê, `A` cihekî `am`/`pm`, her tiştê din tîpeke rasterast. |
| `base` | `10` | Cihek kîjan reqeman digire, `0` heta `base - 1`; ji bo moda pelekê heşt. |
| `page_keys` | `True` | Gelo PgUp û PgDn cihê bi deh diguherînin; girtî be, ew ber bi derve derbas dibin. |
| `value` | `""` | Nivîs, wek ya [InputLine](input-line.md)-ê. |

## Bişkojk

| Bişkojk | Çi dike |
|---|---|
| Reqemek | Cihê di bin caret-ê de dinivîse ser; caret diçe ya din |
| `a`, `p` | Cihê `am`/`pm` diyar dike, caret li ku be jî |
| Left, Right, Home, End | Di navbera cihan de diçe |
| Up, Down | Hejmara di bin caret-ê de bi qasî nirxa cihê diguherîne, bi veguhastin û zivirandinê |
| PgUp, PgDn | Bi deh qatên wê diguherîne |
| Delete, Backspace | Cihê di bin caret-ê de vala dike; paşê Backspace gavekê paşde diçe |
| Alt+Down | Hilbijêra bişkojka xwe dadixe, di [DateField](date-field.md) an [TimeField](time-field.md)-ê de |

Her bişkojka din nayê qebûlkirin, tîp û pêvekirin jî, ji bilî yên diyalogê bi xwe.

## Binêre jî

- [`MaskedLine` di referansa pirtûkxaneyê de](../../../reference/navml/widgets/dialog/masked_line/masked_line.md#maskedline)
- [MaskedField](masked-field.md), [DateField](date-field.md), [TimeField](time-field.md), [InputLine](input-line.md)
- [Diyalog û kontrol](../09-dialogs-and-controls.md)
