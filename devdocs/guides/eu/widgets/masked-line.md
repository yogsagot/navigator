<!-- source: 10fdcd9cbfc8 -->
# MaskedLine

Digituek leku finkoak dituzten lerroa: data bat, ordu bat, fitxategi-modu bat. Bereizleak lerroaren parte dira eta ezin da haien gainean idatzi; digitu bat bakarrik sartzen da, digitu baten lekuan. Azpian [InputLine](input-line.md) bat dago, beraz hura egongo litzatekeen tokian kokatzen da.

![Bi maskaradun lerro elkarrizketa-koadro batean: data bat eta fitxategi-modu zortzitar bat](../../en/widgets/shots/masked-line.svg)

## Markaketan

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

`mask` da forma: `9` digitu baten lekua da, `A` 12 orduko denbora baten `am`/`pm` atzizkiaren `a` edo `p` letraren lekua, eta beste edozer bere horretan margotzen da eta gainetik pasatzen da. `mask_for("%d-%m-%Y")` funtzioak (modulu berean) `strftime` formatu batetik ateratzen du maskara.

## Pythonen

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

`value` testu osoa da, bereizleak barne. Lerro huts bat hutsik gelditzen da digitu bat sartu arte; ondoren, leku huts bat zuriune bat da, beraz egiaztatu `value` data gisa irakurri aurretik.

## Propietateak

| Propietatea | Lehenetsia | Zer den |
|---|---|---|
| `mask` | `""` | Forma: `9` digitu baten lekua, `A` `am`/`pm` leku bat, beste edozer literal bat. |
| `base` | `10` | Leku batek zein digitu hartzen dituen, `0`tik `base - 1`era; zortzi, fitxategi-modu batentzat. |
| `page_keys` | `True` | PgUp eta PgDn teklek lekua hamarnaka aldatzen duten; desaktibatuta, kanpora pasatzen dira. |
| `value` | `""` | Testua, [InputLine](input-line.md) klasearena bezala. |

## Teklak

| Tekla | Zer egiten duen |
|---|---|
| Digitu bat | Testu-kurtsorearen azpiko lekua gainidazten du; testu-kurtsorea hurrengora pasatzen da |
| `a`, `p` | `am`/`pm` lekua ezartzen du, testu-kurtsorea edonon dagoela |
| Left, Right, Home, End | Lekuen artean mugitzen da |
| Up, Down | Testu-kurtsorearen azpiko zenbakia lekuaren balioaz aldatzen du, eramanez eta bueltaka |
| PgUp, PgDn | Horren hamar halako aldatzen du |
| Delete, Backspace | Testu-kurtsorearen azpiko lekua husten du; ondoren Backspace atzera egiten du |
| Alt+Down | Bere botoiaren hautatzailea zabaltzen du, [DateField](date-field.md) edo [TimeField](time-field.md) batean |

Beste tekla guztiak baztertu egiten dira, letrak eta itsasteak barne, elkarrizketa-koadroarenak izan ezik.

## Ikusi hauek ere

- [`MaskedLine` liburutegiaren erreferentzian](../../../reference/navml/widgets/dialog/masked_line/masked_line.md#maskedline)
- [MaskedField](masked-field.md), [DateField](date-field.md), [TimeField](time-field.md), [InputLine](input-line.md)
- [Elkarrizketa-koadroak eta kontrolak](../09-dialogs-and-controls.md)
