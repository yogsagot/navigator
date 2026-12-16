<!-- source: 10fdcd9cbfc8 -->
# MaskedLine

Տող, որի թվանշաններն ունեն հաստատուն տեղեր՝ ամսաթիվ, ժամ, ֆայլի թույլտվություններ։ Բաժանիչները տողի մաս են, և դրանց վրայից գրել հնարավոր չէ․ ներս է մտնում միայն թվանշանը՝ թվանշանի համար նախատեսված տեղում։ Ներքևում [InputLine](input-line.md) է, ուստի այն կանգնում է այնտեղ, որտեղ կկանգներ մուտքագրման տողը։

![Երկու դիմակով տող երկխոսության պատուհանում՝ ամսաթիվ և ֆայլի ութական թույլտվություններ](../../en/widgets/shots/masked-line.svg)

## Նշագրման մեջ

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

`mask`-ը ձևն է․ `9`-ը թվանշանի տեղ է, `A`-ն՝ 12-ժամյա ժամանակի `am`/`pm`-ի `a`-ի կամ `p`-ի տեղ, իսկ մնացած ամեն ինչ նկարվում է այնպես, ինչպես կա, և շրջանցվում է։ `mask_for("%d-%m-%Y")`-ը (նույն մոդուլում) այն ստանում է `strftime` ձևաչափից։

## Python-ում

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

`value`-ն ամբողջ տեքստն է՝ բաժանիչների հետ միասին։ Դատարկ տողը դատարկ է մնում, մինչև թվանշան մտնի, իսկ դրանից հետո դատարկ տեղը բացատ է, ուստի ստուգեք `value`-ն, նախքան այն որպես ամսաթիվ կարդալը։

## Հատկություններ

| Հատկություն | Լռելյայն | Ինչ է այն |
|---|---|---|
| `mask` | `""` | Ձևը՝ `9`-ը թվանշանի տեղ է, `A`-ն՝ `am`/`pm`-ի տեղ, մնացածը՝ բառացի նիշ։ |
| `base` | `10` | Որ թվանշաններն է ընդունում տեղը՝ `0`-ից մինչև `base - 1`․ ֆայլի թույլտվությունների համար՝ ութ։ |
| `page_keys` | `True` | Արդյոք PgUp-ը և PgDn-ը տեղը փոխում են տասով․ անջատված լինելու դեպքում դրանք փոխանցվում են դուրս։ |
| `value` | `""` | Տեքստը, ինչպես [InputLine](input-line.md)-ինը։ |

## Ստեղներ

| Ստեղն | Ինչ է անում |
|---|---|
| Թվանշան | Փոխարինում է տեքստային կուրսորի տակի տեղը, կուրսորն անցնում է հաջորդին |
| `a`, `p` | Սահմանում է `am`/`pm` տեղը, որտեղ էլ լինի կուրսորը |
| Left, Right, Home, End | Տեղափոխվում է տեղերի միջև |
| Up, Down | Կուրսորի տակի թիվը փոխում է տեղի արժեքով՝ փոխանցումով և շրջանաձև |
| PgUp, PgDn | Փոխում է դրա տասնապատիկով |
| Delete, Backspace | Դատարկում է կուրսորի տակի տեղը, Backspace-ը հետո մեկ քայլ հետ է գնում |
| Alt+Down | Բացում է իր կոճակի ընտրիչը՝ [DateField](date-field.md)-ում կամ [TimeField](time-field.md)-ում |

Մնացած բոլոր ստեղները մերժվում են, ներառյալ տառերը և տեղադրումները, բացի երկխոսության պատուհանի սեփական ստեղներից։

## Տե՛ս նաև

- [`MaskedLine` գրադարանի տեղեկատուում](../../../reference/navml/widgets/dialog/masked_line/masked_line.md#maskedline)
- [MaskedField](masked-field.md), [DateField](date-field.md), [TimeField](time-field.md), [InputLine](input-line.md)
- [Երկխոսության պատուհաններ և կառավարման տարրեր](../09-dialogs-and-controls.md)
