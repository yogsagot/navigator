<!-- source: 80b88576cd08 -->
# Վիջեթներ

[`Widget`](../../reference/navkit/widget.md#widget)-ը ուղղանկյուն է ծառի մեջ։ Այն ինքն է նկարում իր բջիջները, կարող է ստանալ ստեղնաշարը և ստանում է իրեն ուղղված մկնիկի իրադարձությունները։ Էկրանի ամեն ինչ՝ վահանակի տողի շրջանակից մինչև ամբողջ աշխատասեղանը, վիջեթ է։

## Երկրաչափություն

`x`, `y`, `width` և `height` ատրիբուտները ռեակտիվ են և **հարաբերական են ծնողին**։ Արմատը գտնվում է էկրանի սկզբնակետում։

```python
from navkit.widget import Widget

box = Widget(x=2, y=1, width=30, height=8, name="box")
```

Հավելվածը յուրաքանչյուր չափափոխման ժամանակ արմատի վրա կանչում է [`layout(width, height)`](../../reference/navkit/widget.md#widgetlayout)։ Լռելյայն վիջեթը զբաղեցնում է ամբողջ տարածքը և այն փոխանցում իր զավակներին՝ շրջանցելով կապում ունեցող ցանկացած կողմ։ Ուստի **Python կոդից տեղադրված վիջեթը կապում է իր կողմերը**, այլ ոչ թե արժեք վերագրում դրանց, այլապես առաջին դասավորությունն այն կդարձնի իր ծնողի չափ.

```python
from navkit.reactive import bind

popup.pin_rect(10, 3, 40, 12)            # fixed rectangle
overlay.fill_parent()                    # follows the parent's size
status.height = bind(lambda w: 1)        # a size of its own ...
status.pin_edges(left=0, right=0, bottom=0)  # ... and insets from the parent's edges
```

[`pin_rect()`](../../reference/navkit/widget.md#widgetpin_rect)-ը, [`fill_parent()`](../../reference/navkit/widget.md#widgetfill_parent)-ը և [`pin_edges()`](../../reference/navkit/widget.md#widgetpin_edges)-ը [կապումների](04-reactive.md) կրճատ գրառումներ են. ցանկացած այլ ձև ձեր սեփական `bind()`-ն է.

```python
sidebar.width = bind(lambda w: w.parent.width // 3)
```

Նշագրման մեջ երկրաչափությունը գրվում է հատկություններով և `anchors:`-ով, և այն ամբողջությամբ կապված է։

## Նկարում

[`render(surface)`](../../reference/navkit/widget.md#widgetrender)-ը նկարում է վիջեթը, բայց ոչ նրա զավակներին։ [`Surface`](../../reference/navkit/screen.md#surface)-ը ծածկում է ճիշտ վիջեթի տարածքը, ուստի նկարեք `0, 0`-ից. դրանից դուրս ոչինչ հասանելի չէ։

```python
from navkit.screen import DOUBLE_BOX


class Frame(Widget):
    parts = ("title",)

    def render(self, surface):
        surface.draw_box(0, 0, self.width, self.height, self.style, charset=DOUBLE_BOX, fill=" ")
        caption = " Files "
        surface.draw_text((self.width - len(caption)) // 2, 0, caption, self.part_style("title"))
```

- [`fill(x, y, w, h, char, style)`](../../reference/navkit/screen.md#surfacefill)-ը լցնում է ուղղանկյուն։
- [`draw_text(x, y, text, style, max_width)`](../../reference/navkit/screen.md#surfacedraw_text)-ը նկարում է մեկ տող և վերադարձնում օգտագործված բջիջների քանակը։
- [`draw_runs(x, y, runs, max_width)`](../../reference/navkit/screen.md#surfacedraw_runs)-ը նկարում է մեկ տող մի քանի ոճով, որոնք տրված են `(text, style)` զույգերով։
- [`draw_box(x, y, w, h, style, charset=, fill=)`](../../reference/navkit/screen.md#surfacedraw_box)-ը նկարում է շրջանակ։

**Տեքստը նկարեք `draw_text`/`draw_runs`-ով, երբեք՝ բջիջ առ բջիջ։** Դրանք ճիշտ են դասավորում եբրայերենն ու արաբերենը, լայն նիշերը և համակցվող նշանները, և հայելապատկերում են աջից ձախ էկրանի վրա։ Ընդգծված տառով պիտակը մեկ `draw_runs` կանչ է.

```python
surface.draw_runs(1, 0, [("~", normal), ("C", hot), ("opy", normal)])
```

Գույները գալիս են ոճերի աղյուսակից. `self.style`-ը՝ վիջեթի համար, `self.part_style("row", selected=True)`-ը՝ նրա նկարած անվանված մասի համար (տե՛ս [Ոճերի աղյուսակներ](06-stylesheets.md))։ [`render_after()`](../../reference/navkit/widget.md#widgetrender_after)-ը նկարում է զավակների վրայից՝ այն ձևավորման համար, որը պետք է լինի ամենավերևում։

## Ծառը

[`add(child)`](../../reference/navkit/widget.md#widgetadd)-ը ավելացնում է զավակը վերջում և վերադարձնում այն. վերջին զավակը ամենավերևում է։ [`remove(child)`](../../reference/navkit/widget.md#widgetremove)-ը անջատում է այն և նրա տակ գտնվող ամեն ինչ։ `parent`-ը և `children`-ը հենց այն են, ինչ ասում են իրենց անունները։

```python
window = desktop.add(Window())
desktop.raise_child(window)   # reorder; never remove and re-add to raise
desktop.remove(window)
```

Զավակին ծնողը կարելի է տալ նաև կոնստրուկտորում. `Label(parent=dialog)`։

## Կյանքի ցիկլը. `mounted()` և `unmounting()`

Վիջեթը *մոնտաժված* է, քանի դեռ գտնվում է հավելվածի ծառում ([`is_mounted`](../../reference/navkit/widget.md#widgetis_mounted))։ [`mounted()`](../../reference/navkit/widget.md#widgetmounted)-ը կանչվում է, երբ այն միանում է ծառին (նախ ծնողների համար), [`unmounting()`](../../reference/navkit/widget.md#widgetunmounting)-ը՝ անմիջապես նախքան այն հեռանալը (նախ զավակների համար)։ Երկուսն էլ սովորական սինքրոն մեթոդներ են։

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

Էֆեկտները նույնպես ստեղծվում են `mounted()`-ում. `remove()`-ը դրանք ոչնչացնում է (տե՛ս [Ռեակտիվ արժեքներ](04-reactive.md))։

## Ֆոկուս

Ստեղները գնում են [`Application.focused`](../../reference/navkit/application.md#applicationfocused)-ին։ Վիջեթը, որը ցանկանում է դրանք ստանալ, սահմանում է `can_focus = True` և ստեղնաշարը վերցնում [`focus()`](../../reference/navkit/widget.md#widgetfocus)-ով։ [`focus_next()`](../../reference/navkit/app/focus.md#focusfocus_next)-ը տեղափոխվում է Tab-ի հերթականությամբ (տեսանելի, ֆոկուս ստանալ կարող վիջեթները՝ ծառի կարգով)։

Ստեղնը նախ գնում է ֆոկուսում գտնվող վիջեթին, հետո նրա նախնիներից յուրաքանչյուրին, մինչև որևէ մշակիչ վերադարձնի `True`։ Երբ ոչինչ ֆոկուսում չէ, այն հասնում է միայն արմատին։

```python
field = dialog.add(InputLine())
field.can_focus = True        # InputLine already does this
field.focus()                 # False if it cannot take focus now
assert field.focused          # computed; also the :focused state in a stylesheet
```

`can_focus`-ը սահմանեք `__init__`-ում կամ նշագրմամբ, երբեք՝ որպես սովորական դասի ատրիբուտ. դա կծածկեր ռեակտիվ ատրիբուտը։

## Ստեղներ և մկնիկ

`on_key`-ը ստանում է [`KeyEvent`](../../reference/navkit/events.md#keyevent). `name`-ը ամբողջ ստեղնն է (`"ctrl+shift+f6"`), `matches()`-ը համեմատում է նկարագրությունների հետ, `char`-ը մուտքագրված տեքստն է, `is_printable`-ը ասում է, արդյոք այն պետք է տեղադրել։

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

`on_mouse_click`-ը ստանում է [`MouseClickEvent`](../../reference/navkit/events.md#mouseclickevent) **վիջեթի սեփական կոորդինատներով**։ Դա մկնիկի յուրաքանչյուր հաղորդում է՝ ներառյալ շարժումները և անիվը, ուստի ստուգեք `action`-ը և `button`-ը։ Կրկնակի սեղմումը գալիս է որպես `DoubleClickEvent` (`on_double_click`)՝ իր սեղմումից հետո, իսկ տեղադրումը (paste)՝ որպես `PasteEvent` (`on_paste`), որն առաջարկվում է ֆոկուսի ճանապարհին՝ ստեղնի պես։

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

Հրամաններին կցված ստեղները ավելի լավ գործիք են, քան երկար `on_key`-ը. տե՛ս [Իրադարձություններ, հրամաններ և ստեղներ](05-events-commands-keys.md)։

## Մոդալ վիջեթներ և վերադրումներ

[`Application.overlay(widget)`](../../reference/navkit/app/focus.md#focusoverlay)-ը վիջեթն ավելացնում է որպես արմատի վերջին զավակ՝ ամեն ինչի վրայից։ `modal = True` ունեցող վիջեթը մոնտաժված լինելու ընթացքում վերցնում է ամբողջ մուտքը. ֆոկուսը մնում է նրա ներսում, դրանից դուրս սեղմումները ոչ մի տեղ չեն հասնում, և հավելվածի սեփական ստեղների աղյուսակը մի կողմ է քաշվում։ Այն հեռացնելիս ֆոկուսը վերադարձվում է։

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

Երկխոսության պատուհանները, պատուհանները և մենյուները կառուցված են դրա վրա. navml-ի `Dialog.execute()`-ը վերադրում է ինքն իրեն և պատասխանում է, երբ փակվում է ([Երկխոսության պատուհաններ և կառավարման տարրեր](09-dialogs-and-controls.md))։ Երկխոսության պատուհանի երկրաչափությունը պետք է կապված լինի նույն պատճառով, ինչ այստեղի popup-ինը։

## Կուրսորը

Տերմինալի կուրսորը ցույց է տրվում միայն այնտեղ, որտեղ այն խնդրում է ֆոկուսի ճանապարհին գտնվող վիջեթը։ [`cursor_position()`](../../reference/navkit/widget.md#widgetcursor_position)-ը վերադարձնում է `(x, y)` վիջեթի սեփական կոորդինատներով կամ `None`։ Դրա ձևը [`caret`](../../reference/navkit/widget.md#widgetcaret) ոճի հատկությունն է։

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
