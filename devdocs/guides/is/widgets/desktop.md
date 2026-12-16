<!-- source: 1c0cf3dcafd1 -->
# Desktop

Lagið sem gluggarnir búa á: `TDeskTop` úr Turbo Vision, án bakgrunns hans. Það heldur utan um röð glugganna (sá efsti
hefur lyklaborðið), númerar þá frá 1 til 9 og keyrir gluggaskipanirnar: stækka, næsti, loka, flísa, stalla, listann.
Skjáborð teiknar ekkert sjálft, svo að það sem er fyrir aftan það sést á milli glugganna; hér er það skjáborðsmynstur
DOS Navigator.

![Tveir gluggar sem skarast á skjáborði, sá seinni efst og virkur](../../en/widgets/shots/desktop.svg)

## Í ívafi

Gluggar sem eru lýstir sem börn skjáborðs eru á því frá upphafi, númeraðir í röð; sá síðasti er efst. Rétthyrningar
þeirra eru staða sem notandinn breytir, svo að þeir eru gefnir með `=`, aldrei bundnir.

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

Settu skjáborðið þar sem gluggarnir mega vera, yfirleitt þannig að það fylli bilið milli valmyndastiku og
lyklastiku; stærð þess bindur sá sem staðsetur það, og hver gluggi er dreginn aftur inn á það þegar það minnkar.

## Í Python

`open()` bætir glugga við efst, númerar hann og gefur honum lyklaborðið:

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

Síðan, meðan forritið keyrir:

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

## Eiginleikar og aðferðir

| Nafn | Hvað það er |
|---|---|
| `active_window` | Efsti glugginn, sem hefur lyklaborðið; `None` á tómu skjáborði. Hvarfgjarnt. |
| `open_windows` | Gluggarnir í þeirri röð sem þeir komu, túpla sem er skipt út þegar einn opnast eða lokast. Hvarfgjarnt: bindu við það til að telja þá upp. |
| `open(window)` | Setja glugga efst, númera hann og gefa honum lyklaborðið. |
| `activate(window)` | Lyfta glugga og gefa honum aftur stýringuna sem síðast hafði lyklaborð hans. |
| `close_window(window)` | Taka glugga burt; sá næsti verður virkur og númerin þéttast. |
| `windows()` | Gluggarnir, neðan frá og upp. |
| `window_numbered(n)` | Glugginn með númerið *n*, ef hann er til. |
| `next_window()`, `previous_window()` | Gera næsta eða fyrri glugga virkan. |
| `tile()`, `cascade()`, `close_all()` | *Gluggi > Flísa*, *Stalla* og *Loka öllum* í DOS Navigator. |

## Atburðir og lyklar

| Atburður | Hvenær |
|---|---|
| `OpenedEvent` | Gluggi var opnaður meðan forritið keyrir. |
| `EmptiedEvent` | Síðasta glugganum var lokað. |

| Lykill | Hvað hann gerir |
|---|---|
| Ctrl+F5 | Breyta stærð virka gluggans eða færa hann |
| Alt+Z | Stækka virka gluggann |
| F9, Shift+F9 | Næsti eða fyrri gluggi |
| Ctrl+F4 | Loka virka glugganum |
| Alt+0, Win+0 | Listi glugganna |
| Win+1 .. Win+9, Alt+Shift+F1 .. F9 | Glugginn með því númeri |

Lyklarnir berast skjáborðinu á eftir börnum virka gluggans, svo að gluggi getur tekið lykil til sín.

## Sjá einnig

- [`Desktop` í uppflettiriti forritasafns](../../../reference/navml/widgets/desktop/desktop.md#desktop)
- [Window](window.md), [WindowList](window-list.md), [WindowStrip](window-strip.md),
  [WindowManagerDialog](window-manager-dialog.md)
- [Gluggar og valmyndir](../10-windows-and-menus.md)
