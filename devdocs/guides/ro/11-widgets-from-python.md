<!-- source: 5d5c54aadec6 -->
# Widgeturi din Python

Tot ce face marcajul se poate face în Python: marcajul doar generează Python. Această pagină construiește, modifică,
leagă și găsește widgeturi din cod, le dă focusul și le elimină, și încheie cu regulile care vă pot prinde.

## Construire

Fiecare [`Widget`](../../reference/navkit/widget.md#widget) primește geometria și `parent` ca argumente cu nume. O
componentă primește, în plus, fiecare proprietate pe care o declară:

```python
from navkit.widget import Widget
from navml.widgets import Button, Dialog, Field, Label

root = Widget(width=80, height=24)
panel = Widget(parent=root, x=0, y=1, width=40, height=20)   # added to root
dialog = Dialog(title="Connect", buttons="ok-cancel", modal_width=50, modal_height=9)
host = Field(parent=dialog, x=2, y=2, width=46, label_text="~H~ost", label_width=8)
ok = Button("~G~o", parent=dialog, x=2, y=5, width=11, height=2, default=True)
```

Fiecare copil pe care îl construiește marcajul unei componente există deja după constructor: `dialog.ok`,
`dialog.cancel`, `host.entry`.

## Adăugare și poziționare

`parent.add(child)` (sau `parent=` în constructor) atașează un widget. Adăugat la un widget care este deja pe ecran,
este așezat și montat imediat.

Un părinte `Widget` simplu își așază copiii în propria dimensiune, cu excepția cazului în care o latură este
**legată**. Ca să poziționați singur un copil, legați-l:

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

Copiii unei componente din marcaj (un `Dialog`, un `Window`) păstrează ce primesc: o componentă nu își așază niciodată
copiii.

## Un widget propriu, rulat fără ecran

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

- Fiecare handler `on_*` este `async def`; unul sincron este refuzat când se creează clasa.
- Un handler returnează True când a consumat evenimentul.
- Un atribut reactiv scris oriunde redesenează tot ce l-a citit.

## Modificarea proprietăților

Atribuiți un atribut reactiv și tot ce îl citește urmează. Două lucruri sunt refuzate sau ratate:

- **Atribuirea peste o legare activă ridică o excepție.** Mai întâi aplicați-i `unbind()`.
- **O colecție trebuie înlocuită, nu modificată pe loc**, ca să conteze drept schimbată: `w.items = [*w.items, "new"]`,
  niciodată `w.items.append("new")`.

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

`unbind()` numește atributul prin declarația lui (`Widget.width`, `Label.text`), nu printr-un șir.

O legare **cedantă** (yielding) este o valoare implicită pe care o atribuire simplă o înlocuiește în loc s-o refuze.
Etichetele traduse ale marcajului sunt legate așa, de aceea `dialog.ok.text = "~S~ave"` funcționează peste
`text: "O~K~"`:

```python
from navkit.i18n import tr
from navkit.reactive import bind
from navml.widgets import Label

caption = Label()
caption.text = bind(lambda _o: tr("~N~ame"), yielding=True)   # follows the language
caption.text = "~T~itle"                                    # allowed: replaces it
```

Aspectul unui widget se definește cu `inline_style` sau `merge_style()`; `style`-ul lui este calculat și nu poate fi
atribuit.

## Efectele aparțin lui `mounted()`

Un [`effect`](../../reference/navkit/reactive.md#effect) rulează o funcție acum și din nou ori de câte ori se schimbă
ce a citit. Eliminarea unui widget îi elimină efectele, așa că un widget care poate fi eliminat și pus la loc (orice
casetă de dialog, orice fereastră) le declară în [`mounted()`](../../reference/navkit/widget.md#widgetmounted), care
rulează la fiecare atașare. Eliberați tot ce se află în afara grafului reactiv (un temporizator, un proces) în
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

În afara unei bucle care rulează, apelați `settle()` din `navigator.testing` între o schimbare și citirea a ce a făcut
un efect.

## Găsirea widgeturilor

Nu există un limbaj de interogare; arborele este format din atribute simple.

```python
def find_all(widget, kind):
    """Every widget of class *kind* under *widget*."""
    for child in widget.children:
        if isinstance(child, kind):
            yield child
        yield from find_all(child, kind)
```

| Pentru a ajunge la | Folosiți |
|---|---|
| un copil din marcaj | `id`-ul lui ca atribut: `dialog.ok`, `field.entry` |
| arbore | `widget.children`, `widget.parent` |
| aplicație | `widget.application` (None până la atașare) |
| ce are tastatura | `app.focused` |
| caseta de dialog sau meniul de deasupra | `app.modal` |
| ferestre | `desktop.windows()`, `desktop.active_window` |
| controalele unei casete de dialog | `dialog.controls()` |

`Widget.name` este ce potrivește un selector `#name` dintr-o foaie de stil; nu este un id.

## Focus

[`focus()`](../../reference/navkit/widget.md#widgetfocus) dă tastatura unui widget și răspunde dacă a reușit: widgetul
trebuie să aibă `can_focus`, să fie vizibil, să nu fie dezactivat, să fie atașat și, dacă există o casetă de dialog
deasupra, să fie în interiorul ei. `app.focus_next()` și `app.focus_next(reverse=True)` sunt Tab și Shift+Tab.

**Mutați focusul în același apel care schimbă ce se afișează**, niciodată dintr-un efect, care rulează abia după
întregul lot de evenimente:

```python
from navkit.widget import Widget


class Pages(Widget):
    def show_page(self, page: Widget, first: Widget) -> None:
        for child in self.children:
            child.visible = child is page
        first.focus()            # here, in this call
```

O casetă de dialog sau o fereastră spune ce control primește primul tastatura cu `first_focus`, în marcaj sau ca
argument cu nume.

## Eliminare

`parent.remove(child)` demontează copilul și tot ce se află sub el, rulează `unmounting()`-ul lor, le elimină efectele
și renunță la focus dacă era în interior. Widgetul poate fi adăugat din nou mai târziu.

```python
from navkit.widget import Widget

root = Widget(width=80, height=24)
note = Widget(parent=root)
root.remove(note)
assert note.parent is None
root.add(note)                    # back again; mounted() runs again
```

## Închiderea ferestrelor și a casetelor de dialog

```python
async def finish(dialog, window) -> None:
    dialog.close("done")          # execute() answers "done"
    dialog.close()                # ... or None, a cancel
    window.request_close()        # as the close icon: asks first if must_ask()
    window.close()                # at once
```

Nu eliminați niciodată de mână o casetă de dialog sau o fereastră din părintele ei: `close()` răspunde și celui care o
așteaptă și activează fereastra următoare.

## Pornirea casetelor de dialog din handleri

Un handler care așteaptă o casetă de dialog îngheață programul: ține bucla care ar desena caseta de dialog și i-ar
livra tastele. Porniți lucrul cu `spawn` și reveniți:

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

`spawn` are nevoie de o aplicație care rulează; ridică o excepție pe un widget care nu este atașat la una.
