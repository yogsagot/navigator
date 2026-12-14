<!-- source: 7ab097e11283 -->
# Window

Kehystetty ikkuna [Desktop](desktop.md)-työpöydällä, jota käyttäjä voi vetää, muuttaa kooltaan, suurentaa ja sulkea:
Turbo Visionin `TWindow`. Ikkunat ovat päällekkäin; ylin on aktiivinen ja sillä on näppäimistö.

![Ikkuna, jonka otsikko on "Bookmarks" ja jossa on luettelo](../../en/widgets/shots/window.svg)

## Merkintäkielellä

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

Suorakulmio on tilaa: vetäminen, koon muuttaminen ja suurentaminen asettavat `x`-, `y`-, `width`- ja
`height`-ominaisuudet, joten anna niille alkuarvot merkillä `=`, älä koskaan sidontaa.

## Pythonilla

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

Ikkuna näytetään avaamalla se työpöydällä, joka numeroi sen, nostaa sen päällimmäiseksi ja antaa sille näppäimistön:

```python
from navml.widgets import Desktop, Window

desktop = Desktop()
notes = desktop.open(Window(title="Notes", x=2, y=1, width=30, height=10))
notes.move_to(4, 2)       # kept on the desktop
notes.resize_to(36, 12)   # kept above min_width and min_height
notes.toggle_zoom()       # fill the desktop, or go back
notes.close()             # off the desktop; the next one is activated
```

## Ominaisuudet

| Ominaisuus | Oletus | Mikä se on |
|---|---|---|
| `title` | `""` | Näytetään keskitettynä yläreunassa. |
| `number` | `0` | Sen paikka näppäimissä Win+1 .. Win+9 ja ikkunarivillä; työpöytä antaa sen. |
| `closable` | `True` | Piirretäänkö `[■]`-kuvake ja sulkeeko se ikkunan. |
| `zoomable` | `True` | Piirretäänkö `[↑]`-kuvake ja suurentaako kaksoisnapsautus otsikkoon. |
| `resizable` | `True` | Onko oikea alakulma kahva. |
| `tileable` | `True` | Järjestävätkö *Ikkuna > Vierekkäin* ja *Limittäin* sen. |
| `min_width`, `min_height` | `16`, `6` | Pienin koko, johon koon muuttaminen voi sen tehdä. |
| `zoomed` | `False` | Täyttää koko työpöydän; vaihdetaan metodilla `toggle_zoom()`, ei koskaan sidottu. |
| `first_focus` | `None` | Ohjausobjekti, johon näppäimistö siirtyy aina, kun ikkuna tulee aktiiviseksi. |
| `local_menu` | `None` | Valikko, jonka napsautus hiiren oikealla tai Shift+F10 avaa sen päälle; katso [ContextMenu](context-menu.md). |
| `help_topic` | `""` | Mitä F1 näyttää, kun ikkuna on aktiivinen. |

Ikkuna, jolla on jotain menetettävää, palauttaa `True` metodista `must_ask()` ja kysyy metodissa `ask_to_close()`;
sulkemiskuvake, Ctrl+F4, *Sulje kaikki* ja lopettaminen kulkevat niiden kautta.

## Näppäimet

Työpöydän näppäimet vaikuttavat aktiiviseen ikkunaan:

| Näppäin | Mitä se tekee |
|---|---|
| Ctrl+F5 | Koko ja siirto: nuolet siirtävät, Shift+nuolet muuttavat kokoa, Enter säilyttää, Esc peruu |
| Alt+Z | Suurentaa tai palauttaa |
| F9, Shift+F9 | Seuraava tai edellinen ikkuna |
| Ctrl+F4 | Sulkee |
| Alt+0 | Ikkunaluettelo ([WindowManagerDialog](window-manager-dialog.md)) |
| Alt+Shift+F1 .. F9 | Sen numeron ikkuna |

Vetäminen otsikosta siirtää ikkunaa, vetäminen kahvasta muuttaa sen kokoa, napsautus kohtaan `[■]` sulkee sen.

## Katso myös

- [`Window` kirjastoviitteessä](../../../reference/navml/widgets/window/window.md#window)
- [Desktop](desktop.md), [WindowStrip](window-strip.md), [WindowManagerDialog](window-manager-dialog.md)
- [Ikkunat ja valikot](../10-windows-and-menus.md)
