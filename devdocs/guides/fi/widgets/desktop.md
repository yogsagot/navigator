<!-- source: 1c0cf3dcafd1 -->
# Desktop

Kerros, jolla ikkunat ovat: Turbo Visionin `TDeskTop` ilman taustaansa. Se pitää kirjaa ikkunoiden järjestyksestä
(päällimmäisellä on näppäimistö), numeroi ne 1–9 ja suorittaa ikkunakomennot: suurenna, seuraava, sulje,
vierekkäin, limittäin, luettelo. Työpöytä ei piirrä itse mitään, joten sen takana oleva näkyy ikkunoiden välissä;
tässä se on DOS Navigatorin työpöytäkuvio.

![Kaksi päällekkäistä ikkunaa työpöydällä, toinen päällimmäisenä ja aktiivisena](../../en/widgets/shots/desktop.svg)

## Merkintäkielellä

Työpöydän lapsiksi esitellyt ikkunat ovat sillä alusta asti, järjestyksessä numeroituina; viimeinen on päällimmäisenä.
Niiden suorakulmiot ovat tilaa, jota käyttäjä muuttaa, joten ne annetaan merkillä `=`, ei koskaan sitoen.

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

Sijoita työpöytä sinne, minne ikkunat saavat mennä, yleensä täyttämään valikkorivin ja näppäinrivin välisen kaistan;
sen koon sitoo se, joka sen sijoittaa, ja jokainen ikkuna vedetään takaisin sen päälle, kun se pienenee.

## Pythonilla

`open()` lisää ikkunan päällimmäiseksi, numeroi sen ja antaa sille näppäimistön:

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

Sitten, sovelluksen ollessa käynnissä:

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

## Ominaisuudet ja metodit

| Nimi | Mikä se on |
|---|---|
| `active_window` | Päällimmäinen ikkuna, jolla on näppäimistö; tyhjällä työpöydällä `None`. Reaktiivinen. |
| `open_windows` | Ikkunat siinä järjestyksessä kuin ne tulivat: monikko, joka korvataan, kun ikkuna avautuu tai sulkeutuu. Reaktiivinen: sido siihen luetellaksesi ne. |
| `open(window)` | Asettaa ikkunan päällimmäiseksi, numeroi sen ja antaa sille näppäimistön. |
| `activate(window)` | Nostaa ikkunan ja palauttaa sille ohjausobjektin, jolla sen näppäimistö viimeksi oli. |
| `close_window(window)` | Poistaa ikkunan; seuraava aktivoidaan ja numerot tiivistyvät. |
| `windows()` | Ikkunat alimmasta ylimpään. |
| `window_numbered(n)` | Ikkuna numero *n*, jos sellainen on. |
| `next_window()`, `previous_window()` | Aktivoi seuraavan tai edellisen ikkunan. |
| `tile()`, `cascade()`, `close_all()` | DOS Navigatorin *Ikkuna > Vierekkäin*, *Limittäin* ja *Sulje kaikki*. |

## Tapahtumat ja näppäimet

| Tapahtuma | Milloin |
|---|---|
| `OpenedEvent` | Ikkuna avattiin sovelluksen ollessa käynnissä. |
| `EmptiedEvent` | Viimeinen ikkuna suljettiin. |

| Näppäin | Mitä se tekee |
|---|---|
| Ctrl+F5 | Muuttaa aktiivisen ikkunan kokoa tai siirtää sitä |
| Alt+Z | Suurentaa aktiivisen ikkunan |
| F9, Shift+F9 | Seuraava tai edellinen ikkuna |
| Ctrl+F4 | Sulkee aktiivisen ikkunan |
| Alt+0, Win+0 | Ikkunaluettelo |
| Win+1 .. Win+9, Alt+Shift+F1 .. F9 | Ikkuna, jolla on tuo numero |

Näppäimet tulevat työpöydälle vasta aktiivisen ikkunan omien lasten jälkeen, joten ikkuna voi ottaa näppäimen
itselleen.

## Katso myös

- [`Desktop` kirjastoviitteessä](../../../reference/navml/widgets/desktop/desktop.md#desktop)
- [Window](window.md), [WindowList](window-list.md), [WindowStrip](window-strip.md),
  [WindowManagerDialog](window-manager-dialog.md)
- [Ikkunat ja valikot](../10-windows-and-menus.md)
