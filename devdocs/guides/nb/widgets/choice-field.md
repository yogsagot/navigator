<!-- source: 5cc31465d886 -->
# ChoiceField

En tekst, en [ChoiceLine](choice-line.md) og `▐↓▌`-knappen som folder ut valgene, på én rad: et [Field](field.md) der verdien bare kan være én fra en fast liste. Bare markering, et `HorizontalLayout` med tre barn.

![To valgfelt i en dialogboks, eier «root» og gruppe «staff»](../../en/widgets/shots/choice-field.svg)

## I markering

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

`value` og `choices` er alias for linjens og knappens, slik at en kaller aldri trenger å gå inn i feltet: `dialog.owner.value`. Et alias når målet sitt først når feltet har bygget barna sine, så sett dem etter at feltet er konstruert, ikke som konstruktørens nøkkelordargumenter.

## Egenskaper

| Egenskap | Standard | Hva den er |
|---|---|---|
| `label_text` | `""` | Teksten, med én `~A~`-bokstav som gir linjen fokus. |
| `label_width` | `12` | Kolonnene teksten tar foran linjen. |
| `value` | `""` | Teksten i linjen: én av `choices`, eller det den ble gitt som startverdi. |
| `choices` | `[]` | Det knappen folder ut. |
| `key` | `""` | Hva den redigerer, ved navn, for en side som fyller og samler inn feltene sine. |

Den er én rad høy; ikke skriv `height: 1` under den. Barna er `caption`, `entry` og `history`.

## Taster

Som hos [ChoiceLine](choice-line.md): alle taster unntatt Tab, Shift+Tab, Esc, Up, Down og Alt+bokstav folder ut listen, og en skrivbar tast søker i den. Alt og tekstens bokstav setter tastaturet i linjen.

## Se også

- [`ChoiceField` i bibliotekreferansen](../../../reference/navml/widgets/dialog/choice_field/choice_field.md#choicefield)
- [ChoiceLine](choice-line.md), [Field](field.md), [DropDown](drop-down.md)
- [Dialogbokser og kontroller](../09-dialogs-and-controls.md)
