<!-- source: 2238d4e7a151 -->
# TimeField

Une légende, une ligne contenant une heure et le bouton `▐↓▌` qui fait descendre un cadran d'horloge où en choisir
une : un [Field](field.md) dont le bouton d'historique est un [TimeButton](time-button.md). La ligne est une
[MaskedLine](masked-line.md) avec des chiffres aux places que `time_format` leur donne.

![Un champ horaire contenant 09:30:00 dans une boîte de dialogue](../../en/widgets/shots/time-field.svg)

## En balisage

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.time_field import TimeField

#: Ask when the alarm rings.
AlarmDialog(Dialog):
    modal_width: 40
    modal_height: 8
    title: "Alarm"

    TimeField:
        id: rings
        x: 2
        y: 2
        width: 24
        height: 1
        label_text: "~R~ings at"
        label_width: 10
        time_format: "%H:%M:%S"
```

Comme un [DateField](date-field.md), un `TimeField` n'a pas de hauteur propre : écrivez `height: 1`. `value` est le
texte de la ligne, écrit selon `time_format` ; affectez-la une fois le champ construit.

Un format sur 12 heures (`%I:%M %p`) se lit et s'écrit avec `am`/`pm` ; un format sans `%S` omet aussi les secondes
sur le cadran.

## En Python

<!-- shot: 44x10 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.time_field import TimeField


def example() -> Dialog:
    dialog = Dialog(title="Alarm", modal_width=40, modal_height=8)
    rings = TimeField(parent=dialog, x=2, y=2, width=24, height=1, label_text="~R~ings at", label_width=10,
                      time_format="%H:%M:%S")
    rings.value = "09:30:00"    # an alias of the line's value: set once the field is built
    return dialog
```

## Propriétés

| Propriété | Valeur par défaut | Ce que c'est |
|---|---|---|
| `label_text` | `""` | La légende, avec une séquence `~A~`. |
| `label_width` | `12` | Le nombre de colonnes qu'occupe la légende avant le début de la ligne. |
| `time_format` | `"%H:%M:%S"` | La façon dont la ligne écrit une heure, en directives de `strftime`. |
| `value` | `""` | Le texte de la ligne (un alias de la `value` de sa `MaskedLine`). |

Ses enfants ont des id : `caption` (le [Label](label.md)), `entry` (la [MaskedLine](masked-line.md)) et `picker`
(le [TimeButton](time-button.md)).

## Touches

| Touche | Ce qu'elle fait |
|---|---|
| chiffres | Saisis par-dessus les places que le format leur donne |
| Up, Down | Faire avancer l'heure selon la position sous le curseur de saisie, en bouclant sur la journée |
| Alt+Down | Faire descendre le cadran d'horloge |
| Alt+lettre | La lettre marquée de la légende donne le focus à la ligne |

Le report se fait comme sur une horloge : `23:59:30` plus une minute donne `00:00:30`.

## Voir aussi

- [`TimeField` dans la référence de la bibliothèque](../../../reference/navml/widgets/dialog/time_field/time_field.md#timefield)
- [TimeButton](time-button.md), [DateField](date-field.md), [MaskedField](masked-field.md), [Field](field.md)
- [Boîtes de dialogue et contrôles](../09-dialogs-and-controls.md)
