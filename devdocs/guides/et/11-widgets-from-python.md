<!-- source: 5d5c54aadec6 -->
# Vidinad Pythonist

Kõike, mida teeb märgistus, saab teha Pythonis: märgistus ainult genereerib Pythoni koodi. Sellel lehel vidinaid
ehitatakse, muudetakse, seotakse, otsitakse üles, fokuseeritakse ja eemaldatakse koodis ning lõpuks tutvustatakse
reegleid, mille rikkumine valusalt kätte maksab.

## Loomine

Iga [`Widget`](../../reference/navkit/widget.md#widget) võtab oma geomeetria ja `parent`-i nimeliste argumentidena.
Komponent võtab lisaks iga omaduse, mille ta deklareerib:

```python
from navkit.widget import Widget
from navml.widgets import Button, Dialog, Field, Label

root = Widget(width=80, height=24)
panel = Widget(parent=root, x=0, y=1, width=40, height=20)   # added to root
dialog = Dialog(title="Connect", buttons="ok-cancel", modal_width=50, modal_height=9)
host = Field(parent=dialog, x=2, y=2, width=46, label_text="~H~ost", label_width=8)
ok = Button("~G~o", parent=dialog, x=2, y=5, width=11, height=2, default=True)
```

Iga laps, mille komponendi märgistus ehitab, on pärast konstruktorit juba olemas: `dialog.ok`, `dialog.cancel`,
`host.entry`.

## Lisamine ja paigutamine

`parent.add(child)` (või `parent=` konstruktoris) kinnitab vidina. Kui vidin lisatakse juba ekraanil olevale
vidinale, paigutatakse ja paigaldatakse (mount) see kohe.

Tavaline `Widget`-vanem paigutab oma lapsed enda suurusse, välja arvatud juhul, kui mõni külg on **seotud**. Et last
ise paigutada, siduge see:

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

Märgistuskomponendi (`Dialog`, `Window`) lapsed säilitavad selle, mis neile antakse: komponent ei paiguta kunagi oma
lapsi.

## Oma vidin, ekraanita (headless)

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

- Iga `on_*` käsitleja on `async def`; sünkroonne lükatakse klassi loomisel tagasi.
- Käsitleja tagastab True, kui ta sündmuse ära tarbis.
- Kus iganes kirjutatud reaktiivne atribuut joonistab uuesti kõik, mis seda luges.

## Omaduste muutmine

Omistage reaktiivsele atribuudile väärtus ja kõik, mis seda loeb, järgneb. Kaks asja lükatakse tagasi või jäävad
märkamata:

- **Elava sidumise üle omistamine tõstatab erindi.** Siduge see enne `unbind()`-iga lahti.
- **Kollektsioon tuleb asendada, mitte muuta**, et see loeks muudetuks: `w.items = [*w.items, "new"]`, mitte kunagi
  `w.items.append("new")`.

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

`unbind()` nimetab atribuudi selle deklaratsiooni järgi (`Widget.width`, `Label.text`), mitte stringina.

**Järeleandev** (yielding) sidumine on vaikeväärtus, mille tavaline omistamine asendab, selle asemel et tagasi
lükata. Märgistuse tõlgitud pealdised on seotud just nii, mistõttu `dialog.ok.text = "~S~ave"` toimib
`text: "O~K~"` üle:

```python
from navkit.i18n import tr
from navkit.reactive import bind
from navml.widgets import Label

caption = Label()
caption.text = bind(lambda _o: tr("~N~ame"), yielding=True)   # follows the language
caption.text = "~T~itle"                                    # allowed: replaces it
```

Vidina välimus määratakse `inline_style`-i või `merge_style()`-ga; tema `style` on arvutatud väärtus ja sellele ei
saa omistada.

## Efektid kuuluvad `mounted()`-i

[`effect`](../../reference/navkit/reactive.md#effect) käivitab funktsiooni kohe ja uuesti iga kord, kui see, mida ta
luges, muutub. Vidina eemaldamine hävitab tema efektid, seega vidin, mida saab eemaldada ja tagasi panna (iga dialoog,
iga aken), deklareerib need meetodis [`mounted()`](../../reference/navkit/widget.md#widgetmounted), mis käivitub iga
kinnitamise korral. Vabastage kõik, mis on väljaspool reaktiivset graafi (taimer, protsess), meetodis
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

Väljaspool töötavat tsüklit kutsuge muudatuse ja efekti tulemuse lugemise vahel `settle()` moodulist
`navigator.testing`.

## Vidinate leidmine

Päringukeelt pole; puu koosneb tavalistest atribuutidest.

```python
def find_all(widget, kind):
    """Every widget of class *kind* under *widget*."""
    for child in widget.children:
        if isinstance(child, kind):
            yield child
        yield from find_all(child, kind)
```

| Et jõuda | Kasutage |
|---|---|
| märgistuse lapseni | selle `id` atribuudina: `dialog.ok`, `field.entry` |
| puuni | `widget.children`, `widget.parent` |
| rakenduseni | `widget.application` (None kuni kinnitamiseni) |
| selleni, millel on klaviatuur | `app.focused` |
| pealmise dialoogi või menüüni | `app.modal` |
| akendeni | `desktop.windows()`, `desktop.active_window` |
| dialoogi juhtelementideni | `dialog.controls()` |

`Widget.name` on see, millele vastab stiililehe selektor `#name`; see ei ole id.

## Fookus

[`focus()`](../../reference/navkit/widget.md#widgetfocus) annab vidinale klaviatuuri ja vastab, kas see õnnestus:
vidinal peab olema `can_focus`, see peab olema nähtav, mitte keelatud, kinnitatud ning pealmise dialoogi sees, kui
selline on. `app.focus_next()` ja `app.focus_next(reverse=True)` on Tab ja Shift+Tab.

**Liigutage fookust samas kutses, mis muudab näidatavat**, mitte kunagi efektist, mis käivitub alles pärast kogu
sündmuste paketti:

```python
from navkit.widget import Widget


class Pages(Widget):
    def show_page(self, page: Widget, first: Widget) -> None:
        for child in self.children:
            child.visible = child is page
        first.focus()            # here, in this call
```

Dialoog või aken ütleb `first_focus`-iga, milline juhtelement saab klaviatuuri esimesena, märgistuses või nimelise
argumendina.

## Eemaldamine

`parent.remove(child)` eemaldab (unmount) lapse ja kõik selle all oleva, käivitab nende `unmounting()`, hävitab
nende efektid ja kaotab fookuse, kui see oli sees. Vidina saab hiljem uuesti lisada.

```python
from navkit.widget import Widget

root = Widget(width=80, height=24)
note = Widget(parent=root)
root.remove(note)
assert note.parent is None
root.add(note)                    # back again; mounted() runs again
```

## Akende ja dialoogide sulgemine

```python
async def finish(dialog, window) -> None:
    dialog.close("done")          # execute() answers "done"
    dialog.close()                # ... or None, a cancel
    window.request_close()        # as the close icon: asks first if must_ask()
    window.close()                # at once
```

Ärge kunagi eemaldage dialoogi ega akent selle vanemast käsitsi: `close()` vastab ka sellele, kes seda ootab, ja
aktiveerib järgmise akna.

## Dialoogide käivitamine käsitlejatest

Käsitleja, mis ootab dialoogi, külmutab programmi: ta hoiab kinni tsüklit, mis peaks dialoogi joonistama ja selle
klahve edastama. Käivitage töö `spawn`-iga ja naaske:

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

`spawn` vajab töötavat rakendust; vidina puhul, mis pole sellega kinnitatud, tõstatab see erindi.
