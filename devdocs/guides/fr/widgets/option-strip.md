<!-- source: 0c7682ce2495 -->
# OptionStrip

Une rangée d'options d'une fenêtre, chacune une courte étiquette entre crochets, allumée tant qu'elle est active et
basculée par un clic, comme celles de l'éditeur et de la visionneuse sur leur cadre inférieur : `═[↩]═[¶]═`. Chaque
élément est une commande : qu'il soit allumé est la réponse de `checks` de la commande, qu'il soit grisé celle de son
`enables`, si bien que la bande et les menus ne peuvent jamais être en désaccord.

![Une fenêtre avec une bande d'options sur son cadre inférieur, Wrap allumée et Hidden non](../../en/widgets/shots/option-strip.svg)

## En balisage

```nml
from navml.widgets.option_strip import OptionStrip
from navml.widgets.window import Window

#: A window with its options on the bottom frame, right-aligned.
NotesWindow(Window):
    title: "Notes"

    OptionStrip:
        id: options
        target: root
        room: max(0, parent.width - 6)
        width: self.used_width
        height: 1
        anchors:
            right: 3
            bottom: 0
```

Les éléments sont des `OptionItem`, dont les étiquettes sont des callables ; ils sont donc fournis depuis la moitié
écrite à la main, après le constructeur : `self.options.items = (OptionItem(ToggleWrap, lambda: "Wrap"), ...)`.

## En Python

<!-- shot: 40x9 -->
```python
from navkit.commands import Command
from navkit.reactive import bind, reactive
from navml.widgets.option_strip import OptionItem, OptionStrip
from navml.widgets.window import Window


class ToggleWrap(Command):
    title = "Wrap lines"


class ToggleHidden(Command):
    title = "Show hidden characters"


class Notes(Window):
    keys = {"ctrl+w": ToggleWrap}

    wrap: bool = reactive(True)
    hidden: bool = reactive(False)

    def checks(self, command):
        if isinstance(command, ToggleWrap):
            return self.wrap
        if isinstance(command, ToggleHidden):
            return self.hidden
        return super().checks(command)

    async def on_toggle_wrap(self, command) -> bool:
        self.wrap = not self.wrap
        return True

    async def on_toggle_hidden(self, command) -> bool:
        self.hidden = not self.hidden
        return True


def example() -> Notes:
    notes = Notes(title="Notes", x=2, y=1, width=36, height=7)
    strip = OptionStrip(parent=notes)
    strip.target = notes
    strip.items = (
        OptionItem(ToggleWrap, lambda: "Wrap", tooltip=lambda: "Wrap long lines"),
        OptionItem(ToggleHidden, lambda: "Hidden", tooltip=lambda: "Show tabs and line ends"),
    )
    strip.room = bind(lambda s: max(0, s.parent.width - 6))
    strip.width = bind(lambda s: s.used_width)
    strip.height = 1
    strip.x = bind(lambda s: s.parent.width - s.width - 3)
    strip.y = bind(lambda s: s.parent.height - 1)
    return notes
```

La bande ne dessine que ses éléments, rien entre eux : sur un cadre, la propre ligne du cadre apparaît donc à travers.
Elle prend les couleurs de ce dans quoi elle se trouve ; la feuille de style de la bibliothèque n'a aucune règle qui
distingue un élément allumé des autres, donnez-lui-en donc une là où elle se trouve :

```nss
Notes OptionStrip::item:checked   { reverse: true }
Notes OptionStrip::item:disabled  { dim: true }
```

Ctrl+W (la touche de la fenêtre) et un clic sur `[Wrap]` exécutent la même commande, et la bande s'allume d'après la
même réponse ; personne n'a à le lui dire.

## Propriétés

| Propriété | Valeur par défaut | Ce que c'est |
|---|---|---|
| `items` | `()` | Les `OptionItem`, de gauche à droite. Remplacés, jamais modifiés sur place. |
| `target` | `None` | À qui sont ces options : le widget d'où part la commande d'un clic, et dont `checks` et `enables` répondent. |
| `room` | `0` | Les colonnes disponibles ; les éléments qui les dépasseraient sont laissés de côté, le dernier d'abord. |
| `used_width` | calculée | Ce qu'occupent les éléments affichés, pour y lier `width`. |

Un `OptionItem(command, label, lit=None, tooltip=None)` :

| Champ | Ce que c'est |
|---|---|
| `command` | La commande qu'exécute un clic, une classe ou une instance. |
| `label` | Un callable donnant le texte entre les crochets ; `""` laisse l'élément de côté pour le moment. |
| `lit` | Un callable qui remplace le `checks` de la commande : allumé pour une valeur plutôt que pour un interrupteur. |
| `tooltip` | Un callable donnant ce qu'est l'élément ; la touche liée à sa commande est ajoutée après. |

`option_label(word, (unicode, nerd), glyphs)` choisit un symbole que le niveau de glyphes du terminal sait dessiner,
sinon le mot. La partie `::item` prend les états `:checked` (actif) et `:disabled` (sa commande ne peut pas
s'exécuter).

## Voir aussi

- [`OptionStrip` dans la référence de la bibliothèque](../../../reference/navml/widgets/option_strip/option_strip.md#optionstrip)
- [Window](window.md), sur le cadre de laquelle elle se trouve d'ordinaire
- [Événements, commandes et touches](../05-events-commands-keys.md) pour `checks` et `enables`
