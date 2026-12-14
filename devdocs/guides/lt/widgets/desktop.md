<!-- source: 1c0cf3dcafd1 -->
# Desktop

Sluoksnis, kuriame gyvena langai: Turbo Vision `TDeskTop`, tik be fono. Jis saugo langų tvarką (viršutinis turi
klaviatūrą), numeruoja juos nuo 1 iki 9 ir vykdo langų komandas: išdidinti, kitas, užverti, išklotinė, kaskada,
sąrašas. Darbalaukis pats nieko nepiešia, todėl tarp langų matyti tai, kas yra už jo; čia tai DOS Navigator
darbalaukio raštas.

![Du vienas kitą dengiantys langai darbalaukyje, antrasis viršuje ir aktyvus](../../en/widgets/shots/desktop.svg)

## Žymėjime

Langai, aprašyti kaip darbalaukio vaikai, yra jame nuo pat pradžių ir sunumeruoti iš eilės; paskutinis yra viršuje.
Jų stačiakampiai yra būsena, kurią keičia naudotojas, todėl jie nurodomi su `=` ir niekada nesusiejami.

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

Darbalaukį padėkite ten, kur gali būti langai, paprastai užpildydami juostą tarp meniu juostos ir klavišų juostos;
jo dydį susieja tas, kas jį padeda, o kai jis sumažėja, kiekvienas langas grąžinamas atgal į jį.

## Python kalba

`open()` prideda langą viršuje, jį sunumeruoja ir atiduoda jam klaviatūrą:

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

Tada, kai programa veikia:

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

## Savybės ir metodai

| Pavadinimas | Kas tai yra |
|---|---|
| `active_window` | Viršutinis langas, turintis klaviatūrą; tuščiame darbalaukyje `None`. Reaktyvi. |
| `open_windows` | Langai ta tvarka, kuria jie atsirado; kortežas, pakeičiamas, kai langas atveriamas ar užveriamas. Reaktyvi: susiekite su ja, kad juos išvardytumėte. |
| `open(window)` | Padeda langą viršuje, jį sunumeruoja ir atiduoda jam klaviatūrą. |
| `activate(window)` | Iškelia langą ir grąžina jam valdymo elementą, kuris paskutinis turėjo jo klaviatūrą. |
| `close_window(window)` | Pašalina langą; suaktyvinamas kitas, o numeriai susiglaudžia. |
| `windows()` | Langai iš apačios į viršų. |
| `window_numbered(n)` | Langas numeriu *n*, jei toks yra. |
| `next_window()`, `previous_window()` | Suaktyvina kitą arba ankstesnį langą. |
| `tile()`, `cascade()`, `close_all()` | DOS Navigator *Langas > Išklotinė*, *Kaskada* ir *Užverti visus*. |

## Įvykiai ir klavišai

| Įvykis | Kada |
|---|---|
| `OpenedEvent` | Programai veikiant buvo atvertas langas. |
| `EmptiedEvent` | Buvo užvertas paskutinis langas. |

| Klavišas | Ką jis daro |
|---|---|
| Ctrl+F5 | Keičia aktyvaus lango dydį arba jį perkelia |
| Alt+Z | Išdidina aktyvų langą |
| F9, Shift+F9 | Kitas arba ankstesnis langas |
| Ctrl+F4 | Užveria aktyvų langą |
| Alt+0, Win+0 | Langų sąrašas |
| Win+1 .. Win+9, Alt+Shift+F1 .. F9 | To numerio langas |

Klavišai pasiekia darbalaukį po aktyvaus lango vaikų, todėl langas gali kurį nors klavišą pasilikti sau.

## Taip pat žr.

- [`Desktop` bibliotekos žinyne](../../../reference/navml/widgets/desktop/desktop.md#desktop)
- [Window](window.md), [WindowList](window-list.md), [WindowStrip](window-strip.md),
  [WindowManagerDialog](window-manager-dialog.md)
- [Langai ir meniu](../10-windows-and-menus.md)
