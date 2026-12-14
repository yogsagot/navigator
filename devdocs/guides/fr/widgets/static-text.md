<!-- source: ca0c83f4b971 -->
# StaticText

Un bloc de texte qui revient à la ligne et ne prend jamais le clavier : le `TStaticText` de Turbo Vision. Les propres mots d'une boîte de dialogue vont dans l'un d'eux. Une légende qui appartient à un contrôle et lui donne le focus est plutôt un [Label](label.md).

![Du texte statique dans une boîte de dialogue : un paragraphe renvoyé à la ligne et une ligne centrée](../../en/widgets/shots/static-text.svg)

## En balisage

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText

#: Say what the program is.
AboutDialog(Dialog):
    modal_width: 46
    modal_height: 12
    title: "About"
    buttons: "ok"

    StaticText:
        x: 2
        y: 2
        height: 3
        anchors:
            right: 2
        wrap: True
        text: "A two-panel file manager for POSIX terminals, in the manner of DOS Navigator."

    StaticText:
        x: 2
        y: 6
        anchors:
            right: 2
        align: "center"
        links: True
        text: "https://github.com/yogsagot/navigator"
```

`StaticText` fait une ligne de haut sauf indication contraire : donnez-lui une `height` pour un texte renvoyé à la ligne.

## En Python

<!-- shot: 52x14 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText


def example() -> Dialog:
    dialog = Dialog(title="About", buttons="ok", modal_width=46, modal_height=12)
    StaticText(parent=dialog, x=2, y=2, width=42, height=3, wrap=True,
               text="A two-panel file manager for POSIX terminals, in the manner of DOS Navigator.")
    StaticText(parent=dialog, x=2, y=6, width=42, align="center", links=True,
               text="https://github.com/yogsagot/navigator")
    return dialog
```

Changez ce qu'il dit en affectant `text` ; il se redessine.

## Propriétés

| Propriété | Valeur par défaut | Ce que c'est |
|---|---|---|
| `text` | `""` | Le texte. Il peut contenir des sauts de ligne et une séquence `~A~`, dessinée dans la couleur des raccourcis. |
| `align` | `"left"` | `left`, `center` ou `right`, pour chaque ligne séparément. |
| `wrap` | `False` | Reporte sur la ligne suivante une ligne plus longue que le widget ; désactivé, la ligne est coupée. |
| `links` | `False` | Écrit une adresse `http://` ou `https://` du texte sous forme d'hyperlien que le terminal peut ouvrir. |

## Voir aussi

- [`StaticText` dans la référence de la bibliothèque](../../../reference/navml/widgets/dialog/static_text/static_text.md#statictext)
- [Label](label.md), [Button](button.md)
- [Boîtes de dialogue et contrôles](../09-dialogs-and-controls.md)
