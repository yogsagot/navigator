<!-- source: a743ccc0260b -->
# Modal

Nieruchome, wyśrodkowane okienko w ramce, które przejmuje całe wejście, dopóki się nie zamknie: ramka, tytuł i ikona
zamykania, które ma każdy [Dialog](dialog.md), bez przycisków i odpowiedzi. Służy do okienka, które coś pokazuje i jest
zdejmowane przez kod, jak „proszę czekać”; do wszystkiego, co o coś pyta, służy `Dialog`.

![Okienko modalne z informacją, że czyta katalog](../../en/widgets/shots/modal.svg)

## W znacznikach

```nml
from navml.widgets.dialog.modal import Modal
from navml.widgets.dialog.static_text import StaticText

#: Shown while a long read runs; taken down by code.
WaitBox(Modal):
    modal_width: 40
    modal_height: 6
    title: "Please wait"
    closable: False

    StaticText:
        x: 2
        y: 2
        anchors:
            right: 2
        text: "Reading /usr/share..."
```

Rozmiar jest powiązany z `modal_width` i `modal_height`, a okienko jest wyśrodkowane: należy ustawiać te dwie
właściwości, nigdy `width` i `height`, bo inaczej okienko po pokazaniu rozciągnie się na cały ekran.

## W Pythonie

<!-- shot: 50x10 -->
```python
from navml.widgets.dialog.modal import Modal
from navml.widgets.dialog.static_text import StaticText


def example() -> Modal:
    box = Modal(title="Please wait", modal_width=40, modal_height=6, closable=False)
    StaticText(parent=box, x=2, y=2, width=36, text="Reading /usr/share...")
    return box
```

Okno modalne nie ma `execute()`: wyświetla się je przez `overlay()` aplikacji i zdejmuje przez `close()`. Klawisze
i kliknięcia poza nim do niczego nie docierają, dopóki jest wyświetlone, a po jego zamknięciu fokus wraca tam, gdzie
był.

```python
from navkit.widget import Widget
from navml.widgets.dialog.modal import Modal


class Reader(Widget):
    async def on_read(self, event) -> bool:
        self.wait = self.application.overlay(Modal(title="Please wait", modal_width=40, modal_height=6))
        self.spawn(self._read())
        return True

    async def _read(self) -> None:
        ...                      # the long work, on a thread
        self.wait.close()        # take the box down
```

## Właściwości

| Właściwość | Domyślnie | Co to jest |
|---|---|---|
| `title` | `""` | Wyśrodkowany na górnej krawędzi, ze spacją po obu stronach. |
| `modal_width`, `modal_height` | `50`, `10` | Rozmiar, o który prosi; jest wyśrodkowane. |
| `closable` | `True` | Czy rysowany jest róg `[■]`, a kliknięcie w niego zamyka okienko. |
| `first_focus` | `None` | Kontrolka, do której najpierw trafia klawiatura, albo pierwsza w kolejności tabulacji. |
| `help_topic` | `""` | Co pokazuje F1, gdy klawiatura jest tutaj. |

Właściwości stylu: `border` (domyślnie `double`) oraz części `::title` i `::icon`. Okno modalne rzuca cień.

## Klawisze

| Klawisz | Co robi |
|---|---|
| Alt+litera | Aktywuje kontrolkę, której podpis oznacza tę literę przez `~` |

Tab i Esc należą do [Dialog](dialog.md); samo okno modalne zostawia je swoim kontrolkom.

## Zobacz też

- [`Modal` w dokumentacji biblioteki](../../../reference/navml/widgets/dialog/modal/modal.md#modal)
- [Dialog](dialog.md), [Window](window.md)
- [Okna dialogowe i kontrolki](../09-dialogs-and-controls.md)
