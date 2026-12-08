<!-- source: 5d5c54aadec6 -->
# Widgetek Pythonból

Mindaz, amit a jelölés megtesz, Pythonban is megtehető: a jelölés csak Pythont generál. Ez az oldal kódból hoz létre,
módosít, köt, keres meg, lát el fókusszal és távolít el widgeteket, végül összefoglalja azokat a szabályokat, amelyeken
könnyű elcsúszni.

## Létrehozás

Minden [`Widget`](../../reference/navkit/widget.md#widget) kulcsszavas argumentumként kapja a geometriáját és a
`parent` szülőt. A komponens ezenfelül minden általa deklarált tulajdonságot is átvesz:

```python
from navkit.widget import Widget
from navml.widgets import Button, Dialog, Field, Label

root = Widget(width=80, height=24)
panel = Widget(parent=root, x=0, y=1, width=40, height=20)   # added to root
dialog = Dialog(title="Connect", buttons="ok-cancel", modal_width=50, modal_height=9)
host = Field(parent=dialog, x=2, y=2, width=46, label_text="~H~ost", label_width=8)
ok = Button("~G~o", parent=dialog, x=2, y=5, width=11, height=2, default=True)
```

Minden gyermek, amelyet egy komponens jelölése felépít, a konstruktor után már megvan: `dialog.ok`, `dialog.cancel`,
`host.entry`.

## Hozzáadás és elhelyezés

A `parent.add(child)` (vagy a konstruktorban a `parent=`) csatolja a widgetet. Ha már képernyőn lévő widgethez adja
hozzá, azonnal elrendezésre és csatlakoztatásra kerül.

Egy egyszerű `Widget` szülő a saját méretére rendezi el a gyermekeit, hacsak egy oldaluk nincs **kötve**. Ha saját maga
akar elhelyezni egy gyermeket, kösse:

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

Egy jelölésből készült komponens (egy `Dialog`, egy `Window`) gyermekei megtartják, amit kapnak: a komponens sosem
rendezi el a gyermekeit.

## Saját widget, képernyő nélkül futtatva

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

- Minden `on_*` kezelő `async def`; a szinkron kezelőt az osztály létrehozásakor visszautasítja.
- A kezelő True értéket ad vissza, ha feldolgozta az eseményt.
- Egy reaktív attribútum írása, bárhol is történik, újrarajzol mindent, ami olvasta.

## Tulajdonságok módosítása

Adjon értéket egy reaktív attribútumnak, és minden, ami olvassa, követi. Két dolgot visszautasít vagy nem vesz észre:

- **Élő kötés fölé történő értékadás kivételt dob.** Előbb oldja fel az `unbind()` hívással.
- **Egy gyűjteményt le kell cserélni, nem módosítani**, hogy változásnak számítson: `w.items = [*w.items, "new"]`,
  sosem `w.items.append("new")`.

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

Az `unbind()` a deklarációjával nevezi meg az attribútumot (`Widget.width`, `Label.text`), nem karakterlánccal.

Az **engedékeny** (yielding) kötés olyan alapértelmezés, amelyet egy egyszerű értékadás visszautasítás helyett lecserél.
A jelölés lefordított feliratai így vannak kötve, ezért működik a `dialog.ok.text = "~S~ave"` a `text: "O~K~"` fölött:

```python
from navkit.i18n import tr
from navkit.reactive import bind
from navml.widgets import Label

caption = Label()
caption.text = bind(lambda _o: tr("~N~ame"), yielding=True)   # follows the language
caption.text = "~T~itle"                                    # allowed: replaces it
```

Egy widget megjelenését az `inline_style` vagy a `merge_style()` segítségével adja meg; a `style` tulajdonsága
számított érték, nem lehet neki értéket adni.

## Az effektek a `mounted()` metódusba valók

Az [`effect`](../../reference/navkit/reactive.md#effect) most lefuttat egy függvényt, majd újra, valahányszor megváltozik,
amit olvasott. Egy widget eltávolítása megszünteti az effektjeit, ezért az a widget, amelyet el lehet távolítani és
vissza lehet tenni (minden párbeszédablak, minden ablak), a
[`mounted()`](../../reference/navkit/widget.md#widgetmounted) metódusban deklarálja őket, amely minden csatoláskor
lefut. Ami a reaktív gráfon kívül esik (egy időzítő, egy folyamat), azt az
[`unmounting()`](../../reference/navkit/widget.md#widgetunmounting) metódusban engedje el.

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

Futó eseményhurkon kívül hívja meg a `navigator.testing` `settle()` függvényét egy változás és annak kiolvasása között,
hogy mit tett egy effekt.

## Widgetek megkeresése

Nincs lekérdezőnyelv; a fa egyszerű attribútumokból áll.

```python
def find_all(widget, kind):
    """Every widget of class *kind* under *widget*."""
    for child in widget.children:
        if isinstance(child, kind):
            yield child
        yield from find_all(child, kind)
```

| Mit ér el | Mivel |
|---|---|
| egy jelölésbeli gyermeket | az `id` azonosítóját attribútumként: `dialog.ok`, `field.entry` |
| a fát | `widget.children`, `widget.parent` |
| az alkalmazást | `widget.application` (csatolásig None) |
| azt, amelynél a billentyűzet van | `app.focused` |
| a legfelső párbeszédablakot vagy menüt | `app.modal` |
| az ablakokat | `desktop.windows()`, `desktop.active_window` |
| egy párbeszédablak vezérlőelemeit | `dialog.controls()` |

A `Widget.name` az, amire egy stíluslap `#name` szelektora illeszkedik; ez nem azonosító (id).

## Fókusz

A [`focus()`](../../reference/navkit/widget.md#widgetfocus) odaadja a widgetnek a billentyűzetet, és megmondja, sikerült-e:
a widgetnek `can_focus` tulajdonsággal kell rendelkeznie, láthatónak, nem letiltottnak és csatoltnak kell lennie, és ha
van legfelső párbeszédablak, annak belsejében kell lennie. Az `app.focus_next()` és az `app.focus_next(reverse=True)` a
Tab és a Shift+Tab.

**A fókuszt ugyanabban a hívásban mozgassa, amelyik megváltoztatja, mi látszik**, sosem egy effektből, amely csak az
események teljes kötege után fut le:

```python
from navkit.widget import Widget


class Pages(Widget):
    def show_page(self, page: Widget, first: Widget) -> None:
        for child in self.children:
            child.visible = child is page
        first.focus()            # here, in this call
```

Egy párbeszédablak vagy ablak a `first_focus` tulajdonsággal mondja meg, melyik vezérlőelem kapja elsőként a
billentyűzetet, jelölésben vagy kulcsszavas argumentumként.

## Eltávolítás

A `parent.remove(child)` leválasztja a gyermeket és mindent alatta, lefuttatja az `unmounting()` metódusukat,
megszünteti az effektjeiket, és elveszi a fókuszt, ha az bennük volt. A widget később újra hozzáadható.

```python
from navkit.widget import Widget

root = Widget(width=80, height=24)
note = Widget(parent=root)
root.remove(note)
assert note.parent is None
root.add(note)                    # back again; mounted() runs again
```

## Ablakok és párbeszédablakok bezárása

```python
async def finish(dialog, window) -> None:
    dialog.close("done")          # execute() answers "done"
    dialog.close()                # ... or None, a cancel
    window.request_close()        # as the close icon: asks first if must_ask()
    window.close()                # at once
```

Sose távolítson el kézzel egy párbeszédablakot vagy ablakot a szülőjéből: a `close()` ezenfelül válaszol annak, aki
bevárja, és aktiválja a következő ablakot.

## Párbeszédablakok indítása kezelőkből

Az a kezelő, amely bevár egy párbeszédablakot, lefagyasztja a programot: foglalja azt az eseményhurkot, amely a
párbeszédablakot kirajzolná és eljuttatná hozzá a billentyűket. Indítsa el a munkát a `spawn` segítségével, és térjen
vissza:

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

A `spawn` futó alkalmazást igényel; kivételt dob, ha a widget nincs ilyenhez csatolva.
