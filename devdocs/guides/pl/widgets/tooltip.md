<!-- source: 9c2100ae9b4a -->
# Tooltip

Okienko, w którym pokazuje się `tooltip` widżetu: navkit wystawia je obok wskaźnika, gdy mysz zatrzyma się na
widżecie, który ją ma, i zdejmuje je przy następnym wejściu. Shift+F11 pokazuje podpowiedź tego miejsca, w którym jest
klawiatura, dla terminala, który nie zgłasza zatrzymanego wskaźnika, i dla każdego, kto nie sięga po mysz. Tekst
podaje programista; okienko tworzy aplikacja.

![Okno dialogowe z drugim polem wyboru w fokusie i jego podpowiedzią (tooltip) pokazaną pod nim](../../en/widgets/shots/tooltip.svg)

## W znacznikach

`tooltip` jest właściwością każdego widżetu, więc to jeden wiersz w miejscu, gdzie widżet jest zadeklarowany:

```nml
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog

#: Copy's options, each explained by a tooltip.
CopyOptions(Dialog):
    modal_width: 40
    modal_height: 9
    title: "Copy"
    buttons: "ok"

    CheckBoxes:
        x: 3
        y: 2
        width: 34
        height: 2
        items: ["~K~eep dates", "Copy ~a~ccess rights"]
        tooltips: ["The copy gets the original's times", "Owner, group and mode as the original's"]
        tooltip: "How the copies are made"
```

Klaster przyjmuje po jednej podpowiedzi na element (`tooltips`); element bez niej pokazuje własny `tooltip` klastra.
Widżet bez podpowiedzi pokazuje to, co mówi najbliższy przodek, który ją ma.

## W Pythonie

<!-- shot: 60x11 -->
```python
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog


def example() -> Dialog:
    dialog = Dialog(title="Copy", buttons="ok", modal_width=40, modal_height=9)
    options = CheckBoxes(parent=dialog, x=3, y=2, width=34, height=2,
                         items=["~K~eep dates", "Copy ~a~ccess rights"])
    options.tooltips = ["The copy gets the original's times", "Owner, group and mode as the original's"]
    options.tooltip = "How the copies are made"
    return dialog
```

Obrazek to Shift+F11 naciśnięty na drugim polu wyboru: `app.show_focus_tooltip()` robi to samo z kodu. Widżet, który
rysuje kilka rzeczy, odpowiada według miejsca, przesłaniając `tooltip_at(x, y)`, a przez `tooltip_anchor()` mówi,
w którym z nich jest klawiatura:

```python
from navkit.widget import Widget


class Ruler(Widget):
    def tooltip_at(self, x: int, y: int) -> str:
        return f"Column {x + 1}"

    def tooltip_anchor(self) -> tuple[int, int]:
        return (0, 0)
```

## Klawisze w podpowiedzi

Zwykły napis jest pokazywany tak, jak jest, razem z tyldami, więc ścieżki nigdy nie trzeba zabezpieczać. Aby wyróżnić
klawisz kolorem `key` podpowiedzi, tekst buduje się przez `with_keys`, który robi z niego `Markup`:

```python
from navkit.tooltip import lines, plain, with_keys

text = with_keys("Close the window", "Ctrl-F4")
assert plain(text) == "Close the window (Ctrl-F4)"
both = lines(text, "Nothing to close")      # a line each
assert plain(both) == "Close the window (Ctrl-F4)\nNothing to close"
```

## Właściwości

| Na każdym widżecie | Co to jest |
|---|---|
| `tooltip` | Co pokazuje zatrzymana na nim mysz; `""`, gdy nic. |
| `tooltip_passes` | Czy, nie mając własnej, pozwala odpowiedzieć przodkom. `False` na pasku przewijania listy. |
| `tooltip_at(x, y)` | Podpowiedź w punkcie, we własnych współrzędnych: `tooltip`, o ile nie przesłonięto. |
| `tooltip_anchor()` | Gdzie w nim jest klawiatura, dla Shift+F11: karetka, w przeciwnym razie róg. |

| Na aplikacji | Co to jest |
|---|---|
| `tooltip_delay` | Ile milisekund wskaźnik musi stać, zanim pokaże się okienko. |
| `show_focus_tooltip()` | Pokazuje teraz podpowiedź klawiatury; `False`, gdy jej nie ma. |

Sam widżet `Tooltip` ma `text` (wiersz na każde `\n`) i `anchor`, komórkę wskaźnika. Umieszcza się o komórkę niżej i na
prawo od kotwicy albo na lewo lub powyżej niej, gdy wyszłoby za krawędź, i zawija wiersze szersze niż ekran. Jego
część `::key` koloruje klawisze nazwane w `Markup`.

## Zobacz też

- [`Tooltip` w dokumentacji biblioteki](../../../reference/navkit/tooltip.md#tooltip)
- [Toast](toast.md), okienko, które znika samo
- [Widget](widget.md), gdzie zadeklarowano `tooltip`
