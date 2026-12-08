<!-- source: 80b88576cd08 -->
# Widgets

Un [`Widget`](../../reference/navkit/widget.md#widget) est un rectangle dans un arbre. Il dessine ses propres
cellules, peut prendre le clavier et reçoit les événements de souris qui le visent. Tout ce qui est à l'écran, du
cadre d'une ligne de panneau au bureau entier, en est un.

## Géométrie

`x`, `y`, `width` et `height` sont réactifs et **relatifs au parent**. La racine se trouve à l'origine de l'écran.

```python
from navkit.widget import Widget

box = Widget(x=2, y=1, width=30, height=8, name="box")
```

L'application appelle [`layout(width, height)`](../../reference/navkit/widget.md#widgetlayout) sur la racine à chaque
redimensionnement. Par défaut, un widget prend toute la surface et la transmet à ses enfants, en laissant de côté tout
bord qui porte une liaison. Ainsi, **un widget placé depuis Python lie ses bords** au lieu de les assigner, sinon la
première disposition le rend aussi grand que son parent :

```python
from navkit.reactive import bind

popup.pin_rect(10, 3, 40, 12)            # fixed rectangle
overlay.fill_parent()                    # follows the parent's size
status.height = bind(lambda w: 1)        # a size of its own ...
status.pin_edges(left=0, right=0, bottom=0)  # ... and insets from the parent's edges
```

[`pin_rect()`](../../reference/navkit/widget.md#widgetpin_rect),
[`fill_parent()`](../../reference/navkit/widget.md#widgetfill_parent) et
[`pin_edges()`](../../reference/navkit/widget.md#widgetpin_edges) sont des raccourcis pour des
[liaisons](04-reactive.md) ; toute autre forme est un `bind()` écrit par vous :

```python
sidebar.width = bind(lambda w: w.parent.width // 3)
```

En balisage, la géométrie s'écrit sous forme de propriétés et d'`anchors:`, et elle est entièrement liée.

## Dessin

[`render(surface)`](../../reference/navkit/widget.md#widgetrender) dessine le widget, mais pas ses enfants. La
[`Surface`](../../reference/navkit/screen.md#surface) couvre exactement le widget : dessinez donc à partir de `0, 0` ;
rien à l'extérieur n'est accessible.

```python
from navkit.screen import DOUBLE_BOX


class Frame(Widget):
    parts = ("title",)

    def render(self, surface):
        surface.draw_box(0, 0, self.width, self.height, self.style, charset=DOUBLE_BOX, fill=" ")
        caption = " Files "
        surface.draw_text((self.width - len(caption)) // 2, 0, caption, self.part_style("title"))
```

- [`fill(x, y, w, h, char, style)`](../../reference/navkit/screen.md#surfacefill) remplit un rectangle.
- [`draw_text(x, y, text, style, max_width)`](../../reference/navkit/screen.md#surfacedraw_text) dessine une chaîne
  et renvoie le nombre de cellules utilisées.
- [`draw_runs(x, y, runs, max_width)`](../../reference/navkit/screen.md#surfacedraw_runs) dessine une chaîne en
  plusieurs styles, donnée sous forme de paires `(text, style)`.
- [`draw_box(x, y, w, h, style, charset=, fill=)`](../../reference/navkit/screen.md#surfacedraw_box) trace un cadre.

**Dessinez le texte avec `draw_text`/`draw_runs`, jamais cellule par cellule.** Ces méthodes disposent l'hébreu et
l'arabe, les caractères larges et les signes combinants, et inversent le texte sur un écran de droite à gauche. Une
légende avec une lettre en surbrillance est un seul appel à `draw_runs` :

```python
surface.draw_runs(1, 0, [("~", normal), ("C", hot), ("opy", normal)])
```

Les couleurs viennent de la feuille de style : `self.style` pour le widget, `self.part_style("row", selected=True)`
pour une partie nommée qu'il dessine (voir [Feuilles de style](06-stylesheets.md)).
[`render_after()`](../../reference/navkit/widget.md#widgetrender_after) dessine par-dessus les enfants, pour une
décoration qui doit rester au premier plan.

## L'arbre

[`add(child)`](../../reference/navkit/widget.md#widgetadd) ajoute l'enfant à la fin et le renvoie ; le dernier enfant
est au-dessus. [`remove(child)`](../../reference/navkit/widget.md#widgetremove) le détache, avec tout ce qui se trouve
sous lui. `parent` et `children` sont ce que leur nom indique.

```python
window = desktop.add(Window())
desktop.raise_child(window)   # reorder; never remove and re-add to raise
desktop.remove(window)
```

Un enfant peut aussi recevoir son parent dans le constructeur : `Label(parent=dialog)`.

## Cycle de vie : `mounted()` et `unmounting()`

Un widget est *monté* tant qu'il se trouve dans l'arbre d'une application
([`is_mounted`](../../reference/navkit/widget.md#widgetis_mounted)).
[`mounted()`](../../reference/navkit/widget.md#widgetmounted) est appelée dès qu'il y entre (les parents d'abord) ;
[`unmounting()`](../../reference/navkit/widget.md#widgetunmounting) juste avant qu'il en sorte (les enfants d'abord).
Ce sont deux méthodes synchrones ordinaires.

```python
class Clock(Widget):
    def mounted(self):
        # The application, the stylesheet and the size are all there now.
        self._timer = self.application.call_every(1, self._tick)

    def unmounting(self):
        # Release what the reactive layer does not own: timers, processes, files.
        self._timer.cancel()

    async def _tick(self):
        self.invalidate()
```

Les effets sont créés dans `mounted()` eux aussi ; `remove()` les supprime (voir [Valeurs réactives](04-reactive.md)).

## Focus

Les touches vont à [`Application.focused`](../../reference/navkit/application.md#applicationfocused). Un widget qui
les veut définit `can_focus = True` et prend le clavier avec
[`focus()`](../../reference/navkit/widget.md#widgetfocus).
[`focus_next()`](../../reference/navkit/app/focus.md#focusfocus_next) avance dans l'ordre de tabulation (les widgets
visibles et focalisables, dans l'ordre de l'arbre).

Une touche va d'abord au widget qui a le focus, puis à chacun de ses ancêtres, jusqu'à ce qu'un gestionnaire renvoie
`True`. Quand rien n'a le focus, elle n'atteint que la racine.

```python
field = dialog.add(InputLine())
field.can_focus = True        # InputLine already does this
field.focus()                 # False if it cannot take focus now
assert field.focused          # computed; also the :focused state in a stylesheet
```

Définissez `can_focus` dans `__init__` ou dans le balisage, jamais comme simple attribut de classe : il masquerait
l'attribut réactif.

## Les touches et la souris

`on_key` reçoit un [`KeyEvent`](../../reference/navkit/events.md#keyevent) : `name` est la touche complète
(`"ctrl+shift+f6"`), `matches()` la compare à des spécifications, `char` est le texte tapé, `is_printable` dit s'il
faut l'insérer.

```python
async def on_key(self, event):
    if event.matches("ctrl+y"):
        self.delete_line()
    elif event.is_printable:
        self.insert(event.char)
    else:
        return False  # not ours: let the ancestors have it
    return True
```

`on_mouse_click` reçoit un [`MouseClickEvent`](../../reference/navkit/events.md#mouseclickevent) dans **les
coordonnées propres du widget**. Il reçoit tous les signalements de la souris, déplacements et molette compris :
vérifiez donc `action` et `button`. Un double clic arrive sous forme de `DoubleClickEvent` (`on_double_click`) après
son appui ; un collage sous forme de `PasteEvent` (`on_paste`), proposé le long du chemin du focus comme une touche.

```python
async def on_mouse_click(self, event):
    if event.button == "left" and event.action == "press":
        self.cursor = event.y
        return True
    if event.is_wheel:
        self.scroll(-3 if event.button == "wheel_up" else 3)
        return True
    return False
```

Les touches liées à des commandes sont un meilleur outil qu'un long `on_key` ; voir
[Événements, commandes et touches](05-events-commands-keys.md).

## Widgets modaux et superpositions

[`Application.overlay(widget)`](../../reference/navkit/app/focus.md#focusoverlay) ajoute un widget comme dernier
enfant de la racine, au-dessus de tout. Un widget avec `modal = True` prend toute la saisie tant qu'il est monté : le
focus reste à l'intérieur, les clics à l'extérieur n'atteignent rien, et la table de touches propre à l'application
s'efface. Le retirer rend le focus.

<!-- test -->
```python
from navkit.application import Application
from navkit.events import KeyEvent
from navkit.widget import Widget
from navigator.testing import FakeTerminal, run_app


class Popup(Widget):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.modal = True
        self.can_focus = True

    def render(self, surface):
        surface.draw_box(0, 0, self.width, self.height, self.style, fill=" ")
        surface.draw_text(2, 1, "Esc closes", self.style)

    async def on_key(self, event):
        if event.matches("escape"):
            self.parent.remove(self)
        return True  # a modal keeps every key


class Screen(Widget):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.can_focus = True
        self.seen = []

    async def on_key(self, event):
        self.seen.append(event.name)
        if event.matches("f2"):
            popup = Popup()
            popup.pin_rect(5, 2, 20, 3)  # bound, or it would fill the screen
            self.application.overlay(popup)
        return True


screen = Screen()
app = Application(screen, terminal=FakeTerminal(40, 10))
screen.focus()
modals = []
run_app(app, [
    KeyEvent("f2"),
    lambda app: modals.append(app.modal),
    KeyEvent("a", "a"),          # goes to the popup, not to the screen
    KeyEvent("escape"),
    KeyEvent("b", "b"),          # back to the screen
])
assert isinstance(modals[0], Popup)
assert screen.seen == ["f2", "b"]
assert app.focused is screen and app.modal is None
```

Les boîtes de dialogue, les fenêtres et les menus reposent sur ce mécanisme ; `Dialog.execute()` de navml se
superpose et répond à sa fermeture ([Boîtes de dialogue et contrôles](09-dialogs-and-controls.md)). La géométrie d'une
boîte de dialogue doit être liée, pour la même raison que celle de la fenêtre surgissante ici.

## Le curseur

Le curseur du terminal n'est affiché que là où un widget du chemin du focus le demande.
[`cursor_position()`](../../reference/navkit/widget.md#widgetcursor_position) renvoie `(x, y)` dans les coordonnées
propres du widget, ou `None`. Sa forme est la propriété de style
[`caret`](../../reference/navkit/widget.md#widgetcaret).

<!-- test -->
```python
from navkit.application import Application
from navkit.events import KeyEvent
from navkit.reactive import reactive
from navkit.widget import Widget
from navigator.testing import FakeTerminal, run_app


class Line(Widget):
    text: str = reactive("")

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.can_focus = True

    def render(self, surface):
        surface.fill(0, 0, self.width, 1, " ", self.style)
        surface.draw_text(0, 0, self.text, self.style)

    def cursor_position(self):
        return (len(self.text), 0)

    async def on_key(self, event):
        if event.is_printable:
            self.text += event.char
            return True
        if event.matches("backspace"):
            self.text = self.text[:-1]
            return True
        return False


line = Line()
app = Application(line, terminal=FakeTerminal(20, 1))
line.focus()
run_app(app, [KeyEvent("h", "h"), KeyEvent("i", "i"), KeyEvent("x", "x"), KeyEvent("backspace")])
assert line.text == "hi"
assert line.cursor_position() == (2, 0)
```
