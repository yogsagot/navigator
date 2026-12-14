<!-- source: 2d50aa797923 -->
# DateButton

Le `▐↓▌` à côté d'une ligne de date, et le `Calendar` qu'il déroule : le `TCalendarView` de Turbo Vision, avec un
curseur qui choisit. Le bouton lit sa ligne selon `date_format`, s'ouvre sur ce jour (ou sur aujourd'hui) et réécrit
le jour choisi avec la même graphie. Un [DateField](date-field.md) réunit en un seul widget une légende, une ligne et
ce bouton.

![Une ligne de date, son calendrier déroulé sur mars 2026](../../en/widgets/shots/date-button.svg)

## En balisage

```nml
from navml.widgets.dialog.date_button import DateButton
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.masked_line import MaskedLine, mask_for

#: A date line and its calendar, laid out by hand.
StartDialog(Dialog):
    modal_width: 40
    modal_height: 8
    title: "Start"

    Label:
        x: 2
        y: 2
        width: 10
        text: "~S~tarts on"
        link: day

    MaskedLine:
        id: day
        x: 13
        y: 2
        width: 12
        mask: mask_for("%d-%m-%Y")

    DateButton:
        id: picker
        x: 25
        y: 2
        width: 3
        height: 1
        link: day
        date_format: "%d-%m-%Y"
```

`link` désigne la ligne que le bouton lit et remplit. Alt+Down dans la ligne déroule le calendrier, comme le fait un
clic sur le bouton.

## En Python

<!-- shot: 44x22 -->
```python
from navml.widgets.dialog.date_button import DateButton
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.masked_line import MaskedLine, mask_for


def example() -> Dialog:
    dialog = Dialog(title="Start", modal_width=40, modal_height=8)
    day = MaskedLine(parent=dialog, x=13, y=2, width=12, mask=mask_for("%d-%m-%Y"), value="15-03-2026")
    Label(parent=dialog, x=2, y=2, width=10, text="~S~tarts on", link=day)
    DateButton(parent=dialog, x=25, y=2, width=3, height=1, link=day, date_format="%d-%m-%Y")
    return dialog
```

`button.open()` déroule le calendrier depuis le code ; il renvoie le `Calendar`, ou `None` quand la ligne ne peut pas
recevoir de date.

## Le Calendar

Le calendrier montre un mois : le mois et l'année entre deux flèches sur la ligne du haut, les noms des jours de la
semaine, six semaines et, en dessous, le jour sous le curseur écrit selon `date_format` -- ce que le choix écrira. Les
semaines commencent le lundi (`first_weekday`, ou `CalendarView.default_first_weekday` pour tous les calendriers). Un
clic sur le mois ou l'année en déroule la liste. `CalendarView` est la même grille sans le cadre, pour une fenêtre à
elle.

| Propriété de `CalendarView` | Valeur par défaut | Ce que c'est |
|---|---|---|
| `day` | `2000-01-01` | Le jour sous le curseur ; le mois affiché est le sien. |
| `first_weekday` | `0` | Le jour de la semaine de la première colonne : 0 est lundi, 6 est dimanche. |
| `date_format` | `""` | Comment la ligne sous les semaines écrit le jour ; vide, pas de telle ligne. |
| `system` | `"gregorian"` | Le calendrier de la grille, une clé de `navml.calendars.SYSTEMS`. |
| `label` | `""` | Le calendrier dans lequel la ligne sous les semaines écrit le jour. |
| `compact` | `False` | Seulement les semaines que compte le mois, la ligne écrite juste en dessous. |

## Propriétés

| Propriété | Valeur par défaut | Ce que c'est |
|---|---|---|
| `link` | `None` | La ligne que le bouton lit et remplit. |
| `date_format` | `"%d-%m-%Y"` | Comment la ligne écrit une date, avec les directives de `strftime`. |

## Touches

Dans la ligne :

| Touche | Ce qu'elle fait |
|---|---|
| Alt+Down | Dérouler le calendrier |
| Up, Down | Faire avancer la date selon la position sous le curseur de saisie |

Dans le calendrier :

| Touche | Ce qu'elle fait |
|---|---|
| Left, Right, Up, Down | Un jour, une semaine |
| PgUp, PgDn | Un mois |
| Ctrl+PgUp, Ctrl+PgDn | Une année |
| Home, End | Le premier et le dernier jour du mois |
| T | Aujourd'hui |
| M, Y | Dérouler la liste des mois ou des années |
| Tab, Shift+Tab | Entre les jours, le mois et l'année |
| Enter, Space | Choisir le jour : il va dans la ligne |
| Esc | Fermer, en laissant la ligne telle qu'elle était |

Un clic sur un jour le choisit ; un clic sur une flèche, ou la molette, change de mois.

## Voir aussi

- [`DateButton` dans la référence de la bibliothèque](../../../reference/navml/widgets/dialog/date_button/date_button.md#datebutton)
- [DateField](date-field.md), [TimeButton](time-button.md), [MaskedLine](masked-line.md),
  [HistoryList](history-list.md)
- [Boîtes de dialogue et contrôles](../09-dialogs-and-controls.md)
