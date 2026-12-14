<!-- source: 1c0cf3dcafd1 -->
# Desktop

Plast, na kateri živijo okna: `TDeskTop` iz Turbo Visiona, brez njegovega ozadja. Vodi vrstni red oken (zgornje ima
tipkovnico), jih oštevilči od 1 do 9 in izvaja ukaze za okna: povečanje, naslednje, zapiranje, tlakovanje, kaskadna
razporeditev, seznam. Namizje samo ne izriše ničesar, zato se med okni vidi, kar je za njim; tu je to vzorec namizja
DOS Navigatorja.

![Dve prekrivajoči se okni na namizju, drugo zgoraj in dejavno](../../en/widgets/shots/desktop.svg)

## V oznakah

Okna, deklarirana kot otroci namizja, so na njem od začetka, oštevilčena po vrsti; zadnje je zgoraj. Njihovi
pravokotniki so stanje, ki ga spreminja uporabnik, zato so podani z `=`, nikoli vezani.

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

Namizje postavite tja, kamor smejo okna, običajno tako, da zapolni pas med menijsko vrstico in vrstico tipk; njegovo
velikost veže tisti, ki ga postavi, in ko se skrči, se vsako okno potegne nazaj nanj.

## V Pythonu

`open()` doda okno na vrh, ga oštevilči in mu da tipkovnico:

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

Nato, ko aplikacija teče:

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

## Lastnosti in metode

| Ime | Kaj je |
|---|---|
| `active_window` | Zgornje okno, ki ima tipkovnico; `None` na praznem namizju. Reaktivna. |
| `open_windows` | Okna v vrstnem redu, v katerem so prišla, terka, ki se zamenja, ko se kakšno odpre ali zapre. Reaktivna: vežite se nanjo, da jih navedete. |
| `open(window)` | Postavi okno na vrh, ga oštevilči in mu da tipkovnico. |
| `activate(window)` | Dvigne okno in mu vrne kontrolnik, ki je zadnji imel njegovo tipkovnico. |
| `close_window(window)` | Odstrani okno; aktivira se naslednje, številke se strnejo. |
| `windows()` | Okna, od spodnjega do zgornjega. |
| `window_numbered(n)` | Okno s številko *n*, če obstaja. |
| `next_window()`, `previous_window()` | Aktivira naslednje ali prejšnje okno. |
| `tile()`, `cascade()`, `close_all()` | *Okno > Tlakuj*, *Kaskadno* in *Zapri vse* iz DOS Navigatorja. |

## Dogodki in tipke

| Dogodek | Kdaj |
|---|---|
| `OpenedEvent` | Okno se je odprlo, medtem ko aplikacija teče. |
| `EmptiedEvent` | Zaprlo se je zadnje okno. |

| Tipka | Kaj naredi |
|---|---|
| Ctrl+F5 | Spremeni velikost ali premakne dejavno okno |
| Alt+Z | Poveča dejavno okno |
| F9, Shift+F9 | Naslednje ali prejšnje okno |
| Ctrl+F4 | Zapre dejavno okno |
| Alt+0, Win+0 | Seznam oken |
| Win+1 .. Win+9, Alt+Shift+F1 .. F9 | Okno s to številko |

Tipke pridejo do namizja za otroki dejavnega okna, zato si okno lahko katero vzame zase.

## Glejte tudi

- [`Desktop` v referenčnem priročniku knjižnice](../../../reference/navml/widgets/desktop/desktop.md#desktop)
- [Window](window.md), [WindowList](window-list.md), [WindowStrip](window-strip.md),
  [WindowManagerDialog](window-manager-dialog.md)
- [Okna in meniji](../10-windows-and-menus.md)
