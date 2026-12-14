<!-- source: 9a294b3f4fbf -->
# DateField

Une légende, une ligne contenant une date et le bouton `▐↓▌` qui déroule un calendrier où en choisir une : un
[Field](field.md) dont le bouton d'historique est un [DateButton](date-button.md). La ligne est une
[MaskedLine](masked-line.md) avec des chiffres aux places que leur donne `date_format`.

![Un champ de date contenant 15-03-2026 dans une boîte de dialogue](../../en/widgets/shots/date-field.svg)

## En balisage

```nml
from navml.widgets.dialog.date_field import DateField
from navml.widgets.dialog.dialog import Dialog

#: Ask when a task is due.
DueDialog(Dialog):
    modal_width: 40
    modal_height: 8
    title: "Due date"

    DateField:
        id: due
        x: 2
        y: 2
        width: 26
        height: 1
        label_text: "~D~ue on"
        label_width: 10
        date_format: "%d-%m-%Y"
```

Contrairement à un [Field](field.md), un `DateField` n'a pas de hauteur propre : écrivez `height: 1`. `value` est le
texte de la ligne, dans l'écriture de `date_format`. Initialisez-la depuis Python (`dialog.due.value = "15-03-2026"`)
et relisez-la de la même façon ; `datetime.datetime.strptime(value, format)` la transforme en date.

## En Python

<!-- shot: 44x10 -->
```python
from navml.widgets.dialog.date_field import DateField
from navml.widgets.dialog.dialog import Dialog


def example() -> Dialog:
    dialog = Dialog(title="Due date", modal_width=40, modal_height=8)
    due = DateField(parent=dialog, x=2, y=2, width=26, height=1, label_text="~D~ue on", label_width=10,
                    date_format="%d-%m-%Y")
    due.value = "15-03-2026"    # an alias of the line's value: set once the field is built
    return dialog
```

## Propriétés

| Propriété | Valeur par défaut | Ce que c'est |
|---|---|---|
| `label_text` | `""` | La légende, avec une séquence `~A~`. |
| `label_width` | `12` | Le nombre de colonnes qu'occupe la légende avant le début de la ligne. |
| `date_format` | `"%d-%m-%Y"` | Comment la ligne écrit une date, en directives de `strftime`. |
| `value` | `""` | Le texte de la ligne (un alias de la `value` de sa `MaskedLine`). |

Ses enfants ont des ids : `caption` (le [Label](label.md)), `entry` (la [MaskedLine](masked-line.md)) et `picker`
(le [DateButton](date-button.md)).

## Touches

| Touche | Ce qu'elle fait |
|---|---|
| chiffres | Saisis par-dessus les places que leur donne le format |
| Up, Down | Font avancer la date selon la place sous le curseur : un jour ou dix, un mois ou dix, une année jusqu'à mille |
| Alt+Down | Déroule le calendrier |
| Alt+lettre | La lettre marquée de la légende donne le focus à la ligne |

L'avancée reporte comme le fait un calendrier : `31-10-2026` plus un jour donne `01-11-2026`.

## Voir aussi

- [`DateField` dans la référence de la bibliothèque](../../../reference/navml/widgets/dialog/date_field/date_field.md#datefield)
- [DateButton](date-button.md), [TimeField](time-field.md), [MaskedField](masked-field.md), [Field](field.md)
- [Boîtes de dialogue et contrôles](../09-dialogs-and-controls.md)
