<!-- source: 315cf2589486 -->
# Feuilles de style

Les couleurs ne s'écrivent jamais dans le code. Un widget dessine avec `self.style` ou `self.part_style(...)`, et une
feuille de style `.nss` dit ce qu'ils valent. Le langage a la forme de CSS : sélecteurs, accolades, cascade par
spécificité.

## Une feuille

```nss
/* Variables first; a theme redefines them. */
$surface: blue;
$accent: light_cyan;

Panel { fg: $accent; bg: $surface }
Panel:focused { bold: true }
Panel::row:selected { fg: black; bg: cyan }
Panel:active::row:selected { bg: light_cyan }
Dialog Button.default { fg: white }
#clock { fg: yellow; bg: black }
MenuBar, KeyBar { fg: black; bg: cyan }
```

Les déclarations sont les champs de [`Style`](../../reference/navkit/style.md#style) -- `fg`, `bg`, `bold`, `dim`,
`italic`, `underline`, `reverse`, `strike` -- ou une propriété qu'un widget déclare (voir plus bas). Les valeurs sont
des littéraux :

| Sorte | Écriture |
|---|---|
| couleur nommée | `black` ... `light_gray`, `dark_gray` ... `white` (les seize noms VGA) |
| indice de palette | `0` à `255` |
| couleur vraie | `#0088ff`, `rgb(0, 136, 255)` |
| celle du terminal | `default` (sur `fg` et `bg`) |
| drapeau | `true`, `false` |
| variable | `$name` |

Une propriété inconnue, une valeur illisible ou une variable non définie est une erreur qui indique la ligne.

## Sélecteurs

| Sélecteur | Correspond à |
|---|---|
| `Panel` | un widget dont la classe, ou une classe de base, s'appelle `Panel` |
| `.default` | un widget ayant cette classe dans `classes` |
| `:focused` | un widget dont l'attribut de ce nom est vrai (`focused`, `focus_within`, `hovered`, `inert`, ou tout attribut réactif à vous) |
| `:not(.hidden)` | la négation d'un sélecteur composé |
| `#clock` | un widget dont le `name` est `clock` |
| `Panel::row` | une *partie* que le widget dessine, et non un widget |
| `Dialog Button`, `Dialog > Button` | descendant, enfant |

La spécificité est celle de CSS : les noms, puis les classes et les états, puis les types. En cas d'égalité, la règle
chargée en dernier l'emporte. Il n'y a pas de `!important`.

`#name` correspond au [`Widget.name`](../../reference/navkit/widget.md#widgetname) réactif, et non à un `id` du
balisage. Un widget qu'une règle nomme a besoin de `name: "clock"` dans son balisage.

## La cascade

Le [`style`](../../reference/navkit/widget.md#widgetstyle) d'un widget est une valeur calculée, dans cet ordre :

1. le style du parent (tout champ de `Style` s'hérite),
2. les règles qui correspondent,
3. le [`inline_style`](../../reference/navkit/widget.md#widgetinline_style) du widget lui-même.

Un widget dont la feuille ne dit rien ressemble à son conteneur. `style` ne peut pas être affecté ; pour changer le
style d'un seul widget, passez par son style en ligne, ou marquez-le d'une classe :

```python
widget.merge_style("bg: red")        # overlays one property, keeps the rest
widget.inline_style = "fg: white; bold: true"  # replaces the inline style
widget.add_class("warning")          # matches .warning rules
widget.remove_class("warning")
```

Seuls les attributs réactifs mettent le style à jour : un `:state` qui lit un attribut ordinaire correspond une fois
et plus jamais.

## Parties

Ce qu'un widget dessine sans que ce soit un widget à part entière -- les lignes d'une liste, le titre d'un cadre --
est une partie. Le widget déclare ses parties et transmet leurs états lorsqu'il dessine.

<!-- test -->
```python
from navkit.application import Application
from navkit.reactive import reactive
from navkit.style import BLUE, CYAN, WHITE, YELLOW
from navkit.stylesheet import parse
from navkit.widget import Widget


class Names(Widget):
    parts = ("row",)
    items: tuple[str, ...] = reactive(())
    cursor: int = reactive(0)

    def render(self, surface):
        surface.fill(0, 0, self.width, self.height, " ", self.style)
        for y, name in enumerate(self.items[: self.height]):
            style = self.part_style("row", selected=y == self.cursor, classes=[name.rsplit(".", 1)[-1]])
            surface.draw_text(0, y, name.ljust(self.width), style, self.width)


sheet = parse("""
Names { fg: white; bg: blue }
Names::row.py { fg: yellow }
Names::row:selected { bg: cyan }
""")
names = Names(width=20, height=5)
Application(names, stylesheet=sheet)  # attaching it to an application gives it the sheet
names.items = ("setup.py", "README.md")

assert names.style.fg == WHITE and names.style.bg == BLUE
assert names.part_style("row", selected=True, classes=["py"]).bg == CYAN
assert names.part_style("row", classes=["py"]).fg == YELLOW
```

- `part_style(part, *, classes=(), **states)` prend les classes et les états de la partie ; seuls les états vrais
  comptent.
- Une partie hérite du style propre du widget ; un état ou une classe du widget peut restreindre une partie :
  `Panel:active::row`, `EditWindow.modified::title`.
- Un nom de partie que le widget ne liste pas dans `parts` lève une exception au premier dessin.
- Résolvez une partie une fois par ligne ou par trame, pas par cellule.

## Propriétés de style

Un réglage qui n'est pas une couleur -- une bordure, un jeu de caractères -- est une
[`StyleProperty`](../../reference/navkit/stylesheet.md#styleproperty) déclarée sur le widget qui la lit. La valeur par
défaut donne le type ; `values` restreint un mot-clé à un vocabulaire. Elles ne s'héritent pas.

<!-- test -->
```python
from navkit.application import Application
from navkit.stylesheet import StyleProperty, parse
from navkit.widget import Widget


class Meter(Widget):
    meter_marks = StyleProperty("blocks", values=("blocks", "hashes"))

    def render(self, surface):
        mark = "#" if self.meter_marks == "hashes" else "█"
        surface.draw_text(0, 0, mark * 5, self.style)


meter = Meter(name="cpu")
Application(meter, stylesheet=parse("#cpu { meter_marks: hashes }"))
assert meter.meter_marks == "hashes"

other = Meter()
other.merge_style("meter_marks: blocks")
assert other.meter_marks == "blocks"
```

Lire une propriété de style donne la réponse de la cascade ; en affecter une lève une exception. Une feuille qui nomme
une propriété qu'aucun widget importé ne déclare est refusée, donc **une feuille est analysée après l'import des
widgets qu'elle met en forme**. `Widget.border` (`single`, `double`, ...) et `Widget.caret` (la forme du curseur) sont
déclarées sur tous les widgets.

## Dans le balisage

Le bloc `style:` d'un composant est son style en ligne, dans la grammaire de valeurs de la feuille elle-même,
variables comprises :

```nml
from navkit.widget import Widget

StatusLine(Widget):
    name: "status"
    style:
        fg: black
        bg: $accent
```

## Charger des feuilles et des thèmes

[`parse(text)`](../../reference/navkit/stylesheet.md#parse) lit une feuille ;
[`read(*paths)`](../../reference/navkit/stylesheet.md#read) et
[`load(pairs)`](../../reference/navkit/stylesheet.md#load) en fusionnent plusieurs dans l'ordre. Les variables de
toutes les feuilles sont fusionnées d'abord, les dernières l'emportant, de sorte qu'un thème est une feuille de
définitions de variables chargée après les règles.

```python
from navkit.stylesheet import read

app.stylesheet = read("app.nss", "themes/dark.nss")  # reactive: the next frame repaints in the new colours
```

Un widget peut apporter sa propre feuille dans [`stylesheet`](../../reference/navkit/widget.md#widgetstylesheet),
qui régit alors ce widget et son sous-arbre à la place de celle de l'application.

Les règles de Navigator sont `navigator/styles/navigator.nss` (avec `attributes.nss`) ; chaque thème de
`navigator/styles/themes/` définit les variables. `load_scheme(theme)` dans `navigator/lib/appearance/scheme.py`
importe les widgets et les lit dans l'ordre :

```python
from navigator.lib.appearance.scheme import load_scheme

app.stylesheet = load_scheme("nord")
```

`--theme NAME` en choisit un au démarrage et `--list-themes` les énumère ; les palettes *Options > Couleurs* de
l'utilisateur et ses thèmes enregistrés se trouvent à côté de `navigator.ini`.
