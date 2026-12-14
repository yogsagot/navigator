<!-- source: 5f9aca1879be -->
# TimeButton

Le `▐↓▌` à côté d'une ligne d'heure, et le `TimePicker` qu'il déroule : un petit cadran avec les heures, les minutes
et les secondes côte à côte et une flèche au-dessus et au-dessous de chacune. Le bouton lit sa ligne selon
`time_format`, s'ouvre sur cette heure (ou sur l'heure actuelle) et réécrit l'heure choisie avec la même graphie. Un
[TimeField](time-field.md) réunit en un seul widget une légende, une ligne et ce bouton.

![Une ligne d'heure, son sélecteur déroulé sur 09:30:00](../../en/widgets/shots/time-button.svg)

## En balisage

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.masked_line import MaskedLine, mask_for
from navml.widgets.dialog.time_button import TimeButton

#: A time line and its picker, laid out by hand.
MeetingDialog(Dialog):
    modal_width: 40
    modal_height: 8
    title: "Meeting"

    Label:
        x: 2
        y: 2
        width: 10
        text: "~B~egins at"
        link: hour

    MaskedLine:
        id: hour
        x: 13
        y: 2
        width: 10
        mask: mask_for("%H:%M:%S")

    TimeButton:
        id: picker
        x: 23
        y: 2
        width: 3
        height: 1
        link: hour
        time_format: "%H:%M:%S"
```

`link` désigne la ligne que le bouton lit et remplit. Alt+Down dans la ligne déroule le sélecteur, comme le fait un
clic sur le bouton.

## En Python

<!-- shot: 44x14 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.masked_line import MaskedLine, mask_for
from navml.widgets.dialog.time_button import TimeButton


def example() -> Dialog:
    dialog = Dialog(title="Meeting", modal_width=40, modal_height=8)
    hour = MaskedLine(parent=dialog, x=13, y=2, width=10, mask=mask_for("%H:%M:%S"), value="09:30:00")
    Label(parent=dialog, x=2, y=2, width=10, text="~B~egins at", link=hour)
    TimeButton(parent=dialog, x=23, y=2, width=3, height=1, link=hour, time_format="%H:%M:%S")
    return dialog
```

`button.open()` déroule le sélecteur depuis le code ; il renvoie le `TimePicker`, ou `None` quand la ligne ne peut
pas recevoir d'heure.

## Le TimePicker

| Propriété de `TimePicker` | Valeur par défaut | Ce que c'est |
|---|---|---|
| `values` | `(0, 0, 0)` | Les heures, minutes et secondes, toujours sur 24 heures. |
| `column` | `0` | Celle des trois que les touches font avancer : 0, 1 ou 2. |
| `seconds` | `True` | Si les secondes sont affichées et modifiables. |
| `twelve` | `False` | Si l'heure est affichée de 1 à 12, avec une colonne `am`/`pm` en dernier. |

Le bouton règle `seconds` et `twelve` d'après son format : `%S` affiche les secondes, `%p` la colonne `am`/`pm`.

## Propriétés

| Propriété | Valeur par défaut | Ce que c'est |
|---|---|---|
| `link` | `None` | La ligne que le bouton lit et remplit. |
| `time_format` | `"%H:%M:%S"` | Comment la ligne écrit une heure, avec les directives de `strftime`. |

## Touches

Dans la ligne :

| Touche | Ce qu'elle fait |
|---|---|
| Alt+Down | Dérouler le sélecteur |
| Up, Down | Faire avancer l'heure selon la position sous le curseur de saisie |

Dans le sélecteur :

| Touche | Ce qu'elle fait |
|---|---|
| Left, Right, Tab, Shift+Tab | Choisir les heures, les minutes ou les secondes |
| Up, Down | Faire avancer celle qui est choisie d'une unité, en bouclant |
| PgUp, PgDn | La faire avancer de dix |
| deux chiffres | La fixer, et passer à la suivante |
| N | Maintenant |
| A, P | Matin ou après-midi, sur un cadran de 12 heures |
| Enter | Choisir : l'heure va dans la ligne |
| Esc | Fermer, en laissant la ligne telle qu'elle était |

Un clic sur un nombre le choisit, un clic sur `▲` ou `▼` le fait avancer, et la molette au-dessus d'un nombre fait
avancer celui-là.

## Voir aussi

- [`TimeButton` dans la référence de la bibliothèque](../../../reference/navml/widgets/dialog/time_button/time_button.md#timebutton)
- [TimeField](time-field.md), [DateButton](date-button.md), [MaskedLine](masked-line.md)
- [Boîtes de dialogue et contrôles](../09-dialogs-and-controls.md)
