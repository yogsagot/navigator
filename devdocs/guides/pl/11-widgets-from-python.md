<!-- source: 5d5c54aadec6 -->
# Widżety z poziomu Pythona

Wszystko, co robią znaczniki, można zrobić w Pythonie: znaczniki jedynie generują Pythona. Ta strona tworzy, zmienia,
wiąże, odnajduje, ustawia fokus i usuwa widżety w kodzie oraz zamyka temat zasad, które gryzą.

## Tworzenie

Każdy [`Widget`](../../reference/navkit/widget.md#widget) przyjmuje swoją geometrię i `parent` jako argumenty
nazwane. Komponent przyjmuje też każdą zadeklarowaną przez siebie właściwość:

```python
from navkit.widget import Widget
from navml.widgets import Button, Dialog, Field, Label

root = Widget(width=80, height=24)
panel = Widget(parent=root, x=0, y=1, width=40, height=20)   # added to root
dialog = Dialog(title="Connect", buttons="ok-cancel", modal_width=50, modal_height=9)
host = Field(parent=dialog, x=2, y=2, width=46, label_text="~H~ost", label_width=8)
ok = Button("~G~o", parent=dialog, x=2, y=5, width=11, height=2, default=True)
```

Każde dziecko, które budują znaczniki komponentu, istnieje już po wykonaniu konstruktora: `dialog.ok`,
`dialog.cancel`, `host.entry`.

## Dodawanie i rozmieszczanie

`parent.add(child)` (albo `parent=` w konstruktorze) dołącza widżet. Dodany do widżetu, który już jest na ekranie,
zostaje od razu rozmieszczony i zamontowany.

Zwykły rodzic `Widget` rozmieszcza swoje dzieci we własnym rozmiarze, chyba że któraś krawędź jest **powiązana**. Aby
samemu umieścić dziecko, powiąż je:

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

Dzieci komponentu ze znaczników (`Dialog`, `Window`) zachowują to, co im nadano: komponent nigdy nie rozmieszcza
swoich dzieci.

## Własny widżet, uruchomiony bez ekranu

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

- Każda procedura obsługi `on_*` jest `async def`; synchroniczna zostaje odrzucona przy tworzeniu klasy.
- Procedura obsługi zwraca True, gdy obsłużyła zdarzenie.
- Atrybut reaktywny zapisany gdziekolwiek przerysowuje wszystko, co go odczytało.

## Zmiana właściwości

Przypisz atrybut reaktywny, a wszystko, co go odczytuje, podąży za nim. Dwie rzeczy są odrzucane albo pomijane:

- **Przypisanie w miejsce żywego wiązania zgłasza wyjątek.** Najpierw je `unbind()`.
- **Kolekcję trzeba zastąpić, a nie zmodyfikować**, aby liczyła się jako zmieniona: `w.items = [*w.items, "new"]`,
  nigdy `w.items.append("new")`.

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

`unbind()` wskazuje atrybut przez jego deklarację (`Widget.width`, `Label.text`), a nie przez napis.

Wiązanie **ustępujące** (yielding) to wartość domyślna, którą zwykłe przypisanie zastępuje, zamiast je odrzucić.
Przetłumaczone podpisy ze znaczników są wiązane w ten sposób, dlatego `dialog.ok.text = "~S~ave"` działa w miejsce
`text: "O~K~"`:

```python
from navkit.i18n import tr
from navkit.reactive import bind
from navml.widgets import Label

caption = Label()
caption.text = bind(lambda _o: tr("~N~ame"), yielding=True)   # follows the language
caption.text = "~T~itle"                                    # allowed: replaces it
```

Wygląd widżetu określa się przez `inline_style` albo `merge_style()`; jego `style` jest wartością obliczaną i nie można
go przypisać.

## Efekty należą do `mounted()`

[`effect`](../../reference/navkit/reactive.md#effect) wykonuje funkcję teraz i ponownie za każdym razem, gdy zmieni się
to, co odczytała. Usunięcie widżetu likwiduje jego efekty, więc widżet, który można usunąć i dodać z powrotem (każde
okno dialogowe, każde okno), deklaruje je w [`mounted()`](../../reference/navkit/widget.md#widgetmounted), które
wykonuje się przy każdym dołączeniu. Zwolnij wszystko spoza grafu reaktywnego (licznik czasu, proces) w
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

Poza działającą pętlą wywołuj `settle()` z `navigator.testing` między zmianą a odczytaniem tego, co zrobił efekt.

## Odnajdywanie widżetów

Nie ma języka zapytań; drzewo to zwykłe atrybuty.

```python
def find_all(widget, kind):
    """Every widget of class *kind* under *widget*."""
    for child in widget.children:
        if isinstance(child, kind):
            yield child
        yield from find_all(child, kind)
```

| Aby dotrzeć do | Użyj |
|---|---|
| dziecka ze znaczników | jego `id` jako atrybutu: `dialog.ok`, `field.entry` |
| drzewa | `widget.children`, `widget.parent` |
| aplikacji | `widget.application` (None aż do dołączenia) |
| tego, co ma klawiaturę | `app.focused` |
| okna dialogowego lub menu na wierzchu | `app.modal` |
| okien | `desktop.windows()`, `desktop.active_window` |
| kontrolek okna dialogowego | `dialog.controls()` |

`Widget.name` to to, do czego pasuje selektor `#name` w arkuszu stylów; nie jest to identyfikator.

## Fokus

[`focus()`](../../reference/navkit/widget.md#widgetfocus) daje widżetowi klawiaturę i odpowiada, czy się to udało:
widżet musi mieć `can_focus`, być widoczny, nie wyłączony, dołączony i znajdować się wewnątrz okna dialogowego na
wierzchu, jeśli takie jest. `app.focus_next()` i `app.focus_next(reverse=True)` to Tab i Shift+Tab.

**Przenoś fokus w tym samym wywołaniu, które zmienia to, co jest pokazane**, nigdy z efektu, który wykonuje się dopiero
po całej partii zdarzeń:

```python
from navkit.widget import Widget


class Pages(Widget):
    def show_page(self, page: Widget, first: Widget) -> None:
        for child in self.children:
            child.visible = child is page
        first.focus()            # here, in this call
```

Okno dialogowe lub okno wskazuje, która kontrolka dostaje klawiaturę jako pierwsza, przez `first_focus`, w znacznikach
albo jako argument nazwany.

## Usuwanie

`parent.remove(child)` odmontowuje dziecko i wszystko pod nim, wykonuje ich `unmounting()`, likwiduje ich efekty i
zdejmuje fokus, jeśli był w środku. Widżet można później dodać ponownie.

```python
from navkit.widget import Widget

root = Widget(width=80, height=24)
note = Widget(parent=root)
root.remove(note)
assert note.parent is None
root.add(note)                    # back again; mounted() runs again
```

## Zamykanie okien i okien dialogowych

```python
async def finish(dialog, window) -> None:
    dialog.close("done")          # execute() answers "done"
    dialog.close()                # ... or None, a cancel
    window.request_close()        # as the close icon: asks first if must_ask()
    window.close()                # at once
```

Nigdy nie usuwaj okna dialogowego ani okna z jego rodzica ręcznie: `close()` także odpowiada temu, kto na nie czeka, i
aktywuje następne okno.

## Uruchamianie okien dialogowych z procedur obsługi

Procedura obsługi, która czeka na okno dialogowe, zamraża program: trzyma pętlę, która miałaby narysować okno
dialogowe i dostarczyć mu klawisze. Uruchom pracę przez `spawn` i wróć:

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

`spawn` wymaga działającej aplikacji; zgłasza wyjątek na widżecie, który nie jest do żadnej dołączony.
