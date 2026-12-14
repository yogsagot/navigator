<!-- source: 1c0cf3dcafd1 -->
# Desktop

Warstwa, na której żyją okna: `TDeskTop` z Turbo Vision, bez jego tła. Pamięta kolejność okien (górne ma klawiaturę),
numeruje je od 1 do 9 i wykonuje polecenia okien: powiększenie, następne, zamknięcie, ułożenie sąsiadująco,
kaskadowo, lista. Pulpit sam niczego nie rysuje, więc między oknami widać to, co jest za nim; tutaj jest to wzór
pulpitu DOS Navigatora.

![Dwa nakładające się okna na pulpicie, drugie na wierzchu i aktywne](../../en/widgets/shots/desktop.svg)

## W znacznikach

Okna zadeklarowane jako dzieci pulpitu są na nim od początku, ponumerowane po kolei; ostatnie jest na wierzchu. Ich
prostokąty to stan zmieniany przez użytkownika, więc podaje się je przez `=`, nigdy nie wiąże.

```nml
from navml.widgets.desktop import Desktop
from navml.widgets.dialog.list_viewer import ListViewer
from navml.widgets.window import Window

#: Two windows to start with.
Workspace(Desktop):
    Window:
        id: folders
        title: "Folders"
        x = 2
        y = 1
        width = 26
        height = 9

        ListViewer:
            items: ["bin", "docs", "src", "tests"]
            framed: False
            anchors:
                fill: 1

    Window:
        id: notes
        title: "Notes"
        x = 18
        y = 4
        width = 34
        height = 10

        ListViewer:
            items: ["Release on Friday", "Answer the mail", "Back up /srv"]
            framed: False
            anchors:
                fill: 1
```

Pulpit umieszcza się tam, gdzie mogą trafić okna, zwykle wypełniając pas między paskiem menu a paskiem klawiszy; jego
rozmiar wiąże ten, kto go umieszcza, a każde okno zostaje na niego ściągnięte, gdy się zmniejsza.

## W Pythonie

`open()` dodaje okno na wierzch, numeruje je i daje mu klawiaturę:

<!-- shot: 56x16 -->
```python
from navml.widgets.desktop import Desktop
from navml.widgets.dialog.list_viewer import ListViewer
from navml.widgets.window import Window


def example() -> Desktop:
    desktop = Desktop(width=56, height=16)
    for title, x, y, items in (("Folders", 2, 1, ["bin", "docs", "src", "tests"]),
                               ("Notes", 18, 4, ["Release on Friday", "Answer the mail", "Back up /srv"])):
        window = Window(title=title, x=x, y=y, width=34 if title == "Notes" else 26, height=10)
        lines = ListViewer(parent=window, items=items, framed=False)
        lines.pin_edges(left=1, top=1, right=1, bottom=1)
        desktop.open(window)
    return desktop
```

Następnie, przy działającej aplikacji:

```python
from navml.widgets.desktop import Desktop
from navml.widgets.window import Window

desktop = Desktop()
notes = desktop.open(Window(title="Notes", x=2, y=1, width=30, height=10))
log = desktop.open(Window(title="Log", x=10, y=4, width=30, height=10))
desktop.active_window          # log: the last opened is on top
desktop.activate(notes)        # bring it forward, with the control that had its keyboard
desktop.window_numbered(1)     # notes: Win+1, or Alt+Shift+F1
desktop.tile()                 # Window > Tile; also cascade() and close_all()
```

## Właściwości i metody

| Nazwa | Co to jest |
|---|---|
| `active_window` | Górne okno, które ma klawiaturę; `None` na pustym pulpicie. Reaktywna. |
| `open_windows` | Okna w kolejności pojawienia się, krotka zastępowana, gdy któreś się otwiera lub zamyka. Reaktywna: można się z nią powiązać, aby je wyliczyć. |
| `open(window)` | Kładzie okno na wierzch, numeruje je i daje mu klawiaturę. |
| `activate(window)` | Podnosi okno i oddaje klawiaturę kontrolce, która miała ją ostatnio. |
| `close_window(window)` | Zdejmuje okno; aktywowane jest następne, a numery się zsuwają. |
| `windows()` | Okna, od dołu do góry. |
| `window_numbered(n)` | Okno o numerze *n*, jeśli jest. |
| `next_window()`, `previous_window()` | Aktywuje następne lub poprzednie okno. |
| `tile()`, `cascade()`, `close_all()` | *Okno > Sąsiadująco*, *Kaskada* i *Zamknij wszystkie* z DOS Navigatora. |

## Zdarzenia i klawisze

| Zdarzenie | Kiedy |
|---|---|
| `OpenedEvent` | Okno zostało otwarte w trakcie działania aplikacji. |
| `EmptiedEvent` | Zamknięto ostatnie okno. |

| Klawisz | Co robi |
|---|---|
| Ctrl+F5 | Zmienia rozmiar lub położenie aktywnego okna |
| Alt+Z | Powiększa aktywne okno |
| F9, Shift+F9 | Następne lub poprzednie okno |
| Ctrl+F4 | Zamyka aktywne okno |
| Alt+0, Win+0 | Lista okien |
| Win+1 .. Win+9, Alt+Shift+F1 .. F9 | Okno o tym numerze |

Klawisze docierają do pulpitu po dzieciach aktywnego okna, więc okno może zatrzymać któryś dla siebie.

## Zobacz też

- [`Desktop` w dokumentacji biblioteki](../../../reference/navml/widgets/desktop/desktop.md#desktop)
- [Window](window.md), [WindowList](window-list.md), [WindowStrip](window-strip.md),
  [WindowManagerDialog](window-manager-dialog.md)
- [Okna i menu](../10-windows-and-menus.md)
