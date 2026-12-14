<!-- source: 10fdcd9cbfc8 -->
# MaskedLine

Řádek, jehož číslice mají pevná místa: datum, čas, režim souboru. Oddělovače jsou součástí řádku a nelze je
přepsat; vložit lze jen číslici, a to na místo pro ni. Pod ním je [InputLine](input-line.md), takže stojí tam, kde
by stál on.

![Dva maskované řádky v dialogovém okně: datum a osmičkový režim souboru](../../en/widgets/shots/masked-line.svg)

## Ve značkování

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

`mask` je tvar: `9` je místo pro číslici, `A` místo pro `a` nebo `p` z `am`/`pm` dvanáctihodinového času a vše
ostatní se vykreslí tak, jak je, a přeskakuje se. `mask_for("%d-%m-%Y")` (ve stejném modulu) ho odvodí z formátu
`strftime`.

## V Pythonu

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

`value` je celý text včetně oddělovačů. Prázdný řádek zůstane prázdný, dokud se nevloží číslice; potom je prázdné
místo mezera, takže `value` zkontrolujte, než ho začnete číst jako datum.

## Vlastnosti

| Vlastnost | Výchozí | Co to je |
|---|---|---|
| `mask` | `""` | Tvar: `9` místo pro číslici, `A` místo pro `am`/`pm`, cokoli jiného je literál. |
| `base` | `10` | Které číslice místo přijímá, `0` až `base - 1`; pro režim souboru osm. |
| `page_keys` | `True` | Zda PgUp a PgDn mění místo po deseti; vypnuto, předají se dál ven. |
| `value` | `""` | Text, jako u [InputLine](input-line.md). |

## Klávesy

| Klávesa | Co dělá |
|---|---|
| Číslice | Přepíše místo pod textovým kurzorem; kurzor přejde na další |
| `a`, `p` | Nastaví místo `am`/`pm`, ať je textový kurzor kdekoli |
| Left, Right, Home, End | Pohyb mezi místy |
| Up, Down | Změní číslo pod textovým kurzorem o hodnotu místa, s přenosem a přetečením dokola |
| PgUp, PgDn | Změní ho o desetinásobek |
| Delete, Backspace | Vyprázdní místo pod textovým kurzorem; Backspace pak couvne |
| Alt+Down | Rozbalí výběr tlačítka v [DateField](date-field.md) nebo [TimeField](time-field.md) |

Každá jiná klávesa je odmítnuta, včetně písmen a vložení ze schránky, kromě kláves samotného dialogového okna.

## Viz také

- [`MaskedLine` v referenční příručce knihovny](../../../reference/navml/widgets/dialog/masked_line/masked_line.md#maskedline)
- [MaskedField](masked-field.md), [DateField](date-field.md), [TimeField](time-field.md), [InputLine](input-line.md)
- [Dialogová okna a ovládací prvky](../09-dialogs-and-controls.md)
