<!-- source: 80b88576cd08 -->
# Vidinad

[`Widget`](../../reference/navkit/widget.md#widget) on ristkülik puus. See joonistab oma lahtrid ise, võib võtta
klaviatuuri ja saab endale suunatud hiiresündmused. Kõik ekraanil, paneelirea raamist kuni terve töölauani, on
vidin.

## Geomeetria

`x`, `y`, `width` ja `height` on reaktiivsed ja **suhtelised vanema suhtes**. Juur asub ekraani alguspunktis.

```python
from navkit.widget import Widget

box = Widget(x=2, y=1, width=30, height=8, name="box")
```

Rakendus kutsub juurel iga suuruse muutuse korral välja [`layout(width, height)`](../../reference/navkit/widget.md#widgetlayout).
Vaikimisi võtab vidin kogu ala ja annab selle oma lastele, jättes vahele iga külje, millel on sidumine. Seega
**Pythonist paigutatud vidin seob oma küljed**, selle asemel et neid omistada, muidu teeb esimene paigutus selle
vanemaga sama suureks:

```python
from navkit.reactive import bind

popup.pin_rect(10, 3, 40, 12)            # fixed rectangle
overlay.fill_parent()                    # follows the parent's size
status.height = bind(lambda w: 1)        # a size of its own ...
status.pin_edges(left=0, right=0, bottom=0)  # ... and insets from the parent's edges
```

[`pin_rect()`](../../reference/navkit/widget.md#widgetpin_rect),
[`fill_parent()`](../../reference/navkit/widget.md#widgetfill_parent) ja
[`pin_edges()`](../../reference/navkit/widget.md#widgetpin_edges) on lühivormid [sidumiste](04-reactive.md) jaoks;
iga muu kuju on teie enda `bind()`:

```python
sidebar.width = bind(lambda w: w.parent.width // 3)
```

Märgistuses kirjutatakse geomeetria omaduste ja `anchors:`-ina ning see kõik on seotud.

## Joonistamine

[`render(surface)`](../../reference/navkit/widget.md#widgetrender) joonistab vidina, kuid mitte selle lapsi.
[`Surface`](../../reference/navkit/screen.md#surface) katab täpselt vidina, nii et joonistage alates `0, 0`-st;
väljaspool olevale ei pääse ligi.

```python
from navkit.screen import DOUBLE_BOX


class Frame(Widget):
    parts = ("title",)

    def render(self, surface):
        surface.draw_box(0, 0, self.width, self.height, self.style, charset=DOUBLE_BOX, fill=" ")
        caption = " Files "
        surface.draw_text((self.width - len(caption)) // 2, 0, caption, self.part_style("title"))
```

- [`fill(x, y, w, h, char, style)`](../../reference/navkit/screen.md#surfacefill) täidab ristküliku.
- [`draw_text(x, y, text, style, max_width)`](../../reference/navkit/screen.md#surfacedraw_text) joonistab ühe
  stringi ja tagastab kasutatud lahtrite arvu.
- [`draw_runs(x, y, runs, max_width)`](../../reference/navkit/screen.md#surfacedraw_runs) joonistab ühe stringi mitmes
  stiilis, mis on antud `(text, style)`-paaridena.
- [`draw_box(x, y, w, h, style, charset=, fill=)`](../../reference/navkit/screen.md#surfacedraw_box) joonistab raami.

**Joonistage teksti `draw_text`/`draw_runs`-iga, mitte kunagi lahter haaval.** Need paigutavad heebrea ja araabia
teksti, laiad märgid ja kombineeruvad diakriitikud ning peegeldavad paremalt vasakule ekraanil. Esiletõstetud tähega
pealdis on üks `draw_runs`-kutse:

```python
surface.draw_runs(1, 0, [("~", normal), ("C", hot), ("opy", normal)])
```

Värvid tulevad stiililehest: `self.style` vidina jaoks, `self.part_style("row", selected=True)` nimega osa jaoks,
mida see joonistab (vt [Stiililehed](06-stylesheets.md)).
[`render_after()`](../../reference/navkit/widget.md#widgetrender_after) joonistab laste peale, kaunistuseks, mis
peab olema kõige peal.

## Puu

[`add(child)`](../../reference/navkit/widget.md#widgetadd) lisab lapse lõppu ja tagastab selle; viimane laps on kõige
peal. [`remove(child)`](../../reference/navkit/widget.md#widgetremove) eraldab selle koos kõigega, mis selle all on.
`parent` ja `children` on see, mida nende nimi ütleb.

```python
window = desktop.add(Window())
desktop.raise_child(window)   # reorder; never remove and re-add to raise
desktop.remove(window)
```

Lapsele võib anda vanema ka konstruktoris: `Label(parent=dialog)`.

## Elutsükkel: `mounted()` ja `unmounting()`

Vidin on *paigaldatud* (mounted), kuni see on rakenduse puus
([`is_mounted`](../../reference/navkit/widget.md#widgetis_mounted)).
[`mounted()`](../../reference/navkit/widget.md#widgetmounted) kutsutakse välja, kui see puuga liitub (vanemad enne);
[`unmounting()`](../../reference/navkit/widget.md#widgetunmounting) vahetult enne, kui see lahkub (lapsed enne).
Mõlemad on tavalised sünkroonsed meetodid.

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

Efektid luuakse samuti meetodis `mounted()`; `remove()` hävitab need (vt [Reaktiivsed väärtused](04-reactive.md)).

## Fookus

Klahvid lähevad vidinale [`Application.focused`](../../reference/navkit/application.md#applicationfocused). Vidin, mis
neid tahab, seab `can_focus = True` ja võtab klaviatuuri meetodiga
[`focus()`](../../reference/navkit/widget.md#widgetfocus).
[`focus_next()`](../../reference/navkit/app/focus.md#focusfocus_next) liigub mööda tabulatsioonijärjekorda (nähtavad,
fookust võtta suutvad vidinad puu järjekorras).

Klahv läheb esmalt fookuses vidinale, siis selle igale eellasele, kuni mõni käsitleja tagastab `True`. Kui midagi
pole fookuses, jõuab see ainult juureni.

```python
field = dialog.add(InputLine())
field.can_focus = True        # InputLine already does this
field.focus()                 # False if it cannot take focus now
assert field.focused          # computed; also the :focused state in a stylesheet
```

Seadke `can_focus` meetodis `__init__` või märgistuses, mitte kunagi tavalise klassiatribuudina: see varjaks
reaktiivse atribuudi.

## Klahvid ja hiir

`on_key` saab [`KeyEvent`](../../reference/navkit/events.md#keyevent)-i: `name` on kogu klahv (`"ctrl+shift+f6"`),
`matches()` võrdleb kirjeldustega, `char` on trükitud tekst, `is_printable` ütleb, kas see sisestada.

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

`on_mouse_click` saab [`MouseClickEvent`](../../reference/navkit/events.md#mouseclickevent)-i **vidina enda
koordinaatides**. See on iga hiireteade, ka liikumised ja ratas, seega kontrollige `action`-it ja `button`-it.
Topeltklõps saabub pärast oma vajutust `DoubleClickEvent`-ina (`on_double_click`); kleepimine `PasteEvent`-ina
(`on_paste`), mida pakutakse fookuse teele nagu klahvi.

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

Käskudega seotud klahvid on parem vahend kui pikk `on_key`; vt
[Sündmused, käsud ja klahvid](05-events-commands-keys.md).

## Modaalsed vidinad ja ülekatted

[`Application.overlay(widget)`](../../reference/navkit/app/focus.md#focusoverlay) lisab vidina juure viimaseks
lapseks, kõige muu peale. Vidin, mille `modal = True`, võtab paigaldatuna kogu sisendi: fookus jääb selle sisse,
väljaspool tehtud klõpsud ei jõua kuhugi ja rakenduse enda klahvitabel astub kõrvale. Selle eemaldamine annab fookuse
tagasi.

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

Sellele on ehitatud dialoogiaknad, aknad ja menüüd; navml-i `Dialog.execute()` katab end üle ja vastab, kui see
suletakse ([Dialoogiaknad ja juhtelemendid](09-dialogs-and-controls.md)). Dialoogiakna geomeetria peab olema seotud
samal põhjusel nagu siinse hüpikakna oma.

## Kursor

Terminali kursorit näidatakse ainult seal, kus seda palub mõni fookuse teel olev vidin.
[`cursor_position()`](../../reference/navkit/widget.md#widgetcursor_position) tagastab `(x, y)` vidina enda
koordinaatides või `None`. Selle kuju on stiiliomadus [`caret`](../../reference/navkit/widget.md#widgetcaret).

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
