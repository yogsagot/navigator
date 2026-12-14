<!-- source: 3ba862d1356b -->
# HexLine

Les octets du texte d'une autre ligne sous forme de paires hexadécimales, édités en hexadécimal : le `THexLine` de DOS
Navigator, que la boîte *Rechercher* de la visionneuse place sous *Rechercher*. Elle affiche et édite le texte de
l'[InputLine](input-line.md) que désigne son `link` ; taper dans l'une ou l'autre change les deux.

![Une boîte de dialogue avec une ligne de texte et, dessous, le même texte en octets hexadécimaux](../../en/widgets/shots/hex-line.svg)

## En balisage

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.hex_line import HexLine
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label

#: Search for text or bytes.
SearchDialog(Dialog):
    modal_width: 48
    modal_height: 11
    title: "Find"

    Label:
        x: 2
        y: 2
        width: 6
        text: "~T~ext"
        link: text

    InputLine:
        id: text
        x: 9
        y: 2
        anchors:
            right: 2

    Label:
        x: 2
        y: 4
        width: 6
        text: "~H~ex"
        link: bytes

    HexLine:
        id: bytes
        x: 9
        y: 4
        height: 1
        anchors:
            right: 2
        link: text
```

## En Python

<!-- shot: 54x13 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.hex_line import HexLine
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label


def example() -> Dialog:
    dialog = Dialog(title="Find", modal_width=48, modal_height=11)
    text = InputLine(parent=dialog, x=9, y=2, width=37, value="Navigator")
    hexes = HexLine(parent=dialog, x=9, y=4, width=37, height=1, link=text)
    Label(parent=dialog, x=2, y=2, width=6, text="~T~ext", link=text)
    Label(parent=dialog, x=2, y=4, width=6, text="~H~ex", link=hexes)
    return dialog
```

`data` contient les octets. Ce sont ceux du texte dans `encoding`, mais une édition hexadécimale peut produire des
octets qui ne forment aucun texte dans cet encodage (`FF` en UTF-8) : `data` les garde, et la ligne de texte affiche
`U+FFFD` pour ce qui ne se décode pas. Lisez `data`, et non le texte, quand ce sont les octets qui vous intéressent.

## Propriétés

| Propriété | Valeur par défaut | Ce que c'est |
|---|---|---|
| `link` | `None` | L'`InputLine` dont elle affiche le texte ; en balisage, un `id` du même document. |
| `encoding` | `"utf-8"` | L'encodage du texte en octets. |
| `data` | `b""` | Les octets, remplacés en entier à chaque édition. |
| `cursor` | `0` | L'octet sur lequel est le curseur. |
| `low` | `False` | Si le curseur est sur le quartet de poids faible de l'octet. |

## Touches

| Touche | Ce qu'elle fait |
|---|---|
| `0`-`9`, `A`-`F` | Fixer le quartet de poids fort, puis le faible, puis avancer ; au-delà de la fin, un octet `00` est d'abord ajouté |
| Left, Right | Avancer ou reculer d'un quartet |
| Backspace | Supprimer l'octet précédent (celui sous le curseur, s'il est sur son quartet faible) |
| Delete | Supprimer l'octet sous le curseur |
| Up | Le contrôle précédent, comme Shift+Tab |

Toute autre touche imprimable est avalée. Tab, Enter et Esc appartiennent à la boîte de dialogue. Les deux curseurs se
suivent l'un l'autre, et la ligne reste de gauche à droite sur un écran mis en miroir.

## Voir aussi

- [`HexLine` dans la référence de la bibliothèque](../../../reference/navml/widgets/dialog/hex_line/hex_line.md#hexline)
- [InputLine](input-line.md), [MaskedLine](masked-line.md)
- [Boîtes de dialogue et contrôles](../09-dialogs-and-controls.md)
