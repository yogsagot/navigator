<!-- source: 10fdcd9cbfc8 -->
# MaskedLine

Une ligne dont les chiffres ont des places fixes : une date, une heure, un mode de fichier. Les séparateurs font partie de la ligne et ne peuvent pas être écrasés ; seul un chiffre y entre, à une place prévue pour lui. C'est une [InputLine](input-line.md) en dessous, elle se met donc là où l'on en mettrait une.

![Deux lignes à masque dans une boîte de dialogue : une date et un mode de fichier en octal](../../en/widgets/shots/masked-line.svg)

## En balisage

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.masked_line import MaskedLine

#: Set a file's date and mode.
StampDialog(Dialog):
    modal_width: 36
    modal_height: 11
    title: "Stamp"

    Label:
        x: 2
        y: 2
        width: 8
        text: "~D~ate"
        link: date

    MaskedLine:
        id: date
        x: 11
        y: 2
        width: 12
        mask: "99-99-9999"

    Label:
        x: 2
        y: 4
        width: 8
        text: "~M~ode"
        link: mode

    MaskedLine:
        id: mode
        x: 11
        y: 4
        width: 6
        mask: "9999"
        base: 8
```

`mask` est la forme : `9` est une place pour un chiffre, `A` une place pour le `a` ou le `p` du `am`/`pm` d'une heure sur 12 heures, et tout le reste est dessiné tel quel et sauté. `mask_for("%d-%m-%Y")` (dans le même module) en déduit une d'un format `strftime`.

## En Python

<!-- shot: 42x13 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.masked_line import MaskedLine


def example() -> Dialog:
    dialog = Dialog(title="Stamp", modal_width=36, modal_height=11)
    date = MaskedLine(parent=dialog, x=11, y=2, width=12, mask="99-99-9999", value="31-12-1999")
    mode = MaskedLine(parent=dialog, x=11, y=4, width=6, mask="9999", base=8, value="0644")
    Label(parent=dialog, x=2, y=2, width=8, text="~D~ate", link=date)
    Label(parent=dialog, x=2, y=4, width=8, text="~M~ode", link=mode)
    return dialog
```

`value` est le texte entier, séparateurs compris. Une ligne vide reste vide jusqu'à ce qu'un chiffre y entre ; ensuite, une place vide est une espace : vérifiez donc `value` avant de la lire comme une date.

## Propriétés

| Propriété | Valeur par défaut | Ce que c'est |
|---|---|---|
| `mask` | `""` | La forme : `9` la place d'un chiffre, `A` une place `am`/`pm`, tout le reste un littéral. |
| `base` | `10` | Les chiffres qu'une place accepte, de `0` à `base - 1` ; huit pour un mode de fichier. |
| `page_keys` | `True` | Si PgUp et PgDn font avancer la place de dix ; désactivées, elles passent vers l'extérieur. |
| `value` | `""` | Le texte, comme celui d'[InputLine](input-line.md). |

## Touches

| Touche | Ce qu'elle fait |
|---|---|
| Un chiffre | Écrase la place sous le curseur ; le curseur passe à la suivante |
| `a`, `p` | Règle la place `am`/`pm`, où que soit le curseur |
| Left, Right, Home, End | Se déplacer entre les places |
| Up, Down | Fait varier le nombre sous le curseur de la valeur de la place, avec retenue et rebouclage |
| PgUp, PgDn | Fait varier de dix fois cette valeur |
| Delete, Backspace | Vide la place sous le curseur ; Backspace recule ensuite |
| Alt+Down | Déroule le sélecteur de son bouton, dans un [DateField](date-field.md) ou un [TimeField](time-field.md) |

Toute autre touche est refusée, lettres et collages compris, à part celles de la boîte de dialogue elle-même.

## Voir aussi

- [`MaskedLine` dans la référence de la bibliothèque](../../../reference/navml/widgets/dialog/masked_line/masked_line.md#maskedline)
- [MaskedField](masked-field.md), [DateField](date-field.md), [TimeField](time-field.md), [InputLine](input-line.md)
- [Boîtes de dialogue et contrôles](../09-dialogs-and-controls.md)
