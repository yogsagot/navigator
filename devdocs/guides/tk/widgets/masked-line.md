<!-- source: 10fdcd9cbfc8 -->
# MaskedLine

Sanlary kesgitli ýerlerde duran setir: sene, wagt, faýlyň rugsatlary (mode). Bölüjiler setiriň bir bölegi we olaryň üstünden ýazyp bolmaýar; diňe san girýär, sana niýetlenen ýere. Aşagynda [InputLine](input-line.md) bar, şonuň üçin ol InputLine-yň durjak ýerinde durýar.

![Dialog penjiresinde iki maskaly setir: sene we sekizlik faýl rugsatlary](../../en/widgets/shots/masked-line.svg)

## Belgilemede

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

`mask` görnüşdir: `9` san üçin ýer, `A` 12 sagatlyk wagtyň `am`/`pm`-iniň `a` ýa-da `p` harpy üçin ýer, beýleki zatlaryň hemmesi bolsa öz görnüşinde çyzylýar we üstünden geçilýär. `mask_for("%d-%m-%Y")` (şol modulda) `strftime` formatyndan maska çykarýar.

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

`value` bölüjiler bilen bilelikde bütin tekstdir. Boş setir oňa san girýänçä boş galýar; ondan soň boş ýer boşluk bolýar, şonuň üçin `value`-ny sene hökmünde okamazdan öň ony barlaň.

## Häsiýetler

| Häsiýet | Adaty baha | Näme |
|---|---|---|
| `mask` | `""` | Görnüş: `9` sanyň ýeri, `A` `am`/`pm` ýeri, beýleki zatlar harpma-harp. |
| `base` | `10` | Ýeriň haýsy sanlary alýandygy, `0`-dan `base - 1`-e çenli; faýlyň rugsatlary üçin sekiz. |
| `page_keys` | `True` | PgUp we PgDn ýeri ona ädimläp üýtgedýärmi; öçük bolsa, olar daşaryk geçirilýär. |
| `value` | `""` | Tekst, [InputLine](input-line.md)-yňky ýaly. |

## Düwmeler

| Düwme | Näme edýär |
|---|---|
| San | Karetkanyň aşagyndaky ýeriň üstünden ýazýar; karetka indikisine geçýär |
| `a`, `p` | Karetka nirede bolsa-da, `am`/`pm` ýerini goýýar |
| Left, Right, Home, End | Ýerleriň arasynda süýşýär |
| Up, Down | Karetkanyň aşagyndaky sany ýeriň bahasy boýunça ädimläp üýtgedýär, geçirip we aýlap |
| PgUp, PgDn | Munuň on essesi boýunça ädimläp üýtgedýär |
| Delete, Backspace | Karetkanyň aşagyndaky ýeri boşadýar; soňra Backspace yza ädim ädýär |
| Alt+Down | [DateField](date-field.md)-de ýa-da [TimeField](time-field.md)-de düwmesiniň saýlaýjysyny açýar |

Dialog penjiresiniň öz düwmelerinden başga beýleki ähli düwmeler, harplar we goýmak hem, ret edilýär.

## Şeýle hem serediň

- [`MaskedLine` kitaphana salgylanmasynda](../../../reference/navml/widgets/dialog/masked_line/masked_line.md#maskedline)
- [MaskedField](masked-field.md), [DateField](date-field.md), [TimeField](time-field.md), [InputLine](input-line.md)
- [Dialog penjireleri we dolandyryş elementleri](../09-dialogs-and-controls.md)
