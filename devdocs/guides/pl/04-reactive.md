<!-- source: 6222934c4d1d -->
# Wartości reaktywne

Atrybut reaktywny wygląda jak zwykły atrybut, ale pamięta, kto go odczytał. Gdy się go zmieni, wszystko, co z niego
wyprowadzono, staje się nieaktualne, a widżety, które go narysowały, przerysowują się. Wszystko to znajduje się w
[`navkit.reactive`](../../reference/navkit/reactive.md).

| Deklaracja | Czym jest |
|---|---|
| [`reactive(default)`](../../reference/navkit/reactive.md#reactive) | źródło: wartość, którą się przypisuje |
| [`computed`](../../reference/navkit/reactive.md#computed) | wartość wyprowadzona z innych, przeliczana przy odczycie po ich zmianie |
| [`bind(expression)`](../../reference/navkit/reactive.md#bind) | atrybut reaktywny *jednej instancji*, który podąża za wyrażeniem |
| [`effect(obj, function)`](../../reference/navkit/reactive.md#effect) | efekt uboczny wykonywany ponownie po zmianie jego danych wejściowych |

## `reactive` i `computed`

<!-- test -->
```python
from navkit.reactive import computed, reactive


class Selection:
    names: tuple[str, ...] = reactive(())
    cursor: int = reactive(0)

    @computed
    def current(self) -> str | None:
        return self.names[self.cursor] if self.names else None


selection = Selection()
selection.names = ("a.txt", "b.txt")
selection.cursor = 1
assert selection.current == "b.txt"  # recomputed on read, once
```

Może je mieć każdy obiekt z `__dict__`; na [`Widget`](../../reference/navkit/widget.md#widget) zmiana dowolnego
atrybutu reaktywnego wywołuje prośbę o przerysowanie. Zmienną wartość domyślną podaje się przez `factory=`:
`entries: list = reactive(factory=list)`.

**Zapis jest sprawdzany względem adnotacji.** `count: int = reactive(0)` odrzuca `str`, zgłaszając
[`ReactiveTypeError`](../../reference/navkit/reactive.md#reactivetypeerror) (`TypeError`). Adnotacja `Any` albo jej
brak wyłącza to sprawdzanie.

## Kolekcje trzeba zastępować

Zmiana jest zauważana, gdy atrybutowi przypisze się *inną* wartość. Zmodyfikowanie listy w miejscu i przypisanie jej
z powrotem niczego nie zmienia.

```python
panel.entries.append(entry)               # nobody is told
panel.entries = panel.entries             # still nobody: the same object

panel.entries = [*panel.entries, entry]   # a new list: noticed
widget.classes = widget.classes | {"hot"} # frozensets the same way (or add_class())
```

## Wartość obliczana nie może zapisywać

Wartość obliczana jest czysta: może zostać wykonana ponownie w dowolnej chwili, nawet w środku rysowania.
Przypisanie z niej atrybutu reaktywnego zgłasza [`ReactiveError`](../../reference/navkit/reactive.md#reactiveerror).
Do tego służy efekt.

```python
class Panel(Widget):
    @computed
    def total(self):
        self.status = "counting"  # ReactiveError: Panel.total is computed and may not assign Panel.status
        return sum(entry.size for entry in self.entries)
```

## Wiązania

`obj.attr = bind(lambda obj: ...)` sprawia, że atrybut jednej instancji podąża za wyrażeniem. Wyrażenie dostaje
obiekt, do którego należy atrybut; jest wykonywane leniwie i ponownie tylko wtedy, gdy zmieniło się coś, co
odczytało. Do tego kompilują się wyrażenia właściwości w znacznikach.

<!-- test -->
```python
from navkit.reactive import ReactiveError, bind, is_bound, reactive, unbind
from navkit.widget import Widget

parent = Widget(width=80, height=25)
child = parent.add(Widget())
child.width = bind(lambda w: w.parent.width // 2)
assert child.width == 40
parent.width = 100
assert child.width == 50

try:
    child.width = 10  # assigning over a live binding raises
except ReactiveError:
    pass

unbind(child, Widget.width)  # keeps the last value; now assignable again
child.width = 10
assert not is_bound(child, Widget.width)
```

- **Przypisanie wartości przy żywym wiązaniu zgłasza wyjątek.** Najpierw `unbind()` albo przypisanie innego
  `bind()`, które je zastąpi.
- [`unbind()`](../../reference/navkit/reactive.md#unbind), [`is_bound()`](../../reference/navkit/reactive.md#is_bound)
  i [`peek()`](../../reference/navkit/reactive.md#peek) wskazują atrybut przez jego atrybut klasy (`Widget.width`), a
  nie przez napis.
- `bind()` na atrybucie, który nie jest reaktywny, jest po prostu zapisywane: nic za niczym nie podąża. Zdradza to
  jego repr, `<unassigned binding ...>`.
- Właściwości widżetu, po której widżet sam się porusza, takiej jak `path` panelu, nie można wiązać: jest
  przypisywana, gdy użytkownik przechodzi dalej. Zamiast tego należy nadać jej wartość początkową.

## Efekty

Efekt wykonuje się raz od razu (w ten sposób dowiaduje się, co odczytuje), a potem ponownie po zmianie którejkolwiek
z tych wartości. Wykonuje się **po partii zdarzeń, przed rysowaniem**, nigdy w środku procedury obsługi. Może
przypisywać, czytać z dysku przez wątek albo robić cokolwiek innego.

<!-- test -->
```python
from navkit.application import Application
from navkit.events import KeyEvent
from navkit.reactive import effect, reactive
from navkit.widget import Widget
from navigator.testing import FakeTerminal, run_app


class Viewer(Widget):
    path: str = reactive("")
    title: str = reactive("")

    def mounted(self):
        # In mounted(), not __init__: remove() disposes a widget's effects.
        effect(self, Viewer._retitle)

    def _retitle(self):
        self.title = f"View: {self.path or 'nothing'}"

    async def on_key(self, event):
        self.path = "/etc/hosts"
        return True


viewer = Viewer()
run_app(Application(viewer, terminal=FakeTerminal()), [KeyEvent("enter")])
assert viewer.title == "View: /etc/hosts"
```

**Efekty należą do `mounted()`** w każdym widżecie, który może zostać usunięty i wstawiony z powrotem:
[`remove()`](../../reference/navkit/widget.md#widgetremove) usuwa efekty całego poddrzewa, a wstawiony z powrotem
widżet jest montowany ponownie. `effect()` zwraca uchwyt, którego `dispose()` zatrzymuje go wcześniej.

[`peek(obj, Class.attr)`](../../reference/navkit/reactive.md#peek) pozwala odczytać wartość wewnątrz efektu bez
uzależniania się od niej -- zwykle atrybut, który efekt zaraz przypisze.

## Testowanie bez aplikacji

Gdy żadna pętla nie działa, nic nie wykonuje zakolejkowanych efektów. Test, który zmienia model bezpośrednio, wywołuje
[`settle()`](../../reference/navigator/testing.md#settle) przed sprawdzeniem.

<!-- test -->
```python
from navkit.reactive import effect, reactive
from navigator.testing import settle


class Model:
    query: str = reactive("")


model = Model()
searches = []
effect(model, lambda m: searches.append(m.query))
model.query = "*.py"
assert searches == [""]  # queued, not run
settle()
assert searches == ["", "*.py"]
```
