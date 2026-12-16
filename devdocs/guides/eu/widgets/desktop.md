<!-- source: 1c0cf3dcafd1 -->
# Desktop

Leihoak bizi diren geruza: Turbo Vision-en `TDeskTop`, haren atzeko planorik gabe. Leihoen ordena gordetzen du (goikoak du teklatua), 1etik 9ra zenbakitzen ditu, eta leiho-komandoak exekutatzen ditu: handitu, hurrengoa, itxi, lauza, kaskada, zerrenda. Mahaigainak ez du ezer margotzen berak, beraz haren atzean dagoena leihoen artean ikusten da; hemen, DOS Navigator-en mahaigaineko eredua.

![Bi leiho elkarren gainean mahaigain batean, bigarrena gainean eta aktibo](../../en/widgets/shots/desktop.svg)

## Markaketan

Mahaigain baten haur gisa deklaratutako leihoak hasieratik daude haren gainean, ordenan zenbakituta; azkena dago gainean. Haien laukizuzenak erabiltzaileak aldatzen duen egoera dira, beraz `=` bidez ematen dira, inoiz ez lotuta.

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

Jarri mahaigaina leihoak joan daitezkeen tokian, normalean menu-barraren eta tekla-barraren arteko tartea betez; haren tamaina kokatzen duenak lotzen du, eta mahaigaina txikitzen denean leiho guztiak haren gainera ekartzen dira berriro.

## Pythonen

`open()` metodoak leiho bat gehitzen du gainean, zenbakitzen du eta teklatua ematen dio:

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

Gero, aplikazioa martxan dagoela:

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

## Propietateak eta metodoak

| Izena | Zer den |
|---|---|
| `active_window` | Goiko leihoa, teklatua duena; `None` mahaigain hutsean. Erreaktiboa. |
| `open_windows` | Leihoak etorri ziren ordenan: tupla bat, leiho bat ireki edo ixten denean ordezkatzen dena. Erreaktiboa: lotu horri haiek zerrendatzeko. |
| `open(window)` | Leiho bat gainean jartzen du, zenbakitzen du eta teklatua ematen dio. |
| `activate(window)` | Leiho bat goratzen du eta haren teklatua azken aldiz izan zuen kontrola itzultzen dio. |
| `close_window(window)` | Leiho bat kentzen du; hurrengoa aktibatzen da eta zenbakiak elkartu egiten dira. |
| `windows()` | Leihoak, behetik gora. |
| `window_numbered(n)` | *n* zenbakia duen leihoa, baldin badago. |
| `next_window()`, `previous_window()` | Hurrengo edo aurreko leihoa aktibatzen du. |
| `tile()`, `cascade()`, `close_all()` | DOS Navigator-en *Leihoa > Lauza*, *Kaskada* eta *Itxi guztiak*. |

## Gertaerak eta teklak

| Gertaera | Noiz |
|---|---|
| `OpenedEvent` | Leiho bat ireki da aplikazioa martxan dagoela. |
| `EmptiedEvent` | Azken leihoa itxi da. |

| Tekla | Zer egiten duen |
|---|---|
| Ctrl+F5 | Leiho aktiboaren tamaina aldatzen du edo mugitzen du |
| Alt+Z | Leiho aktiboa handitzen du |
| F9, Shift+F9 | Hurrengo edo aurreko leihoa |
| Ctrl+F4 | Leiho aktiboa ixten du |
| Alt+0, Win+0 | Leihoen zerrenda |
| Win+1 .. Win+9, Alt+Shift+F1 .. F9 | Zenbaki hori duen leihoa |

Teklak leiho aktiboaren haurren ondoren iristen dira mahaigainera, beraz leiho batek tekla bat beretzat har dezake.

## Ikusi hauek ere

- [`Desktop` liburutegiaren erreferentzian](../../../reference/navml/widgets/desktop/desktop.md#desktop)
- [Window](window.md), [WindowList](window-list.md), [WindowStrip](window-strip.md),
  [WindowManagerDialog](window-manager-dialog.md)
- [Leihoak eta menuak](../10-windows-and-menus.md)
