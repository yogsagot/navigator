<!-- source: 5d5c54aadec6 -->
# Les widgets depuis Python

Tout ce que fait le balisage peut se faire en Python : le balisage ne fait que générer du Python. Cette page
construit, modifie, lie, trouve, met au focus et retire des widgets dans le code, et termine par les règles qui piègent.

## Construire

Chaque [`Widget`](../../reference/navkit/widget.md#widget) prend sa géométrie et son `parent` en arguments nommés. Un
composant prend aussi chaque propriété qu'il déclare :

```python
from navkit.widget import Widget
from navml.widgets import Button, Dialog, Field, Label

root = Widget(width=80, height=24)
panel = Widget(parent=root, x=0, y=1, width=40, height=20)   # added to root
dialog = Dialog(title="Connect", buttons="ok-cancel", modal_width=50, modal_height=9)
host = Field(parent=dialog, x=2, y=2, width=46, label_text="~H~ost", label_width=8)
ok = Button("~G~o", parent=dialog, x=2, y=5, width=11, height=2, default=True)
```

Chaque enfant que construit le balisage d'un composant est déjà là après le constructeur : `dialog.ok`,
`dialog.cancel`, `host.entry`.

## Ajout et placement

`parent.add(child)` (ou `parent=` dans le constructeur) attache un widget. Ajouté à un widget déjà à l'écran, il est
disposé et monté aussitôt.

Un parent `Widget` ordinaire dispose ses enfants dans sa propre taille, sauf si un côté est **lié**. Pour placer
vous-même un enfant, liez-le :

```python
from navkit.widget import Widget

root = Widget(width=80, height=24)
status = Widget(parent=root)
status.pin_rect(0, 23, 80, 1)                 # this rectangle, kept
backdrop = Widget(parent=root)
backdrop.fill_parent()                        # the parent's whole area, following it
sidebar = Widget(parent=root)
sidebar.pin_edges(left=0, top=1, bottom=1)    # insets, as markup's anchors:
sidebar.width = 20
```

Les enfants d'un composant de balisage (un `Dialog`, une `Window`) gardent ce qu'on leur donne : un composant ne
dispose jamais ses enfants.

## Un widget à vous, exécuté sans écran

<!-- test -->
```python
from navkit.application import Application
from navkit.events import KeyEvent
from navkit.reactive import reactive
from navkit.screen import Surface
from navkit.widget import Widget
from navigator.testing import FakeTerminal, run_app


class Counter(Widget):
    count: int = reactive(0)

    def __init__(self, **kwargs) -> None:
        super().__init__(**kwargs)
        self.can_focus = True

    def render(self, surface: Surface) -> None:
        surface.draw_text(0, 0, f"Count: {self.count}", self.style, self.width)

    async def on_key(self, event: KeyEvent) -> bool:
        if event.key == "+":
            self.count += 1          # a reactive write: the widget repaints
            return True
        return False                 # not ours: let it go on


root = Widget()
counter = Counter(parent=root)
counter.pin_rect(2, 1, 20, 1)
terminal = FakeTerminal(40, 5)
app = Application(root, terminal=terminal)

run_app(app, [
    lambda app: counter.focus(),
    KeyEvent(key="+", char="+"),
    KeyEvent(key="+", char="+"),
])
assert counter.count == 2
assert "Count: 0" in terminal.frames[0]
```

- Chaque gestionnaire `on_*` est `async def` ; un gestionnaire synchrone est refusé à la création de la classe.
- Un gestionnaire renvoie True quand il a consommé l'événement.
- Un attribut réactif écrit n'importe où redessine tout ce qui l'a lu.

## Modifier des propriétés

Affectez un attribut réactif et tout ce qui le lit suit. Deux choses sont refusées ou passent inaperçues :

- **Affecter par-dessus une liaison active lève une exception.** Faites d'abord `unbind()`.
- **Une collection doit être remplacée, pas modifiée sur place**, pour compter comme changée :
  `w.items = [*w.items, "new"]`, jamais `w.items.append("new")`.

<!-- test -->
```python
from navkit.reactive import ReactiveError, bind, is_bound, unbind
from navkit.widget import Widget

root = Widget(width=80, height=24)
side = Widget(parent=root)
side.width = bind(lambda w: w.parent.width // 2)     # what markup's `width: parent.width // 2` is
assert side.width == 40
root.width = 100
assert side.width == 50

try:
    side.width = 10
except ReactiveError:
    pass                                             # bound: refused
else:
    raise AssertionError("assigning over a binding should raise")

unbind(side, Widget.width)                           # keep 50, follow nothing
side.width = 10
assert side.width == 10 and not is_bound(side, Widget.width)
```

`unbind()` désigne l'attribut par sa déclaration (`Widget.width`, `Label.text`), pas par une chaîne.

Une liaison **cédante** est une valeur par défaut qu'une simple affectation remplace au lieu d'être refusée. Les
légendes traduites du balisage sont liées ainsi, et c'est pourquoi `dialog.ok.text = "~S~ave"` fonctionne par-dessus
`text: "O~K~"` :

```python
from navkit.i18n import tr
from navkit.reactive import bind
from navml.widgets import Label

caption = Label()
caption.text = bind(lambda _o: tr("~N~ame"), yielding=True)   # follows the language
caption.text = "~T~itle"                                    # allowed: replaces it
```

L'apparence d'un widget s'écrit avec `inline_style` ou `merge_style()` ; son `style` est calculé et ne peut pas être
affecté.

## Les effets vont dans `mounted()`

Un [`effect`](../../reference/navkit/reactive.md#effect) exécute une fonction tout de suite, puis de nouveau chaque
fois que ce qu'elle a lu change. Retirer un widget supprime ses effets ; un widget qui peut être retiré puis remis
(toute boîte de dialogue, toute fenêtre) les déclare donc dans
[`mounted()`](../../reference/navkit/widget.md#widgetmounted), qui s'exécute à chaque attachement. Libérez ce qui est
hors du graphe réactif (un minuteur, un processus) dans
[`unmounting()`](../../reference/navkit/widget.md#widgetunmounting).

<!-- test -->
```python
from navkit.application import Application
from navkit.reactive import effect, reactive
from navkit.widget import Widget
from navigator.testing import FakeTerminal, settle


class Watcher(Widget):
    ticks: int = reactive(0)

    def mounted(self) -> None:
        super().mounted()
        self.seen = []
        effect(self, lambda w: w.seen.append(w.ticks))


root = Widget()
app = Application(root, terminal=FakeTerminal(40, 5))
watcher = Watcher(parent=root)        # mounted: the effect runs once
watcher.ticks = 1
settle()                              # what the loop does between events
assert watcher.seen == [0, 1]

root.remove(watcher)                  # its effects are disposed
watcher.ticks = 2
settle()
assert watcher.seen == [0, 1] and not watcher.is_mounted
```

Hors d'une boucle en marche, appelez `settle()` de `navigator.testing` entre un changement et la lecture de ce qu'un
effet a fait.

## Trouver des widgets

Il n'y a pas de langage de requête ; l'arbre est fait de simples attributs.

```python
def find_all(widget, kind):
    """Every widget of class *kind* under *widget*."""
    for child in widget.children:
        if isinstance(child, kind):
            yield child
        yield from find_all(child, kind)
```

| Pour atteindre | Utilisez |
|---|---|
| un enfant du balisage | son `id` comme attribut : `dialog.ok`, `field.entry` |
| l'arbre | `widget.children`, `widget.parent` |
| l'application | `widget.application` (None tant qu'il n'est pas attaché) |
| ce qui a le clavier | `app.focused` |
| la boîte de dialogue ou le menu au-dessus | `app.modal` |
| les fenêtres | `desktop.windows()`, `desktop.active_window` |
| les contrôles d'une boîte de dialogue | `dialog.controls()` |

`Widget.name` est ce à quoi correspond un sélecteur `#name` dans une feuille de style ; ce n'est pas un id.

## Focus

[`focus()`](../../reference/navkit/widget.md#widgetfocus) donne le clavier à un widget et répond s'il a pu le
prendre : il doit avoir `can_focus`, être visible, non désactivé, attaché, et se trouver dans la boîte de dialogue
au-dessus s'il y en a une. `app.focus_next()` et `app.focus_next(reverse=True)` sont Tab et Shift+Tab.

**Déplacez le focus dans le même appel que celui qui change ce qui est affiché**, jamais depuis un effet, qui ne
s'exécute qu'après tout le lot d'événements :

```python
from navkit.widget import Widget


class Pages(Widget):
    def show_page(self, page: Widget, first: Widget) -> None:
        for child in self.children:
            child.visible = child is page
        first.focus()            # here, in this call
```

Une boîte de dialogue ou une fenêtre dit quel contrôle reçoit le clavier en premier avec `first_focus`, dans le
balisage ou en argument nommé.

## Retirer

`parent.remove(child)` démonte l'enfant et tout ce qui est sous lui, exécute leurs `unmounting()`, supprime leurs
effets et abandonne le focus s'il était à l'intérieur. Le widget peut être ajouté de nouveau plus tard.

```python
from navkit.widget import Widget

root = Widget(width=80, height=24)
note = Widget(parent=root)
root.remove(note)
assert note.parent is None
root.add(note)                    # back again; mounted() runs again
```

## Fermer fenêtres et boîtes de dialogue

```python
async def finish(dialog, window) -> None:
    dialog.close("done")          # execute() answers "done"
    dialog.close()                # ... or None, a cancel
    window.request_close()        # as the close icon: asks first if must_ask()
    window.close()                # at once
```

Ne retirez jamais à la main une boîte de dialogue ou une fenêtre de son parent : `close()` répond aussi à qui
l'attend et active la fenêtre suivante.

## Lancer des boîtes de dialogue depuis des gestionnaires

Un gestionnaire qui attend une boîte de dialogue fige le programme : il retient la boucle qui dessinerait la boîte de
dialogue et lui livrerait ses touches. Lancez le travail avec `spawn` et rendez la main :

```python
from navkit.events import KeyEvent
from navkit.widget import Widget
from navml.widgets import Dialog


class Panel(Widget):
    async def on_key(self, event: KeyEvent) -> bool:
        if event.key == "f8":
            self.spawn(self.erase())    # started; the handler returns at once
            return True
        return False

    async def erase(self) -> None:
        answer = await Dialog(title="Erase", prompt="Erase it?", buttons="yes-no").execute(self.application)
        if answer is True:
            ...
```

`spawn` a besoin d'une application en marche ; il lève une exception sur un widget qui n'y est pas attaché.
