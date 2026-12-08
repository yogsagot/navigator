<!-- source: 80b88576cd08 -->
# Widgety

[`Widget`](../../reference/navkit/widget.md#widget) je obdélník ve stromu. Vykresluje vlastní buňky, může převzít
klávesnici a dostává události myši, které míří na něj. Widgetem je všechno na obrazovce, od rámečku řádku panelu
po celou plochu.

## Geometrie

`x`, `y`, `width` a `height` jsou reaktivní a **relativní vůči rodiči**. Kořen leží v počátku obrazovky.

```python
from navkit.widget import Widget

box = Widget(x=2, y=1, width=30, height=8, name="box")
```

Aplikace při každé změně velikosti zavolá na kořeni [`layout(width, height)`](../../reference/navkit/widget.md#widgetlayout).
Ve výchozím stavu widget zabere celou plochu a předá ji svým potomkům, přičemž vynechá každou stranu, která nese
vazbu. Proto **widget umístěný z Pythonu své strany navazuje**, místo aby je přiřazoval, jinak by ho první
rozvržení udělalo stejně velkým jako rodiče:

```python
from navkit.reactive import bind

popup.pin_rect(10, 3, 40, 12)            # fixed rectangle
overlay.fill_parent()                    # follows the parent's size
status.height = bind(lambda w: 1)        # a size of its own ...
status.pin_edges(left=0, right=0, bottom=0)  # ... and insets from the parent's edges
```

[`pin_rect()`](../../reference/navkit/widget.md#widgetpin_rect),
[`fill_parent()`](../../reference/navkit/widget.md#widgetfill_parent) a
[`pin_edges()`](../../reference/navkit/widget.md#widgetpin_edges) jsou zkratky pro [vazby](04-reactive.md); jakýkoli
jiný tvar je vaše vlastní `bind()`:

```python
sidebar.width = bind(lambda w: w.parent.width // 3)
```

Ve značkování se geometrie píše jako vlastnosti a `anchors:` a celá je navázaná.

## Vykreslování

[`render(surface)`](../../reference/navkit/widget.md#widgetrender) vykreslí widget, ale ne jeho potomky.
[`Surface`](../../reference/navkit/screen.md#surface) pokrývá přesně widget, takže kreslete od `0, 0`; nic mimo něj
nelze zasáhnout.

```python
from navkit.screen import DOUBLE_BOX


class Frame(Widget):
    parts = ("title",)

    def render(self, surface):
        surface.draw_box(0, 0, self.width, self.height, self.style, charset=DOUBLE_BOX, fill=" ")
        caption = " Files "
        surface.draw_text((self.width - len(caption)) // 2, 0, caption, self.part_style("title"))
```

- [`fill(x, y, w, h, char, style)`](../../reference/navkit/screen.md#surfacefill) vyplní obdélník.
- [`draw_text(x, y, text, style, max_width)`](../../reference/navkit/screen.md#surfacedraw_text) vykreslí jeden
  řetězec a vrátí počet použitých buněk.
- [`draw_runs(x, y, runs, max_width)`](../../reference/navkit/screen.md#surfacedraw_runs) vykreslí jeden řetězec v
  několika stylech, zadaných jako dvojice `(text, style)`.
- [`draw_box(x, y, w, h, style, charset=, fill=)`](../../reference/navkit/screen.md#surfacedraw_box) nakreslí rámeček.

**Text vykreslujte pomocí `draw_text`/`draw_runs`, nikdy po jednotlivých buňkách.** Ty rozvrhnou hebrejštinu a
arabštinu, široké znaky a kombinující znaménka a na obrazovce zprava doleva text zrcadlí. Popisek se zvýrazněným
písmenem je jedno volání `draw_runs`:

```python
surface.draw_runs(1, 0, [("~", normal), ("C", hot), ("opy", normal)])
```

Barvy pocházejí ze šablony stylů: `self.style` pro widget, `self.part_style("row", selected=True)` pro pojmenovanou
část, kterou widget vykresluje (viz [Šablony stylů](06-stylesheets.md)).
[`render_after()`](../../reference/navkit/widget.md#widgetrender_after) kreslí přes potomky, pro ozdoby, které musí
ležet navrchu.

## Strom

[`add(child)`](../../reference/navkit/widget.md#widgetadd) připojí potomka na konec a vrátí ho; poslední potomek je
navrchu. [`remove(child)`](../../reference/navkit/widget.md#widgetremove) odpojí jeho i vše pod ním. `parent` a
`children` jsou to, co říkají jejich jména.

```python
window = desktop.add(Window())
desktop.raise_child(window)   # reorder; never remove and re-add to raise
desktop.remove(window)
```

Potomkovi lze rodiče předat i v konstruktoru: `Label(parent=dialog)`.

## Životní cyklus: `mounted()` a `unmounting()`

Widget je *připojený*, dokud je ve stromu aplikace
([`is_mounted`](../../reference/navkit/widget.md#widgetis_mounted)).
[`mounted()`](../../reference/navkit/widget.md#widgetmounted) se zavolá, jakmile se připojí (nejprve rodiče);
[`unmounting()`](../../reference/navkit/widget.md#widgetunmounting) těsně předtím, než odejde (nejprve potomci). Obě
jsou obyčejné synchronní metody.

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

Efekty se vytvářejí také v `mounted()`; `remove()` je zruší (viz [Reaktivní hodnoty](04-reactive.md)).

## Fokus

Klávesy jdou do [`Application.focused`](../../reference/navkit/application.md#applicationfocused). Widget, který je
chce, nastaví `can_focus = True` a klávesnici převezme metodou [`focus()`](../../reference/navkit/widget.md#widgetfocus).
[`focus_next()`](../../reference/navkit/app/focus.md#focusfocus_next) se posouvá v pořadí tabulátoru (viditelné
widgety schopné přijmout fokus, v pořadí stromu).

Klávesa jde nejprve widgetu s fokusem, pak postupně každému z jeho předků, dokud některá obsluha nevrátí `True`.
Když nemá fokus nic, dostane ji jen kořen.

```python
field = dialog.add(InputLine())
field.can_focus = True        # InputLine already does this
field.focus()                 # False if it cannot take focus now
assert field.focused          # computed; also the :focused state in a stylesheet
```

`can_focus` nastavujte v `__init__` nebo ve značkování, nikdy jako obyčejný atribut třídy: ten by zastínil reaktivní
atribut.

## Klávesy a myš

`on_key` dostane [`KeyEvent`](../../reference/navkit/events.md#keyevent): `name` je celá klávesa (`"ctrl+shift+f6"`),
`matches()` porovnává se specifikacemi, `char` je napsaný text, `is_printable` říká, zda ho vložit.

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

`on_mouse_click` dostane [`MouseClickEvent`](../../reference/navkit/events.md#mouseclickevent) ve **vlastních
souřadnicích widgetu**. Je to každé hlášení myši, včetně pohybů a kolečka, proto kontrolujte `action` a `button`.
Dvojklik přijde jako `DoubleClickEvent` (`on_double_click`) po svém stisku; vložení jako `PasteEvent`
(`on_paste`), nabízené po cestě fokusu stejně jako klávesa.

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

Klávesy navázané na příkazy jsou lepší nástroj než dlouhé `on_key`; viz
[Události, příkazy a klávesy](05-events-commands-keys.md).

## Modální widgety a překryvy

[`Application.overlay(widget)`](../../reference/navkit/app/focus.md#focusoverlay) přidá widget jako posledního potomka
kořene, nad vše ostatní. Widget s `modal = True` bere, dokud je připojený, veškerý vstup: fokus zůstává v něm, kliknutí
mimo něj nikam nedorazí a vlastní tabulka kláves aplikace ustoupí stranou. Jeho odebrání vrátí fokus zpět.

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

Na tom jsou postavena dialogová okna, okna i nabídky; `Dialog.execute()` z navml se sám překryje a odpoví, když se
zavře ([Dialogová okna a ovládací prvky](09-dialogs-and-controls.md)). Geometrie dialogového okna musí být navázaná
ze stejného důvodu jako u zdejšího vyskakovacího okna.

## Kurzor

Kurzor terminálu se zobrazí jen tam, kde si o něj řekne widget na cestě fokusu.
[`cursor_position()`](../../reference/navkit/widget.md#widgetcursor_position) vrací `(x, y)` ve vlastních
souřadnicích widgetu, nebo `None`. Jeho tvar určuje vlastnost stylu [`caret`](../../reference/navkit/widget.md#widgetcaret).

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
