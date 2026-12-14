<!-- source: c5561b764015 -->
# HorizontalLayout

Mga child na magkatabi, mula kaliwa pakanan, bawat isa ay kasintaas ng layout. Ang layout ang kumukuwenta sa lapad ng
bawat child, kaya hindi tumatanggap ang mga child nito ng `x`, `width` o `anchors`: humihingi ng puwang ang bawat isa
gamit ang mga style hint na `basis` at `grow`. Walang iginuguhit ang layout mismo.

![Isang hilera ng paghahanap: isang label, isang input line na kumukuha ng natitira, at isang button](../../en/widgets/shots/horizontal-layout.svg)

## Sa markup

```nml
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label
from navml.widgets.layout.horizontal_layout import HorizontalLayout

#: A search row: the label and the button keep their size, the input line takes the rest.
SearchDialog(Dialog):
    modal_width: 50
    modal_height: 9
    title: "Search"
    buttons: "ok-cancel"

    HorizontalLayout:
        x: 2
        y: 2
        height: 1
        spacing: 1
        anchors:
            right: 2

        Label:
            text: "~F~ind"
            link: pattern
            style:
                basis: 5
                grow: 0

        InputLine:
            id: pattern

        Button:
            text: "~N~ext"
            flat: True
            style:
                basis: 10
                grow: 0
```

Banatin ang dialog box at ang input line lamang ang lumalaki. Ang child na walang sinasabi ay may `grow: 1` at
kahati nang pantay ng mga kapatid nito sa natitira. Masasabi ito ng isang patakaran sa stylesheet para sa buong class
nang sabay-sabay: `Dialog Button { basis: 10; grow: 0 }`.

Kasintaas ng layout ang bawat child. Isa ang taas ng hilera, kaya `flat` ang button, dahil kailangan ng anino ng
button ang pangalawang hilera.

## Sa Python

<!-- shot: 56x11 -->
```python
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label
from navml.widgets.layout.horizontal_layout import HorizontalLayout


def example() -> Dialog:
    dialog = Dialog(title="Search", modal_width=50, modal_height=9)
    row = HorizontalLayout(parent=dialog, x=2, y=2, width=46, height=1, spacing=1)
    pattern = InputLine(value="*.py")
    Label(parent=row, text="~F~ind", link=pattern, inline_style={"basis": 5, "grow": 0})
    row.add(pattern)
    Button("~N~ext", parent=row, flat=True, inline_style={"basis": 10, "grow": 0})
    return dialog
```

Sa isang widget na nagawa na, idinadagdag ng `merge_style({"basis": 10, "grow": 0})` ang mga hint sa mayroon na ito.

## Mga property

| Property | Default | Ano ito |
|---|---|---|
| `spacing` | `0` | Mga bakanteng cell sa pagitan ng dalawang nakikitang child. |
| `justify` | `"start"` | `start`, `center` o `end`: kung saan nakalagay ang mga child kapag walang lumalaki sa kanila at hindi nila napupuno ang hilera. |

Bawat child ay may dalang dalawang style hint, na binabasa ng layout:

| Hint | Default | Ano ito |
|---|---|---|
| `basis` | `0` | Ang mga cell na hinihingi ng child, unang ibinibigay, ayon sa pagkakasunod-sunod. |
| `grow` | `1` | Ang bigat nito sa natitira kapag naibigay na ang bawat basis; pinananatili ito ng `0` sa basis nito. |

Ang nakatagong child ay walang puwang at walang spacing. Kapag binago ang style ng isang child o itinago ito, muling
inaayos ang iba.

## Tingnan din

- [`HorizontalLayout` sa sanggunian ng library](../../../reference/navml/widgets/layout/horizontal_layout/horizontal_layout.md#horizontallayout)
- [VerticalLayout](vertical-layout.md), [GridLayout](grid-layout.md), [DockLayout](dock-layout.md), [Field](field.md)
- [Mga dialog at control](../09-dialogs-and-controls.md#mga-layout)
