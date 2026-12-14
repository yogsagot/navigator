<!-- source: f217fd9d443a -->
# WindowStrip

[Desktop](desktop.md)-työpöydän ikkunat yhdellä rivillä numeroittain, päällimmäinen merkittynä; napsautus ikkunaan
tuo sen eteen, ja hiiren rulla askeltaa niiden läpi. Navigator sijoittaa sen valikkorivinsä oikeaan päähän. Se ei
piirrä mitään, kun ikkunoita on alle kaksi, koska yksi ei ole koskaan näkymättömissä.

![Valikkorivi, jonka oikeassa päässä on ikkunarivi, kolmen ikkunan yllä](../../en/widgets/shots/window-strip.svg)

## Merkintäkielellä

```nml
from navml.widgets.desktop import Desktop
from navml.widgets.menu.menu_bar import MenuBar
from navml.widgets.window_strip import WindowStrip

#: A menu bar over a desktop, the windows listed at the bar's right end.
Screen:
    Desktop:
        id: desktop
        y: 1
        anchors:
            left: 0
            right: 0
            bottom: 0

    MenuBar:
        id: menu
        y: 0
        height: 1
        anchors:
            left: 0
            right: 0

    WindowStrip:
        desktop: desktop
        labels: True
        align: "right"
        y: 0
        height: 1
        anchors:
            left: 10
            right: 1
```

Ikkunarivi tulee valikkorivin jälkeen, jotta se piirtyy sen päälle.

## Pythonilla

<!-- shot: 60x12 -->
```python
from navkit.widget import Widget
from navml.widgets import Desktop, Window
from navml.widgets.menu.menu_bar import MenuBar
from navml.widgets.window_strip import WindowStrip


def example() -> Widget:
    screen = Widget()
    desktop = Desktop(parent=screen)
    desktop.pin_rect(0, 1, 60, 11)
    for k, title in enumerate(("Notes", "Log", "Bookmarks")):
        desktop.open(Window(title=title, x=2 + 6 * k, y=1 + 2 * k, width=30, height=6))
    bar = MenuBar(parent=screen)
    bar.pin_rect(0, 0, 60, 1)
    bar.add_submenu("~F~ile")
    # Bound, not assigned: a plain parent lays an assigned rectangle out to its own size.
    strip = WindowStrip(parent=screen)
    strip.pin_rect(10, 0, 49, 1)
    strip.desktop = desktop
    strip.labels = True
    strip.align = "right"
    return screen
```

## Ominaisuudet

| Ominaisuus | Oletus | Mikä se on |
|---|---|---|
| `desktop` | `None` | Työpöytä, jonka ikkunat luetellaan. |
| `labels` | `False` | Onko sirussa numeronsa jälkeen ikkunan `short_name()`. |
| `align` | `"left"` | Kumpaan leveytensä päähän sirut asettuvat: `"left"` tai `"right"`. |

Leveyteen liian pitkät nimet lyhennetään tasaisesti pelkkiin numeroihin asti; mikä ei vieläkään mahdu, lasketaan
loppuun muodossa `+3`. Sirun työkaluvihje on sen ikkunan koko nimi ja näppäin, joka tuo sen eteen.

Sen osat tyylitiedostolle: `WindowStrip::chip` ja `WindowStrip::number`, kummallakin `:selected` päällimmäiselle
ikkunalle.

## Tapahtumat ja näppäimet

Se ei ota näppäimiä. Napsautus siruun aktivoi tuon ikkunan; hiiren rulla ikkunarivin päällä tuo eteen seuraavan tai
edellisen numeron, viimeisestä ympäri ensimmäiseen.

## Katso myös

- [`WindowStrip` kirjastoviitteessä](../../../reference/navml/widgets/window_strip/window_strip.md#windowstrip)
- [Desktop](desktop.md), [Window](window.md), [WindowList](window-list.md)
- [Ikkunat ja valikot](../10-windows-and-menus.md)
