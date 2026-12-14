<!-- source: 10fdcd9cbfc8 -->
# MaskedLine

Rəqəmlərinin sabit yerləri olan sətir: tarix, vaxt, faylın rejimi. Ayırıcılar sətrin bir hissəsidir və onların
üzərinə yazmaq olmaz; yalnız rəqəm daxil olur, rəqəm üçün olan yerə. Altında [InputLine](input-line.md) var, buna
görə də o, daxiletmə sətrinin duracağı yerdə durur.

![Dialoqda iki maskalı sətir: tarix və səkkizlik fayl rejimi](../../en/widgets/shots/masked-line.svg)

## Nişanlamada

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

`mask` formadır: `9` rəqəm üçün yer, `A` 12 saatlıq vaxtın `am`/`pm`-inin `a` və ya `p`-si üçün yerdir, qalan hər
şey olduğu kimi çəkilir və üzərindən keçilir. `mask_for("%d-%m-%Y")` (eyni moduldan) onu `strftime` formatından
çıxarır.

## Python-da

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

`value` ayırıcılar da daxil olmaqla bütün mətndir. Boş sətir içinə rəqəm daxil olana qədər boş qalır; bundan sonra
boş yer boşluq simvoludur, buna görə də `value`-nu tarix kimi oxumazdan əvvəl yoxlayın.

## Xassələr

| Xassə | Standart | Nədir |
|---|---|---|
| `mask` | `""` | Forma: `9` rəqəm yeri, `A` `am`/`pm` yeri, qalan hər şey hərfi simvol. |
| `base` | `10` | Yerin qəbul etdiyi rəqəmlər, `0`-dan `base - 1`-ə qədər; fayl rejimi üçün səkkiz. |
| `page_keys` | `True` | PgUp və PgDn-in yerdəki ədədi on-on dəyişib-dəyişməməsi; söndürüldükdə onlar xaricə ötürülür. |
| `value` | `""` | Mətn, [InputLine](input-line.md)-dakı kimi. |

## Düymələr

| Düymə | Nə edir |
|---|---|
| Rəqəm | Karetin altındakı yerin üzərinə yazır; karet növbəti yerə keçir |
| `a`, `p` | Karet harada olursa olsun, `am`/`pm` yerini təyin edir |
| Left, Right, Home, End | Yerlər arasında hərəkət edir |
| Up, Down | Karetin altındakı ədədi yerin qiyməti qədər dəyişir, köçürmə və dövrə vurma ilə |
| PgUp, PgDn | Bunun on misli qədər dəyişir |
| Delete, Backspace | Karetin altındakı yeri boşaldır; Backspace sonra geri addımlayır |
| Alt+Down | [DateField](date-field.md) və ya [TimeField](time-field.md) daxilində düyməsinin seçicisini açır |

Dialoqun öz düymələrindən başqa, hərflər və yapışdırma da daxil olmaqla, bütün digər düymələr rədd edilir.

## Həmçinin baxın

- [`MaskedLine` kitabxana arayışında](../../../reference/navml/widgets/dialog/masked_line/masked_line.md#maskedline)
- [MaskedField](masked-field.md), [DateField](date-field.md), [TimeField](time-field.md), [InputLine](input-line.md)
- [Dialoqlar və idarəetmə elementləri](../09-dialogs-and-controls.md)
