<!-- source: 80b88576cd08 -->
# Widgety

[`Widget`](../../reference/navkit/widget.md#widget) je obdĺžnik v strome. Vykresľuje vlastné bunky, môže prevziať
klávesnicu a dostáva udalosti myši, ktoré mieria naň. Všetko na obrazovke, od rámčeka riadku panela po celú
pracovnú plochu, je widget.

## Geometria

`x`, `y`, `width` a `height` sú reaktívne a **relatívne k rodičovi**. Koreň leží v počiatku obrazovky.

```python
from navkit.widget import Widget

box = Widget(x=2, y=1, width=30, height=8, name="box")
```

Aplikácia pri každej zmene veľkosti zavolá na koreni [`layout(width, height)`](../../reference/navkit/widget.md#widgetlayout).
Predvolene widget zaberie celú plochu a odovzdá ju svojim potomkom, pričom vynechá každú stranu, ktorá má väzbu.
Preto **widget umiestnený z Pythonu svoje strany naväzuje**, namiesto toho, aby ich priraďoval, inak ho prvé
rozloženie urobí rovnako veľkým ako jeho rodič:

```python
from navkit.reactive import bind

popup.pin_rect(10, 3, 40, 12)            # fixed rectangle
overlay.fill_parent()                    # follows the parent's size
status.height = bind(lambda w: 1)        # a size of its own ...
status.pin_edges(left=0, right=0, bottom=0)  # ... and insets from the parent's edges
```

[`pin_rect()`](../../reference/navkit/widget.md#widgetpin_rect),
[`fill_parent()`](../../reference/navkit/widget.md#widgetfill_parent) a
[`pin_edges()`](../../reference/navkit/widget.md#widgetpin_edges) sú skratky pre [väzby](04-reactive.md); akýkoľvek
iný tvar je vlastné `bind()`:

```python
sidebar.width = bind(lambda w: w.parent.width // 3)
```

V značkovaní sa geometria píše ako vlastnosti a `anchors:` a celá je naviazaná.

## Vykresľovanie

[`render(surface)`](../../reference/navkit/widget.md#widgetrender) vykreslí widget, ale nie jeho potomkov.
[`Surface`](../../reference/navkit/screen.md#surface) pokrýva presne widget, takže kreslite od `0, 0`; nič mimo neho
nie je dosiahnuteľné.

```python
from navkit.screen import DOUBLE_BOX


class Frame(Widget):
    parts = ("title",)

    def render(self, surface):
        surface.draw_box(0, 0, self.width, self.height, self.style, charset=DOUBLE_BOX, fill=" ")
        caption = " Files "
        surface.draw_text((self.width - len(caption)) // 2, 0, caption, self.part_style("title"))
```

- [`fill(x, y, w, h, char, style)`](../../reference/navkit/screen.md#surfacefill) vyplní obdĺžnik.
- [`draw_text(x, y, text, style, max_width)`](../../reference/navkit/screen.md#surfacedraw_text) vykreslí jeden
  reťazec a vráti počet použitých buniek.
- [`draw_runs(x, y, runs, max_width)`](../../reference/navkit/screen.md#surfacedraw_runs) vykreslí jeden reťazec vo
  viacerých štýloch, zadaný ako dvojice `(text, style)`.
- [`draw_box(x, y, w, h, style, charset=, fill=)`](../../reference/navkit/screen.md#surfacedraw_box) nakreslí rámček.

**Text vykresľujte pomocou `draw_text`/`draw_runs`, nikdy po jednej bunke.** Tieto metódy rozložia hebrejčinu
a arabčinu, široké znaky a kombinujúce znaky a na obrazovke sprava doľava zrkadlia. Popis so zvýrazneným písmenom
je jedno volanie `draw_runs`:

```python
surface.draw_runs(1, 0, [("~", normal), ("C", hot), ("opy", normal)])
```

Farby pochádzajú zo šablóny štýlov: `self.style` pre widget, `self.part_style("row", selected=True)` pre pomenovanú
časť, ktorú widget kreslí (pozrite [Šablóny štýlov](06-stylesheets.md)).
[`render_after()`](../../reference/navkit/widget.md#widgetrender_after) kreslí cez potomkov, pre dekoráciu, ktorá
musí byť navrchu.

## Strom

[`add(child)`](../../reference/navkit/widget.md#widgetadd) pripojí potomka na koniec a vráti ho; posledný potomok je
navrchu. [`remove(child)`](../../reference/navkit/widget.md#widgetremove) ho odpojí aj so všetkým pod ním. `parent`
a `children` sú presne to, čo hovoria.

```python
window = desktop.add(Window())
desktop.raise_child(window)   # reorder; never remove and re-add to raise
desktop.remove(window)
```

Potomkovi možno rodiča zadať aj v konštruktore: `Label(parent=dialog)`.

## Životný cyklus: `mounted()` a `unmounting()`

Widget je *pripojený*, kým je v strome aplikácie
([`is_mounted`](../../reference/navkit/widget.md#widgetis_mounted)).
[`mounted()`](../../reference/navkit/widget.md#widgetmounted) sa zavolá, keď sa pripojí (najprv rodičia);
[`unmounting()`](../../reference/navkit/widget.md#widgetunmounting) tesne predtým, ako odíde (najprv potomkovia). Obe
sú obyčajné synchrónne metódy.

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

Efekty sa tiež vytvárajú v `mounted()`; `remove()` ich zlikviduje (pozrite [Reaktívne hodnoty](04-reactive.md)).

## Fokus

Klávesy idú do [`Application.focused`](../../reference/navkit/application.md#applicationfocused). Widget, ktorý ich
chce, nastaví `can_focus = True` a klávesnicu si vezme metódou [`focus()`](../../reference/navkit/widget.md#widgetfocus).
[`focus_next()`](../../reference/navkit/app/focus.md#focusfocus_next) sa posunie v poradí tabulátora (viditeľné
widgety, ktoré môžu dostať fokus, v poradí stromu).

Kláves ide najprv widgetu s fokusom, potom postupne každému jeho predkovi, kým niektorá obsluha nevráti `True`.
Keď nič nemá fokus, dostane sa len ku koreňu.

```python
field = dialog.add(InputLine())
field.can_focus = True        # InputLine already does this
field.focus()                 # False if it cannot take focus now
assert field.focused          # computed; also the :focused state in a stylesheet
```

`can_focus` nastavte v `__init__` alebo v značkovaní, nikdy ako obyčajný atribút triedy: ten by zakryl reaktívny.

## Klávesy a myš

`on_key` dostane [`KeyEvent`](../../reference/navkit/events.md#keyevent): `name` je celý kláves (`"ctrl+shift+f6"`),
`matches()` porovnáva so špecifikáciami, `char` je napísaný text, `is_printable` hovorí, či ho vložiť.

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

`on_mouse_click` dostane [`MouseClickEvent`](../../reference/navkit/events.md#mouseclickevent) vo **vlastných
súradniciach widgetu**. Je to každé hlásenie myši vrátane pohybov a kolieska, preto kontrolujte `action` a `button`.
Dvojklik príde ako `DoubleClickEvent` (`on_double_click`) po svojom stlačení; vloženie textu ako `PasteEvent`
(`on_paste`), ponúknutý ceste fokusu rovnako ako kláves.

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

Klávesy naviazané na príkazy sú lepší nástroj ako dlhé `on_key`; pozrite
[Udalosti, príkazy a klávesy](05-events-commands-keys.md).

## Modálne widgety a prekrytia

[`Application.overlay(widget)`](../../reference/navkit/app/focus.md#focusoverlay) pridá widget ako posledného potomka
koreňa, nad všetko ostatné. Widget s `modal = True` berie všetok vstup, kým je pripojený: fokus zostáva v ňom,
kliknutia mimo neho nič nedosiahnu a vlastná tabuľka klávesov aplikácie ustúpi. Jeho odstránením sa fokus vráti.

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

Dialógové okná, okná a ponuky sú postavené na tomto; `Dialog.execute()` z navml sa sám prekryje a odpovie, keď sa
zatvorí ([Dialógové okná a ovládacie prvky](09-dialogs-and-controls.md)). Geometria dialógového okna musí byť
naviazaná z rovnakého dôvodu ako geometria vyskakovacieho okna tu.

## Kurzor

Kurzor terminálu sa zobrazí iba tam, kde oň požiada widget na ceste fokusu.
[`cursor_position()`](../../reference/navkit/widget.md#widgetcursor_position) vráti `(x, y)` vo vlastných
súradniciach widgetu alebo `None`. Jeho tvar určuje vlastnosť štýlu [`caret`](../../reference/navkit/widget.md#widgetcaret).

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
