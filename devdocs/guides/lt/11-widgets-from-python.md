<!-- source: 5d5c54aadec6 -->
# Valdikliai iš Python

Viską, ką daro žymėjimas, galima padaryti Python kalba: žymėjimas tik generuoja Python kodą. Šiame puslapyje valdikliai
kode kuriami, keičiami, susiejami, randami, jiems suteikiamas fokusas ir jie šalinami, o pabaigoje aptariamos
taisyklės, kurias pažeidus kyla bėdų.

## Kūrimas

Kiekvienas [`Widget`](../../reference/navkit/widget.md#widget) savo geometriją ir `parent` priima kaip vardinius
argumentus. Komponentas taip pat priima kiekvieną savo deklaruotą savybę:

```python
from navkit.widget import Widget
from navml.widgets import Button, Dialog, Field, Label

root = Widget(width=80, height=24)
panel = Widget(parent=root, x=0, y=1, width=40, height=20)   # added to root
dialog = Dialog(title="Connect", buttons="ok-cancel", modal_width=50, modal_height=9)
host = Field(parent=dialog, x=2, y=2, width=46, label_text="~H~ost", label_width=8)
ok = Button("~G~o", parent=dialog, x=2, y=5, width=11, height=2, default=True)
```

Kiekvienas vaikas, kurį sukuria komponento žymėjimas, jau yra po konstruktoriaus: `dialog.ok`, `dialog.cancel`,
`host.entry`.

## Pridėjimas ir išdėstymas

`parent.add(child)` (arba `parent=` konstruktoriuje) prijungia valdiklį. Pridėtas prie valdiklio, kuris jau yra
ekrane, jis iškart išdėstomas ir prijungiamas.

Paprastas `Widget` tėvas išdėsto savo vaikus per visą savo dydį, nebent kuri nors kraštinė yra **susieta**. Norėdami
vaiką padėti patys, susiekite jį:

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

Žymėjimo komponento (`Dialog`, `Window`) vaikai išlaiko tai, kas jiems duota: komponentas niekada pats neišdėsto savo
vaikų.

## Savas valdiklis, paleistas be ekrano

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

- Kiekviena `on_*` apdorojimo funkcija yra `async def`; sinchroninė atmetama kuriant klasę.
- Apdorojimo funkcija grąžina True, kai įvykį sunaudojo.
- Reaktyvusis atributas, įrašytas bet kur, perpiešia viską, kas jį skaitė.

## Savybių keitimas

Priskirkite reaktyviajam atributui, ir viskas, kas jį skaito, seka paskui. Du dalykai atmetami arba praleidžiami:

- **Priskyrimas per gyvą susiejimą iškelia išimtį.** Pirma jį `unbind()`.
- **Kolekciją reikia pakeisti, o ne keisti jos turinį**, kad ji būtų laikoma pasikeitusia:
  `w.items = [*w.items, "new"]`, niekada `w.items.append("new")`.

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

`unbind()` atributą nurodo pagal jo deklaraciją (`Widget.width`, `Label.text`), o ne eilute.

**Nusileidžiantis** (yielding) susiejimas yra numatytoji reikšmė, kurią paprastas priskyrimas pakeičia, užuot buvęs
atmestas. Taip susietos žymėjimo išverstos antraštės, todėl `dialog.ok.text = "~S~ave"` veikia per `text: "O~K~"`:

```python
from navkit.i18n import tr
from navkit.reactive import bind
from navml.widgets import Label

caption = Label()
caption.text = bind(lambda _o: tr("~N~ame"), yielding=True)   # follows the language
caption.text = "~T~itle"                                    # allowed: replaces it
```

Valdiklio išvaizda aprašoma per `inline_style` arba `merge_style()`; jo `style` yra apskaičiuojamoji reikšmė ir jai
priskirti negalima.

## Efektai priklauso `mounted()`

[`effect`](../../reference/navkit/reactive.md#effect) įvykdo funkciją dabar ir vėl kaskart, kai pasikeičia tai, ką ji
skaitė. Pašalinus valdiklį jo efektai sunaikinami, todėl valdiklis, kurį galima pašalinti ir vėl įdėti (kiekvienas
dialogo langas, kiekvienas langas), juos deklaruoja metode
[`mounted()`](../../reference/navkit/widget.md#widgetmounted), kuris vykdomas po kiekvieno prijungimo. Viską, kas yra
už reaktyviojo grafo ribų (laikmatį, procesą), atlaisvinkite metode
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

Už veikiančio ciklo ribų tarp pakeitimo ir efekto rezultato skaitymo iškvieskite `settle()` iš `navigator.testing`.

## Valdiklių paieška

Užklausų kalbos nėra; medis susideda iš paprastų atributų.

```python
def find_all(widget, kind):
    """Every widget of class *kind* under *widget*."""
    for child in widget.children:
        if isinstance(child, kind):
            yield child
        yield from find_all(child, kind)
```

| Ką pasiekti | Kuo |
|---|---|
| žymėjimo vaiką | jo `id` kaip atributu: `dialog.ok`, `field.entry` |
| medį | `widget.children`, `widget.parent` |
| programą | `widget.application` (None, kol neprijungtas) |
| tai, kas turi klaviatūrą | `app.focused` |
| viršutinį dialogo langą ar meniu | `app.modal` |
| langus | `desktop.windows()`, `desktop.active_window` |
| dialogo lango valdymo elementus | `dialog.controls()` |

`Widget.name` yra tai, ką stilių lape atitinka selektorius `#name`; tai nėra id.

## Fokusas

[`focus()`](../../reference/navkit/widget.md#widgetfocus) atiduoda valdikliui klaviatūrą ir atsako, ar tai pavyko:
valdiklis turi turėti `can_focus`, būti matomas, neišjungtas, prijungtas ir, jei yra viršutinis dialogo langas, būti
jo viduje. `app.focus_next()` ir `app.focus_next(reverse=True)` yra Tab ir Shift+Tab.

**Fokusą perkelkite tame pačiame iškvietime, kuris keičia tai, kas rodoma**, niekada ne iš efekto, kuris vykdomas tik
po viso įvykių paketo:

```python
from navkit.widget import Widget


class Pages(Widget):
    def show_page(self, page: Widget, first: Widget) -> None:
        for child in self.children:
            child.visible = child is page
        first.focus()            # here, in this call
```

Dialogo langas ar langas, kuris valdymo elementas pirmas gauna klaviatūrą, nurodo per `first_focus` žymėjime arba
vardiniu argumentu.

## Šalinimas

`parent.remove(child)` atjungia vaiką ir viską po juo, įvykdo jų `unmounting()`, sunaikina jų efektus ir nuima
fokusą, jei jis buvo viduje. Valdiklį vėliau galima vėl pridėti.

```python
from navkit.widget import Widget

root = Widget(width=80, height=24)
note = Widget(parent=root)
root.remove(note)
assert note.parent is None
root.add(note)                    # back again; mounted() runs again
```

## Langų ir dialogo langų užvėrimas

```python
async def finish(dialog, window) -> None:
    dialog.close("done")          # execute() answers "done"
    dialog.close()                # ... or None, a cancel
    window.request_close()        # as the close icon: asks first if must_ask()
    window.close()                # at once
```

Niekada nešalinkite dialogo lango ar lango iš jo tėvo rankomis: `close()` dar ir atsako tam, kas jo laukia, ir
suaktyvina kitą langą.

## Dialogo langų paleidimas iš apdorojimo funkcijų

Apdorojimo funkcija, kuri laukia dialogo lango, užšaldo programą: ji laiko užimtą ciklą, kuris turėtų dialogo langą
nupiešti ir perduoti jam klavišus. Darbą paleiskite su `spawn` ir grįžkite:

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

`spawn` reikia veikiančios programos; valdiklyje, neprijungtame prie programos, jis iškelia išimtį.
