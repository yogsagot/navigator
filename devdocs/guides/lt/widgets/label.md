<!-- source: b17231b80132 -->
# Label

Antraštė, priklausanti šalia esančiam valdymo elementui: Turbo Vision `TLabel`. Jos pažymėta raidė arba
spustelėjimas ant jos perkelia klaviatūrą į valdymo elementą, kurį nurodo jos `link`, ir ji paryškinama, kol tas
valdymo elementas turi klaviatūrą.

![Dvi antraštės šalia dviejų įvesties eilučių dialogo lange](../../en/widgets/shots/label.svg)

## Žymėjime

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label

#: Ask for a user and a host.
LoginDialog(Dialog):
    modal_width: 40
    modal_height: 10
    title: "Log in"

    Label:
        x: 2
        y: 2
        width: 8
        text: "~U~ser"
        link: user

    InputLine:
        id: user
        x: 11
        y: 2
        anchors:
            right: 2

    Label:
        x: 2
        y: 4
        width: 8
        text: "~H~ost"
        link: host

    InputLine:
        id: host
        x: 11
        y: 4
        anchors:
            right: 2
```

`link` priima `id` iš to paties dokumento. Antraštė ir jos eilutė greta pasitaiko taip dažnai, kad turi savo
valdiklį: [Field](field.md).

## Python kalba

<!-- shot: 46x12 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label


def example() -> Dialog:
    dialog = Dialog(title="Log in", modal_width=40, modal_height=10)
    user = InputLine(parent=dialog, x=11, y=2, width=27, value="juris")
    host = InputLine(parent=dialog, x=11, y=4, width=27)
    Label(parent=dialog, x=2, y=2, width=8, text="~U~ser", link=user)
    Label(parent=dialog, x=2, y=4, width=8, text="~H~ost", link=host)
    return dialog
```

## Savybės

| Savybė | Numatytoji reikšmė | Kas tai yra |
|---|---|---|
| `text` | `""` | Antraštė su viena `~A~` atkarpa, žyminčia raidę, kuri ją pasiekia. |
| `align` | `"left"` | `left`, `center` arba `right`. |
| `link` | `None` | Valdymo elementas, kuriam priklauso ši antraštė; žymėjime – `id` iš to paties dokumento. |

## Klavišai

| Klavišas | Ką jis daro |
|---|---|
| Alt+raidė | Perkelia klaviatūrą į susietą valdymo elementą; raidė yra ta, kurią žymi `~` |

Spustelėjimas ant antraštės daro tą patį. Pati antraštė klaviatūros niekada neperima.

## Taip pat žr.

- [`Label` bibliotekos žinyne](../../../reference/navml/widgets/dialog/label/label.md#label)
- [Field](field.md), [StaticText](static-text.md), [InputLine](input-line.md)
- [Dialogo langai ir valdymo elementai](../09-dialogs-and-controls.md)
