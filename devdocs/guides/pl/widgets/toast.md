<!-- source: 4c2eabd8dc21 -->
# Toast

Przelotna wiadomość: małe okienko w ramce, które mówi, że coś się stało, że skończyło się kopiowanie w tle, i znika
samo po kilku sekundach albo po kliknięciu. Nigdy nie przejmuje klawiatury i nie czeka na odpowiedź; do tego służy
[Dialog](dialog.md).

![Powiadomienie (toast) z tytułem Copy, mówiące 12 files copied, w prawym dolnym rogu ekranu](../../en/widgets/shots/toast.svg)

## W znacznikach

Powiadomienie powstaje, gdy coś się dzieje, więc wystawia się je z procedury obsługi, a nie deklaruje. Okno może
jednak dać mu własne miejsce:

```nml
from navml.widgets.toast import Toast

#: A board with a toast pinned to its bottom right, shown while there is news.
Board:
    #: The last thing that happened; "" for nothing.
    property news: ""

    Toast:
        id: note
        visible: root.news != ""
        text: root.news
        title: "News"
        seconds: 0.0
        width: self.natural_width
        height: 3
        x: max(0, parent.width - self.width - 1)
        y: max(0, parent.height - 3)
```

`seconds: 0.0` zatrzymuje zadeklarowane powiadomienie na stałe. Takie, które znikło samo, zostałoby usunięte z drzewa
i znacznikom nie zostałoby nic do pokazania następnym razem.

## W Pythonie

<!-- shot: 44x8 -->
```python
from navkit.reactive import bind
from navml.widgets.toast import Toast


def example() -> Toast:
    toast = Toast("12 files copied", title="Copy", seconds=0.0)  # 0: stays up, for the picture
    toast.height = bind(lambda t: 3)            # bound: the root sizes what it holds unless told
    toast.width = bind(lambda t: t.natural_width)
    toast.x = bind(lambda t: max(0, t.parent.width - t.width - 1) if t.parent else 0)
    toast.y = bind(lambda t: max(0, t.parent.height - t.height) if t.parent else 0)
    return toast
```

Dodaje się je do widżetu, nad którym ma się pokazać, zwykle do korzenia: `app.root.add(toast)`. Jego wysokość i
szerokość są wiązane, nie przypisywane, inaczej układ korzenia zrobi je tak duże jak ekran; aby zostało w rogu przy
zmianie rozmiaru, wiąże się też `x` i `y`. Odlicza swoje `seconds` od zamontowania i usuwa się, gdy miną albo gdy
zostanie kliknięte; aby się o tym dowiedzieć, na przykład żeby zsunąć stos powiadomień, podaje się `gone` obiekt
wywoływalny:

```python
from navkit.reactive import bind
from navml.widgets.toast import Toast


def show(root, text):
    toast = Toast(text, title="Done")                # five seconds, then gone
    toast.height = bind(lambda t: 3)
    toast.width = bind(lambda t: t.natural_width)
    toast.x, toast.y = 1, 1
    toast.gone = lambda t: print("gone:", t.text)
    return root.add(toast)
```

`dismiss()` usuwa je od razu.

## Właściwości

| Właściwość | Domyślnie | Co to jest |
|---|---|---|
| `text` | `""` | Co mówi, w jednym wierszu. |
| `title` | `""` | Na górnej krawędzi, jak tytuł okna. |
| `seconds` | `5.0` (`TOAST_SECONDS`) | Jak długo zostaje; `0.0` lub mniej oznacza do kliknięcia. Liczba zmiennoprzecinkowa: `seconds=0` jest odrzucane. |
| `natural_width` | obliczana | Jak szerokie chciałoby być: tekst ze spacją i ramką z każdej strony albo miejsce na tytuł. |
| `gone` | `None` | Wywoływane z powiadomieniem, gdy już zniknie. |

Ma 3 wiersze wysokości. Kliknięcie lewym przyciskiem je zamyka. Jego kolory to te z reguły `Toast` w arkuszu stylów,
w motywach Navigatora te same co podpowiedzi.

## Zobacz też

- [`Toast` w dokumentacji biblioteki](../../../reference/navml/widgets/toast/toast.md#toast)
- [Tooltip](tooltip.md), drugie okienko, które pojawia się i znika samo
- [Dialog](dialog.md) dla komunikatu, który czeka na odpowiedź
