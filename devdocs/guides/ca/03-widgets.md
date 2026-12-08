<!-- source: 80b88576cd08 -->
# Ginys

Un [`Widget`](../../reference/navkit/widget.md#widget) (giny) és un rectangle dins d'un arbre. Pinta les seves
pròpies cel·les, pot prendre el teclat i rep els esdeveniments del ratolí que li van dirigits. Tot el que hi ha a la
pantalla, des del marc d'una fila d'un plafó fins a l'escriptori sencer, és un giny.

## Geometria

`x`, `y`, `width` i `height` són reactius i **relatius al pare**. L'arrel és a l'origen de la pantalla.

```python
from navkit.widget import Widget

box = Widget(x=2, y=1, width=30, height=8, name="box")
```

L'aplicació crida [`layout(width, height)`](../../reference/navkit/widget.md#widgetlayout) sobre l'arrel a cada canvi
de mida. Per defecte un giny ocupa tota l'àrea i la passa als fills, respectant qualsevol costat que tingui una
vinculació. Per això **un giny col·locat des de Python vincula els seus costats** en lloc d'assignar-los, o la
primera disposició el fa tan gran com el pare:

```python
from navkit.reactive import bind

popup.pin_rect(10, 3, 40, 12)            # fixed rectangle
overlay.fill_parent()                    # follows the parent's size
status.height = bind(lambda w: 1)        # a size of its own ...
status.pin_edges(left=0, right=0, bottom=0)  # ... and insets from the parent's edges
```

[`pin_rect()`](../../reference/navkit/widget.md#widgetpin_rect),
[`fill_parent()`](../../reference/navkit/widget.md#widgetfill_parent) i
[`pin_edges()`](../../reference/navkit/widget.md#widgetpin_edges) són dreceres per a [vinculacions](04-reactive.md);
qualsevol altra forma és un `bind()` vostre:

```python
sidebar.width = bind(lambda w: w.parent.width // 3)
```

En marcatge, la geometria s'escriu com a propietats i `anchors:`, i tota està vinculada.

## Pintat

[`render(surface)`](../../reference/navkit/widget.md#widgetrender) pinta el giny però no els fills. La
[`Surface`](../../reference/navkit/screen.md#surface) cobreix exactament el giny, així que pinteu a partir de `0, 0`;
no es pot arribar a res de fora.

```python
from navkit.screen import DOUBLE_BOX


class Frame(Widget):
    parts = ("title",)

    def render(self, surface):
        surface.draw_box(0, 0, self.width, self.height, self.style, charset=DOUBLE_BOX, fill=" ")
        caption = " Files "
        surface.draw_text((self.width - len(caption)) // 2, 0, caption, self.part_style("title"))
```

- [`fill(x, y, w, h, char, style)`](../../reference/navkit/screen.md#surfacefill) omple un rectangle.
- [`draw_text(x, y, text, style, max_width)`](../../reference/navkit/screen.md#surfacedraw_text) pinta una cadena i
  retorna les cel·les ocupades.
- [`draw_runs(x, y, runs, max_width)`](../../reference/navkit/screen.md#surfacedraw_runs) pinta una cadena amb
  diversos estils, donats com a parells `(text, style)`.
- [`draw_box(x, y, w, h, style, charset=, fill=)`](../../reference/navkit/screen.md#surfacedraw_box) dibuixa un marc.

**Pinteu el text amb `draw_text`/`draw_runs`, mai cel·la per cel·la.** Disposen l'hebreu i l'àrab, els caràcters
amples i els signes combinables, i fan el mirall en una pantalla de dreta a esquerra. Un rètol amb una lletra
ressaltada és una sola crida a `draw_runs`:

```python
surface.draw_runs(1, 0, [("~", normal), ("C", hot), ("opy", normal)])
```

Els colors vénen del full d'estils: `self.style` per al giny, `self.part_style("row", selected=True)` per a una part
amb nom que pinta (vegeu [Fulls d'estils](06-stylesheets.md)).
[`render_after()`](../../reference/navkit/widget.md#widgetrender_after) pinta per damunt dels fills, per a una
decoració que hagi de quedar a sobre.

## L'arbre

[`add(child)`](../../reference/navkit/widget.md#widgetadd) afegeix el fill al final i el retorna; l'últim fill queda a
sobre. [`remove(child)`](../../reference/navkit/widget.md#widgetremove) el separa, a ell i tot el que té a sota.
`parent` i `children` són el que diuen.

```python
window = desktop.add(Window())
desktop.raise_child(window)   # reorder; never remove and re-add to raise
desktop.remove(window)
```

També es pot donar el pare a un fill en el constructor: `Label(parent=dialog)`.

## Cicle de vida: `mounted()` i `unmounting()`

Un giny està *muntat* mentre és a l'arbre d'una aplicació
([`is_mounted`](../../reference/navkit/widget.md#widgetis_mounted)).
[`mounted()`](../../reference/navkit/widget.md#widgetmounted) es crida quan s'hi incorpora (primer els pares);
[`unmounting()`](../../reference/navkit/widget.md#widgetunmounting) just abans que en surti (primer els fills). Tots
dos són mètodes síncrons normals.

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

Els efectes també es creen a `mounted()`; `remove()` els elimina (vegeu [Valors reactius](04-reactive.md)).

## Focus

Les tecles van a [`Application.focused`](../../reference/navkit/application.md#applicationfocused). Un giny que les
vol posa `can_focus = True` i pren el teclat amb [`focus()`](../../reference/navkit/widget.md#widgetfocus).
[`focus_next()`](../../reference/navkit/app/focus.md#focusfocus_next) avança per l'ordre de tabulació (ginys visibles
i que poden tenir el focus, en l'ordre de l'arbre).

Una tecla va primer al giny que té el focus, i després a cadascun dels seus avantpassats, fins que un gestor retorna
`True`. Si no hi ha res amb el focus, només arriba a l'arrel.

```python
field = dialog.add(InputLine())
field.can_focus = True        # InputLine already does this
field.focus()                 # False if it cannot take focus now
assert field.focused          # computed; also the :focused state in a stylesheet
```

Poseu `can_focus` a `__init__` o amb marcatge, mai com a atribut de classe normal: faria ombra al reactiu.

## Tecles i ratolí

`on_key` rep un [`KeyEvent`](../../reference/navkit/events.md#keyevent): `name` és la tecla sencera
(`"ctrl+shift+f6"`), `matches()` la compara amb especificacions, `char` és el text teclejat i `is_printable` diu si
cal inserir-lo.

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

`on_mouse_click` rep un [`MouseClickEvent`](../../reference/navkit/events.md#mouseclickevent) en **les coordenades
pròpies del giny**. Rep tots els informes del ratolí, moviments i roda inclosos, així que comproveu `action` i
`button`. Un doble clic arriba com a `DoubleClickEvent` (`on_double_click`) després de la seva pulsació; un
enganxament com a `PasteEvent` (`on_paste`), que s'ofereix al camí del focus com una tecla.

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

Les tecles vinculades a ordres són una eina millor que un `on_key` llarg; vegeu
[Esdeveniments, ordres i tecles](05-events-commands-keys.md).

## Ginys modals i superposicions

[`Application.overlay(widget)`](../../reference/navkit/app/focus.md#focusoverlay) afegeix un giny com a últim fill de
l'arrel, per damunt de tot. Un giny amb `modal = True` pren tota l'entrada mentre està muntat: el focus no en surt,
els clics de fora no arriben enlloc, i la taula de tecles pròpia de l'aplicació es fa a un costat. En treure'l, el
focus torna on era.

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

Els quadres de diàleg, les finestres i els menús es construeixen sobre això; el `Dialog.execute()` de navml se
superposa a si mateix i respon quan es tanca ([Quadres de diàleg i controls](09-dialogs-and-controls.md)). La
geometria d'un diàleg ha d'estar vinculada pel mateix motiu que la de la finestra emergent d'aquí.

## El cursor

El cursor del terminal només es mostra allà on el demana un giny del camí del focus.
[`cursor_position()`](../../reference/navkit/widget.md#widgetcursor_position) retorna `(x, y)` en les coordenades
pròpies del giny, o `None`. La seva forma és la propietat d'estil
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
