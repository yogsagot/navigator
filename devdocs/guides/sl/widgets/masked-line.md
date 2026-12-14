<!-- source: 10fdcd9cbfc8 -->
# MaskedLine

Vrstica, katere števke imajo stalna mesta: datum, čas, način datoteke. Ločila so del vrstice in jih ni mogoče
prepisati; vnese se lahko le števka, in to na mesto za števko. Pod njo je [InputLine](input-line.md), zato stoji
tam, kjer bi stala ta.

![Dve vrstici z masko v pogovornem oknu: datum in osmiški način datoteke](../../en/widgets/shots/masked-line.svg)

## V oznakah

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

`mask` je oblika: `9` je mesto za števko, `A` mesto za `a` ali `p` iz `am`/`pm` pri 12-urnem času, vse drugo se
izriše kot tako in se preskoči. `mask_for("%d-%m-%Y")` (v istem modulu) izpelje masko iz oblike `strftime`.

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

`value` je celotno besedilo, z ločili vred. Prazna vrstica ostane prazna, dokler se ne vnese števka; potem je prazno
mesto presledek, zato preverite `value`, preden ga preberete kot datum.

## Lastnosti

| Lastnost | Privzeto | Kaj je |
|---|---|---|
| `mask` | `""` | Oblika: `9` mesto za števko, `A` mesto za `am`/`pm`, vse drugo dobesedni znak. |
| `base` | `10` | Katere števke sprejme mesto, od `0` do `base - 1`; osem za način datoteke. |
| `page_keys` | `True` | Ali PgUp in PgDn spremenita mesto za deset; izklopljeno ju posreduje navzven. |
| `value` | `""` | Besedilo, kot pri [InputLine](input-line.md). |

## Tipke

| Tipka | Kaj naredi |
|---|---|
| Števka | Prepiše mesto pod kazalcem besedila (caret); kazalec besedila gre na naslednje |
| `a`, `p` | Nastavi mesto `am`/`pm`, kjer koli je kazalec besedila |
| Left, Right, Home, End | Premik med mesti |
| Up, Down | Spremeni število pod kazalcem besedila za vrednost mesta, s prenosom in kroženjem |
| PgUp, PgDn | Spremeni za desetkratnik tega |
| Delete, Backspace | Izprazni mesto pod kazalcem besedila; Backspace se nato pomakne nazaj |
| Alt+Down | Spusti izbirnik svojega gumba, v [DateField](date-field.md) ali [TimeField](time-field.md) |

Vse druge tipke so zavrnjene, tudi črke in lepljenje, razen tistih, ki pripadajo pogovornemu oknu.

## Glejte tudi

- [`MaskedLine` v referenčnem priročniku knjižnice](../../../reference/navml/widgets/dialog/masked_line/masked_line.md#maskedline)
- [MaskedField](masked-field.md), [DateField](date-field.md), [TimeField](time-field.md), [InputLine](input-line.md)
- [Pogovorna okna in kontrolniki](../09-dialogs-and-controls.md)
