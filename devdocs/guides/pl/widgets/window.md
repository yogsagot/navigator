<!-- source: 7ab097e11283 -->
# Window

Okno w ramce na [Desktop](desktop.md), które użytkownik może przeciągać, zmieniać jego rozmiar, powiększać i zamykać:
`TWindow` z Turbo Vision. Okna nachodzą na siebie; najwyższe jest aktywne i ma klawiaturę.

![Okno zatytułowane „Bookmarks” z listą](../../en/widgets/shots/window.svg)

## W znacznikach

```nml
from navml.commands import CloseWindow
from navml.widgets.dialog.list_viewer import ListViewer
from navml.widgets.window import Window

#: A list of bookmarks, in a window of its own.
BookmarkWindow(Window):
    title: "Bookmarks"
    help_topic: "bookmarks.md"
    x = 10
    y = 3
    width = 40
    height = 12
    min_width: 24
    first_focus: list

    keys:
        escape: CloseWindow

    ListViewer:
        id: list
        framed: False
        anchors:
            fill: 1
```

Prostokąt to stan: przeciągnięcie, zmiana rozmiaru i powiększenie przypisują `x`, `y`, `width` i `height`, więc
wartości początkowe nadaje się im przez `=`, nigdy wiązaniem.

## W Pythonie

<!-- shot: 50x12 -->
```python
from navml.widgets.dialog.list_viewer import ListViewer
from navml.widgets.window import Window


def example() -> Window:
    window = Window(title="Bookmarks", x=5, y=1, width=40, height=10, min_width=24)
    places = ListViewer(parent=window, framed=False)
    places.pin_edges(left=1, right=1, top=1, bottom=1)   # markup's `anchors: fill: 1`
    places.items = ["/home/user", "/etc", "/var/log", "/srv/backup", "/tmp"]
    window.first_focus = places
    return window
```

Okno pokazuje się, otwierając je na pulpicie, który nadaje mu numer, umieszcza je na wierzchu i daje mu klawiaturę:

```python
from navml.widgets import Desktop, Window

desktop = Desktop()
notes = desktop.open(Window(title="Notes", x=2, y=1, width=30, height=10))
notes.move_to(4, 2)       # kept on the desktop
notes.resize_to(36, 12)   # kept above min_width and min_height
notes.toggle_zoom()       # fill the desktop, or go back
notes.close()             # off the desktop; the next one is activated
```

## Właściwości

| Właściwość | Domyślnie | Co to jest |
|---|---|---|
| `title` | `""` | Wyświetlany pośrodku górnej krawędzi. |
| `number` | `0` | Jego miejsce w Win+1 .. Win+9 i na pasku okien; nadaje go pulpit. |
| `closable` | `True` | Czy rysowana jest ikona `[■]`, która je zamyka. |
| `zoomable` | `True` | Czy rysowana jest ikona `[↑]`, a dwuklik na tytule powiększa. |
| `resizable` | `True` | Czy prawy dolny róg jest uchwytem. |
| `tileable` | `True` | Czy Okno > Sąsiadująco i Kaskada je układają. |
| `min_width`, `min_height` | `16`, `6` | Najmniejszy rozmiar, do jakiego może je zmniejszyć zmiana rozmiaru. |
| `zoomed` | `False` | Wypełnia cały pulpit; przełączane przez `toggle_zoom()`, nigdy wiązane. |
| `first_focus` | `None` | Kontrolka, do której trafia klawiatura, ilekroć okno staje się aktywne. |
| `local_menu` | `None` | Menu, które otwiera nad nim kliknięcie prawym przyciskiem lub Shift+F10; zob. [ContextMenu](context-menu.md). |
| `help_topic` | `""` | Co pokazuje F1, gdy okno jest aktywne. |

Okno, które ma coś do stracenia, zwraca `True` z `must_ask()` i pyta w `ask_to_close()`; przechodzą przez nie ikona
zamykania, Ctrl+F4, Zamknij wszystkie i wyjście z programu.

## Klawisze

Klawisze pulpitu działają na aktywne okno:

| Klawisz | Co robi |
|---|---|
| Ctrl+F5 | Rozmiar i położenie: strzałki przesuwają, Shift+strzałki zmieniają rozmiar, Enter zatwierdza, Esc cofa |
| Alt+Z | Powiększa albo przywraca rozmiar |
| F9, Shift+F9 | Następne lub poprzednie okno |
| Ctrl+F4 | Zamyka |
| Alt+0 | Lista okien ([WindowManagerDialog](window-manager-dialog.md)) |
| Alt+Shift+F1 .. F9 | Okno o tym numerze |

Przeciągnięcie tytułu przesuwa okno, przeciągnięcie uchwytu zmienia jego rozmiar, kliknięcie `[■]` je zamyka.

## Zobacz też

- [`Window` w dokumentacji biblioteki](../../../reference/navml/widgets/window/window.md#window)
- [Desktop](desktop.md), [WindowStrip](window-strip.md), [WindowManagerDialog](window-manager-dialog.md)
- [Okna i menu](../10-windows-and-menus.md)
