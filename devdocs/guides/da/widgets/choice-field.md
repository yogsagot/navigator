<!-- source: 5cc31465d886 -->
# ChoiceField

En tekst, en [ChoiceLine](choice-line.md) og knappen `▐↓▌`, der folder dens valgmuligheder ud, på én række: et
[Field](field.md), hvis værdi kun kan være én fra en fast liste. Ren markup, et `HorizontalLayout` med tre.

![To valgfelter i en dialogboks, ejer "root" og gruppe "staff"](../../en/widgets/shots/choice-field.svg)

## I markup

```nml
from navml.widgets.dialog.choice_field import ChoiceField
from navml.widgets.dialog.dialog import Dialog

#: Give a file to another user and group.
OwnerDialog(Dialog):
    modal_width: 44
    modal_height: 10
    title: "Owner"

    ChoiceField:
        id: owner
        y: 2
        anchors:
            left: 2
            right: 2
        label_text: "~O~wner"
        label_width: 8
        choices: ["root", "daemon", "www-data", "nobody"]

    ChoiceField:
        id: group
        y: 4
        anchors:
            left: 2
            right: 2
        label_text: "~G~roup"
        label_width: 8
        choices: ["root", "staff", "users"]
```

## I Python

<!-- shot: 50x12 -->
```python
from navml.widgets.dialog.choice_field import ChoiceField
from navml.widgets.dialog.dialog import Dialog


def example() -> Dialog:
    dialog = Dialog(title="Owner", modal_width=44, modal_height=10)
    owner = ChoiceField(parent=dialog, x=2, y=2, width=40, label_text="~O~wner", label_width=8)
    owner.choices = ["root", "daemon", "www-data", "nobody"]
    owner.value = "root"
    group = ChoiceField(parent=dialog, x=2, y=4, width=40, label_text="~G~roup", label_width=8)
    group.choices = ["root", "staff", "users"]
    group.value = "staff"
    return dialog
```

`value` og `choices` er aliasser for linjens og knappens, så en kalder aldrig rækker ind i den: `dialog.owner.value`.
Et alias når først sit mål, når feltet har bygget sine børn, så sæt dem efter at have konstrueret det, ikke som
konstruktørens nøgleordsargumenter.

## Egenskaber

| Egenskab | Standard | Hvad den er |
|---|---|---|
| `label_text` | `""` | Teksten, med ét `~A~`-bogstav, der giver linjen fokus. |
| `label_width` | `12` | De kolonner, teksten optager foran linjen. |
| `value` | `""` | Teksten i linjen: én af `choices` eller det, den blev sat til fra start. |
| `choices` | `[]` | Det, knappen folder ud. |
| `key` | `""` | Hvad den redigerer, ved navn, for en side, der udfylder og indsamler sine felter. |

Den er én række høj; skriv ikke `height: 1` under den. Børnene er `caption`, `entry` og `history`.

## Taster

Som [ChoiceLine](choice-line.md)'s: hver tast undtagen Tab, Shift+Tab, Esc, Up, Down og Alt+bogstav folder listen
ud, og en skrivbar tast søger i den. Alt og tekstens bogstav sætter tastaturet i linjen.

## Se også

- [`ChoiceField` i biblioteksreferencen](../../../reference/navml/widgets/dialog/choice_field/choice_field.md#choicefield)
- [ChoiceLine](choice-line.md), [Field](field.md), [DropDown](drop-down.md)
- [Dialogbokse og kontrolelementer](../09-dialogs-and-controls.md)
