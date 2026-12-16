<!-- source: c5da391243bf -->
# InputLine

Vīna redigejama teksta rinda ar teksta kursoru: Turbo Vision `TInputLine`. Parostai jei atsarūn dialogā, bīži
[Field](field.md) vydā, kas pīlik parokstu i vāsturis pogu.

![Īvodrinda dialogā ar "readme.txt"](../../en/widgets/shots/input-line.svg)

## Īzeimēšonā

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label

#: Ask for a new name.
RenameDialog(Dialog):
    modal_width: 40
    modal_height: 8
    title: "Rename"

    Label:
        x: 2
        y: 2
        width: 10
        text: "~N~ew name"
        link: new_name

    InputLine:
        id: new_name
        x: 13
        y: 2
        anchors:
            right: 2
        max_length: 255
```

`value` dabuj suokuma vierteibu, nikod nateik pīsaisteits: lūgreiks jū pīškir pi kotra tausteņa nūspīdīna. Suokuma
tekstu dūdit nu Python (`dialog.new_name.value = "readme.txt"`) voi kai konstruktora atslāgvuorda argumentu.

## Python kodā

<!-- shot: 44x10 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label


def example() -> Dialog:
    dialog = Dialog(title="Rename", modal_width=40, modal_height=8)
    name = InputLine(parent=dialog, x=13, y=2, width=25, value="readme.txt", max_length=255)
    Label(parent=dialog, x=2, y=2, width=10, text="~N~ew name", link=name)
    return dialog
```

Tekstu nūlaseit nu `accept()` voi piec tam, kod dialogs atbiļdējs: `name.value`.

## Eipašeibys

| Eipašeiba | Nūklusiejums | Kas tys ir |
|---|---|---|
| `value` | `""` | Teksts. Dabuj suokuma vierteibu, nikod nateik pīsaisteits. |
| `max_length` | `0` | Garuokais teksts, kū jei pījam; `0` nūzeimoj bez rūbežys. |
| `password` | `False` | Kotru zeimi ruoda kai `*` i nikuo nu tuo nakopej. |

## Tausteni

| Tausteņs | Kū dora |
|---|---|
| Left, Right, Home, End | Puorvītuot teksta kursoru; Ctrl+Left/Right pa vuordim; ar Shift atlaseit |
| Backspace, Delete | Dzēst zeimi voi atlasi |
| Ctrl+Insert, Ctrl+C | Kopēt atlasi |
| Shift+Insert, Ctrl+V | Īlikt |
| Down | Izmest vāsturi, ka rindai tuo ir |

Pelis pogys nūspīšona nūlik teksta kursoru zam pelis ruodeituoja, vylkšona atlasa i dubultklikšķs atlasa vuordu.

## Verīs ari

- [`InputLine` bibliotekys rūkysgruomotā](../../../reference/navml/widgets/dialog/input_line/input_line.md#inputline)
- [Field](field.md), [MaskedLine](masked-line.md), [HexLine](hex-line.md)
- [Dialogi i vadeiklys](../09-dialogs-and-controls.md)
