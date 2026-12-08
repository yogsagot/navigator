<!-- source: 6222934c4d1d -->
# Valeurs réactives

Un attribut réactif ressemble à un attribut ordinaire, mais il se souvient de qui l'a lu. Modifiez-le, et tout ce
qui en dérive devient périmé ; les widgets qui l'ont dessiné se redessinent. Tout cela se trouve dans
[`navkit.reactive`](../../reference/navkit/reactive.md).

| Déclaration | Ce que c'est |
|---|---|
| [`reactive(default)`](../../reference/navkit/reactive.md#reactive) | une source : une valeur que vous assignez |
| [`computed`](../../reference/navkit/reactive.md#computed) | une valeur dérivée d'autres, recalculée quand on la lit après qu'elles ont changé |
| [`bind(expression)`](../../reference/navkit/reactive.md#bind) | un attribut réactif d'*une seule instance* qui suit une expression |
| [`effect(obj, function)`](../../reference/navkit/reactive.md#effect) | un effet de bord réexécuté après le changement de ses entrées |

## `reactive` et `computed`

<!-- test -->
```python
from navkit.reactive import computed, reactive


class Selection:
    names: tuple[str, ...] = reactive(())
    cursor: int = reactive(0)

    @computed
    def current(self) -> str | None:
        return self.names[self.cursor] if self.names else None


selection = Selection()
selection.names = ("a.txt", "b.txt")
selection.cursor = 1
assert selection.current == "b.txt"  # recomputed on read, once
```

N'importe quel objet doté d'un `__dict__` peut en porter ; sur un [`Widget`](../../reference/navkit/widget.md#widget),
le changement de n'importe quel attribut réactif demande un redessin. Donnez une valeur par défaut mutable avec
`factory=` : `entries: list = reactive(factory=list)`.

**Une écriture est vérifiée par rapport à l'annotation.** `count: int = reactive(0)` refuse une `str` avec
[`ReactiveTypeError`](../../reference/navkit/reactive.md#reactivetypeerror) (une `TypeError`). Annotez avec `Any`, ou
n'annotez pas du tout, pour sauter la vérification.

## Les collections doivent être remplacées

Un changement est remarqué quand l'attribut reçoit une valeur *différente*. Modifier une liste sur place puis la
réassigner ne change rien.

```python
panel.entries.append(entry)               # nobody is told
panel.entries = panel.entries             # still nobody: the same object

panel.entries = [*panel.entries, entry]   # a new list: noticed
widget.classes = widget.classes | {"hot"} # frozensets the same way (or add_class())
```

## Une valeur calculée ne peut pas écrire

Une valeur calculée est pure : elle peut être réexécutée à tout moment, même au milieu d'un dessin. Assigner un
attribut réactif depuis l'une d'elles lève [`ReactiveError`](../../reference/navkit/reactive.md#reactiveerror). Utilisez un effet pour
cela.

```python
class Panel(Widget):
    @computed
    def total(self):
        self.status = "counting"  # ReactiveError: Panel.total is computed and may not assign Panel.status
        return sum(entry.size for entry in self.entries)
```

## Liaisons

`obj.attr = bind(lambda obj: ...)` fait suivre une expression à l'attribut d'une seule instance. L'expression reçoit
l'objet qui possède l'attribut ; elle s'exécute paresseusement et ne se réexécute que lorsque quelque chose qu'elle a
lu a changé. C'est ce en quoi se compilent les expressions de propriété du balisage.

<!-- test -->
```python
from navkit.reactive import ReactiveError, bind, is_bound, reactive, unbind
from navkit.widget import Widget

parent = Widget(width=80, height=25)
child = parent.add(Widget())
child.width = bind(lambda w: w.parent.width // 2)
assert child.width == 40
parent.width = 100
assert child.width == 50

try:
    child.width = 10  # assigning over a live binding raises
except ReactiveError:
    pass

unbind(child, Widget.width)  # keeps the last value; now assignable again
child.width = 10
assert not is_bound(child, Widget.width)
```

- **Assigner une valeur par-dessus une liaison active lève une exception.** Appelez d'abord `unbind()`, ou assignez
  un autre `bind()` pour la remplacer.
- [`unbind()`](../../reference/navkit/reactive.md#unbind), [`is_bound()`](../../reference/navkit/reactive.md#is_bound)
  et [`peek()`](../../reference/navkit/reactive.md#peek) désignent l'attribut par son attribut de classe
  (`Widget.width`), pas par une chaîne.
- `bind()` sur un attribut qui n'est pas réactif est simplement stocké : rien ne suit. Sa repr,
  `<unassigned binding ...>`, le trahit.
- Une propriété de widget que le widget fait lui-même évoluer en naviguant, comme le `path` d'un panneau, ne peut
  pas être liée : elle est assignée à mesure que l'utilisateur se déplace. Donnez-lui plutôt une valeur de départ.

## Effets

Un effet s'exécute une fois tout de suite (c'est ainsi qu'il apprend ce qu'il lit), puis de nouveau après le
changement de l'une de ces valeurs. Il s'exécute **après le lot d'événements, avant le dessin**, jamais au milieu
d'un gestionnaire. Il peut assigner, lire le disque via un thread, ou faire n'importe quoi d'autre.

<!-- test -->
```python
from navkit.application import Application
from navkit.events import KeyEvent
from navkit.reactive import effect, reactive
from navkit.widget import Widget
from navigator.testing import FakeTerminal, run_app


class Viewer(Widget):
    path: str = reactive("")
    title: str = reactive("")

    def mounted(self):
        # In mounted(), not __init__: remove() disposes a widget's effects.
        effect(self, Viewer._retitle)

    def _retitle(self):
        self.title = f"View: {self.path or 'nothing'}"

    async def on_key(self, event):
        self.path = "/etc/hosts"
        return True


viewer = Viewer()
run_app(Application(viewer, terminal=FakeTerminal()), [KeyEvent("enter")])
assert viewer.title == "View: /etc/hosts"
```

**Les effets ont leur place dans `mounted()`** pour tout widget qui peut être retiré puis remis :
[`remove()`](../../reference/navkit/widget.md#widgetremove) supprime les effets de tout le sous-arbre, et un widget
remis en place est monté de nouveau. `effect()` renvoie un handle dont la méthode `dispose()` l'arrête plus tôt.

Utilisez [`peek(obj, Class.attr)`](../../reference/navkit/reactive.md#peek) pour lire une valeur dans un effet sans
en dépendre, typiquement l'attribut que l'effet s'apprête à assigner.

## Tester sans application

Quand aucune boucle ne tourne, rien ne vide les effets en file d'attente. Un test qui modifie directement un modèle
appelle [`settle()`](../../reference/navigator/testing.md#settle) avant de vérifier.

<!-- test -->
```python
from navkit.reactive import effect, reactive
from navigator.testing import settle


class Model:
    query: str = reactive("")


model = Model()
searches = []
effect(model, lambda m: searches.append(m.query))
model.query = "*.py"
assert searches == [""]  # queued, not run
settle()
assert searches == ["", "*.py"]
```
