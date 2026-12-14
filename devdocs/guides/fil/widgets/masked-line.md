<!-- source: 10fdcd9cbfc8 -->
# MaskedLine

Isang linyang may nakapirming lugar ang mga digit: isang petsa, isang oras, isang file mode. Bahagi ng linya ang mga
separator at hindi maaaring tipahan nang patong; digit lamang ang pumapasok, sa lugar na para sa isa. Isang
[InputLine](input-line.md) sa ilalim, kaya inilalagay ito kung saan ilalagay ang isa niyon.

![Dalawang masked line sa isang dialog box: isang petsa at isang octal na file mode](../../en/widgets/shots/masked-line.svg)

## Sa markup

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

Ang `mask` ang hugis: ang `9` ay lugar para sa isang digit, ang `A` ay lugar para sa `a` o `p` ng `am`/`pm` ng
12-oras na oras, at ang anumang iba pa ay iginuguhit bilang ito mismo at nilalaktawan. Kinukuha ng
`mask_for("%d-%m-%Y")` (sa parehong module) ang isa mula sa format ng `strftime`.

## Sa Python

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

Ang `value` ang buong teksto, kasama ang mga separator. Nananatiling walang laman ang walang lamang linya hanggang may
pumasok na digit; pagkatapos niyon, space ang blangkong lugar, kaya suriin ang `value` bago ito basahin bilang petsa.

## Mga property

| Property | Default | Ano ito |
|---|---|---|
| `mask` | `""` | Ang hugis: `9` ang lugar ng digit, `A` ang lugar ng `am`/`pm`, ang anumang iba pa ay literal. |
| `base` | `10` | Kung aling mga digit ang tinatanggap ng isang lugar, `0` hanggang `base - 1`; walo para sa file mode. |
| `page_keys` | `True` | Kung inihahakbang ng PgUp at PgDn ang lugar nang tig-sampu; kapag naka-off, ipinapasa sila palabas. |
| `value` | `""` | Ang teksto, gaya ng sa [InputLine](input-line.md). |

## Mga key

| Key | Ginagawa nito |
|---|---|
| Isang digit | Pinapalitan ang lugar sa ilalim ng cursor ng teksto; tumutuloy ang cursor sa susunod |
| `a`, `p` | Itinatakda ang lugar ng `am`/`pm`, nasaan man ang cursor |
| Left, Right, Home, End | Lumipat sa pagitan ng mga lugar |
| Up, Down | Ihakbang ang numero sa ilalim ng cursor ayon sa halaga ng lugar, may dala at umiikot |
| PgUp, PgDn | Ihakbang nang sampung ulit niyon |
| Delete, Backspace | Gawing blangko ang lugar sa ilalim ng cursor; pagkatapos ay humahakbang pabalik ang Backspace |
| Alt+Down | Ibinababa ang picker ng button nito, sa isang [DateField](date-field.md) o [TimeField](time-field.md) |

Tinatanggihan ang bawat iba pang key, kasama ang mga titik at paste, maliban sa sariling mga key ng dialog box.

## Tingnan din

- [`MaskedLine` sa sanggunian ng library](../../../reference/navml/widgets/dialog/masked_line/masked_line.md#maskedline)
- [MaskedField](masked-field.md), [DateField](date-field.md), [TimeField](time-field.md), [InputLine](input-line.md)
- [Mga dialog at control](../09-dialogs-and-controls.md)
