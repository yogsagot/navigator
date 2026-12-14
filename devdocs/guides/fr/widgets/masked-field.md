<!-- source: 36b89890519f -->
# MaskedField

Une légende et une [MaskedLine](masked-line.md) côte à côte : des chiffres à des places fixes, et rien d'autre. La
forme d'un [Field](field.md), sans le bouton d'historique.

![Un champ masqué dans une boîte de dialogue, contenant une heure](../../en/widgets/shots/masked-field.svg)

## En balisage

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.masked_field import MaskedField

#: When to start.
StartDialog(Dialog):
    modal_width: 36
    modal_height: 9
    title: "Start"

    MaskedField:
        id: when
        y: 2
        anchors:
            left: 2
            right: 2
        label_text: "~A~t"
        label_width: 6
        mask: "99:99"
```

## En Python

<!-- shot: 42x11 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.masked_field import MaskedField


def example() -> Dialog:
    dialog = Dialog(title="Start", modal_width=36, modal_height=9)
    when = MaskedField(parent=dialog, x=2, y=2, width=13, label_text="~A~t", label_width=6, mask="99:99")
    when.value = "23:59"
    return dialog
```

`value` atteint la ligne intérieure (`field.entry.value`) dans les deux sens.

## Propriétés

| Propriété | Valeur par défaut | Ce que c'est |
|---|---|---|
| `value` | `""` | Le texte de la ligne (un alias de `entry.value`). |
| `label_text` | `""` | La légende, avec une séquence `~A~`. |
| `label_width` | `12` | Les colonnes qu'occupe la légende avant le début de la ligne. |
| `mask` | `""` | La forme : `9` la place d'un chiffre, tout le reste un littéral. |
| `base` | `10` | Quels chiffres accepte une place, de `0` à `base - 1`. |
| `page_keys` | `True` | Si PgUp et PgDn font avancer la ligne de dix, ou passent vers l'extérieur. |
| `key` | `""` | Ce que le champ modifie, par son nom, pour une page qui initialise et recueille ses champs. |

Ses parties ont des ids : `caption` (le `Label`) et `entry` (la `MaskedLine`).

## Touches

Alt+lettre met le clavier dans la ligne ; toutes les autres touches sont celles de la [MaskedLine](masked-line.md).

## Voir aussi

- [`MaskedField` dans la référence de la bibliothèque](../../../reference/navml/widgets/dialog/masked_field/masked_field.md#maskedfield)
- [MaskedLine](masked-line.md), [Field](field.md), [DateField](date-field.md), [TimeField](time-field.md)
- [Boîtes de dialogue et contrôles](../09-dialogs-and-controls.md)
