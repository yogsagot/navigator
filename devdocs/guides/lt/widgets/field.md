<!-- source: 42c4982f6bf9 -->
# Field

Antraštė ir jos įvardijama eilutė greta, su nebūtinu mygtuku `▐↓▌`, išskleidžiančiu anksčiau įvestas eilutes:
[Label](label.md), [InputLine](input-line.md) ir [History](history-list.md) mygtukas vienoje eilutėje. Taip dauguma
dialogo langų prašo vienos teksto eilutės.

![Du laukai dialogo lange, pirmasis su istorijos mygtuku](../../en/widgets/shots/field.svg)

## Žymėjime

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.field import Field

#: Connect to a server.
ConnectDialog(Dialog):
    modal_width: 50
    modal_height: 11
    title: "Connect"

    Field:
        id: host
        y: 2
        anchors:
            left: 2
            right: 2
        label_text: "~H~ost"
        label_width: 8
        history_id: "connect_host"

    Field:
        id: user
        y: 4
        anchors:
            left: 2
            right: 2
        label_text: "~U~ser"
        label_width: 8
```

Laukas yra vienos eilutės aukščio; nerašykite `height: 1`. Eilutės, įvestos į laukus su tuo pačiu `history_id`,
siūlomos visuose juose; OK įrašo eilutę į istoriją, Cancel – ne.

## Python kalba

<!-- shot: 56x13 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.field import Field


def example() -> Dialog:
    dialog = Dialog(title="Connect", modal_width=50, modal_height=11)
    host = Field(parent=dialog, x=2, y=2, width=46, label_text="~H~ost", label_width=8,
                 history_id="connect_host")
    host.value = "example.org"
    user = Field(parent=dialog, x=2, y=4, width=46, label_text="~U~ser", label_width=8)
    user.choices = ["root", "juris"]          # a fixed list instead of a history
    return dialog
```

`value` abiem kryptimis pasiekia vidinę eilutę (`field.entry.value`); perskaitykite ją `accept()` metode.

## Savybės

| Savybė | Numatytoji reikšmė | Kas tai yra |
|---|---|---|
| `value` | `""` | Eilutės tekstas (`entry.value` pseudonimas). |
| `label_text` | `""` | Antraštė su viena `~A~` seka. |
| `label_width` | `12` | Stulpeliai, kuriuos užima antraštė prieš prasidedant eilutei. |
| `history_id` | `""` | Istorija, į kurią eilutė įsimena; nurodžius ją rodomas mygtukas `▐↓▌`, užimantis tris stulpelius. |
| `choices` | `[]` | Fiksuotas sąrašas, kurį mygtukas išskleidžia vietoj istorijos. |
| `key` | `""` | Ką laukas redaguoja, pagal pavadinimą, puslapiui, kuris užpildo ir surenka savo laukus. |

Jo dalys turi id: `caption` (`Label`), `entry` (`InputLine`) ir `history` (mygtukas).

## Klavišai

| Klavišas | Ką jis daro |
|---|---|
| Alt+raidė | Perkelia klaviatūrą į eilutę; raidė yra ta, kurią pažymi antraštė |
| Down | Išskleidžia istoriją arba pasirinkimus |

Visi kiti klavišai priklauso [InputLine](input-line.md).

## Taip pat žr.

- [`Field` bibliotekos žinyne](../../../reference/navml/widgets/dialog/field/field.md#field)
- [InputLine](input-line.md), [Label](label.md), [HistoryList](history-list.md), [MaskedField](masked-field.md)
- [Dialogo langai ir valdymo elementai](../09-dialogs-and-controls.md)
