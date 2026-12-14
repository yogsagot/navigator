<!-- source: 1c0cf3dcafd1 -->
# Desktop

Sloj na kojem žive prozori: `TDeskTop` iz Turbo Visiona, bez njegove pozadine. Vodi redoslijed prozora (gornji ima
tipkovnicu), numerira ih od 1 do 9 i izvodi naredbe prozora: uvećanje, sljedeći, zatvaranje, popločavanje, kaskadno
slaganje, popis. Radna površina sama ništa ne iscrtava, pa se između prozora vidi ono što je iza nje; ovdje je to
uzorak radne površine DOS Navigatora.

![Dva prozora koji se preklapaju na radnoj površini, drugi gore i aktivan](../../en/widgets/shots/desktop.svg)

## U označavanju

Prozori deklarirani kao djeca radne površine na njoj su od početka, numerirani redom; posljednji je gore. Njihovi
pravokutnici su stanje koje korisnik mijenja, pa se zadaju s `=`, nikad se ne vežu.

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

Postavite radnu površinu ondje kamo prozori smiju ići, obično tako da ispunjava pojas između trake izbornika i trake
tipki; njezinu veličinu veže onaj tko je postavlja, a svaki se prozor vraća na nju kad se ona smanji.

## U Pythonu

`open()` dodaje prozor na vrh, numerira ga i daje mu tipkovnicu:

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

Zatim, dok aplikacija radi:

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

## Svojstva i metode

| Naziv | Što je |
|---|---|
| `active_window` | Gornji prozor, koji ima tipkovnicu; `None` na praznoj radnoj površini. Reaktivno. |
| `open_windows` | Prozori redom kojim su došli, n-torka koja se zamjenjuje kad se neki otvori ili zatvori. Reaktivno: vežite se na nju da ih nabrojite. |
| `open(window)` | Stavlja prozor na vrh, numerira ga i daje mu tipkovnicu. |
| `activate(window)` | Podiže prozor i vraća mu kontrolu koja je posljednja imala njegovu tipkovnicu. |
| `close_window(window)` | Uklanja prozor; aktivira se sljedeći, a brojevi se zbijaju. |
| `windows()` | Prozori, odozdo prema gore. |
| `window_numbered(n)` | Prozor s brojem *n*, ako postoji. |
| `next_window()`, `previous_window()` | Aktivira sljedeći ili prethodni prozor. |
| `tile()`, `cascade()`, `close_all()` | *Prozor > Popločaj*, *Kaskadno* i *Zatvori sve* DOS Navigatora. |

## Događaji i tipke

| Događaj | Kada |
|---|---|
| `OpenedEvent` | Prozor je otvoren dok aplikacija radi. |
| `EmptiedEvent` | Zatvoren je posljednji prozor. |

| Tipka | Što radi |
|---|---|
| Ctrl+F5 | Mijenja veličinu ili pomiče aktivni prozor |
| Alt+Z | Uvećava aktivni prozor |
| F9, Shift+F9 | Sljedeći ili prethodni prozor |
| Ctrl+F4 | Zatvara aktivni prozor |
| Alt+0, Win+0 | Popis prozora |
| Win+1 .. Win+9, Alt+Shift+F1 .. F9 | Prozor s tim brojem |

Tipke stižu do radne površine nakon djece aktivnog prozora, pa prozor neku može uzeti za sebe.

## Vidi također

- [`Desktop` u referentnom priručniku knjižnice](../../../reference/navml/widgets/desktop/desktop.md#desktop)
- [Window](window.md), [WindowList](window-list.md), [WindowStrip](window-strip.md),
  [WindowManagerDialog](window-manager-dialog.md)
- [Prozori i izbornici](../10-windows-and-menus.md)
