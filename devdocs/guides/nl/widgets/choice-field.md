<!-- source: 5cc31465d886 -->
# ChoiceField

Een opschrift, een [ChoiceLine](choice-line.md) en de knop `▐↓▌` die de keuzes openklapt, in één rij: een
[Field](field.md) waarvan de waarde alleen een van een vaste lijst kan zijn. Alleen opmaak, een `HorizontalLayout`
van drie.

![Twee keuzevelden in een dialoogvenster, eigenaar "root" en groep "staff"](../../en/widgets/shots/choice-field.svg)

## In opmaak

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

## In Python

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

`value` en `choices` zijn aliassen van die van de regel en de knop, zodat een aanroeper nooit naar binnen hoeft te
grijpen: `dialog.owner.value`. Een alias bereikt zijn doel pas wanneer het veld zijn kinderen heeft gebouwd, dus stel
ze in na het construeren, niet als keywordargumenten van de constructor.

## Eigenschappen

| Eigenschap | Standaard | Wat het is |
|---|---|---|
| `label_text` | `""` | Het opschrift, met één `~A~`-letter die de focus op de regel zet. |
| `label_width` | `12` | De kolommen die het opschrift vóór de regel inneemt. |
| `value` | `""` | De tekst in de regel: een van `choices`, of waarmee hij gevuld werd. |
| `choices` | `[]` | Wat de knop openklapt. |
| `key` | `""` | Wat het bewerkt, bij naam, voor een pagina die haar velden vult en uitleest. |

Het is één rij hoog; schrijf er geen `height: 1` onder. De kinderen zijn `caption`, `entry` en `history`.

## Toetsen

Als die van [ChoiceLine](choice-line.md): elke toets behalve Tab, Shift+Tab, Esc, Up, Down en Alt+letter klapt de
lijst open, een afdrukbare toets zoekt erin. Alt en de letter van het opschrift zetten het toetsenbord in de regel.

## Zie ook

- [`ChoiceField` in de bibliotheekreferentie](../../../reference/navml/widgets/dialog/choice_field/choice_field.md#choicefield)
- [ChoiceLine](choice-line.md), [Field](field.md), [DropDown](drop-down.md)
- [Dialoogvensters en besturingselementen](../09-dialogs-and-controls.md)
