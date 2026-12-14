<!-- source: 52603f794f43 -->
# WindowManagerDialog

*Ikkuna > Luettelo* (Alt+0): DOS Navigatorin *Ikkunoiden hallinta*. Se luettelee [Desktop](desktop.md)-työpöydän
ikkunat ylin ensin [WindowList](window-list.md)-luettelossa; OK vastaa kohdistimen alla olevalla ikkunalla, Sulje
sulkee kyseisen ikkunan ja pysyy auki niin kauan kuin ikkunoita on jäljellä.

![Windows Manager luettelemassa kolmea ikkunaa](../../en/widgets/shots/window-manager-dialog.svg)

Työpöytä avaa sen itse `WindowManager`-komennolle (Alt+0, Win+0) ja tuo valitun ikkunan eteen, joten sovellus ei
yleensä tarvitse muuta kuin näppäimen.

## Merkintäkielellä

Dokumentti periytyy siitä muuttaakseen sen tekstejä tai sitä, mitä ohjesivua sen Ohje-painike pyytää; käsin
kirjoitetussa puoliskossa luettelo on `windows` ja painikkeet `pick`, `shut`, `abandon` ja `helper`:

```nml
from navml.widgets.window_manager import WindowManagerDialog

#: The Windows Manager, pointing F1 at the application's own page.
AppWindowManager(WindowManagerDialog):
    title: "Windows"
    help_topic: "windows.md"
```

## Pythonilla

<!-- shot: 74x17 -->
```python
from navml.widgets import Desktop, Window
from navml.widgets.window_manager import WindowManagerDialog


def example() -> WindowManagerDialog:
    desktop = Desktop(width=80, height=23)
    for title in ("Notes", "Log", "Bookmarks"):
        desktop.open(Window(title=title, width=30, height=8))
    return WindowManagerDialog(desktop)
```

Suorita se kuten mikä tahansa valintaikkuna, tehtävästä, jonka käsittelijä käynnistää, ei koskaan odotettuna
käsittelijän sisällä:

```python
from navml.widgets.window_manager import WindowManagerDialog


async def pick_window(app, desktop) -> None:
    chosen = await WindowManagerDialog(desktop).execute(app)
    if chosen is not None:
        desktop.activate(chosen)
```

## Ominaisuudet

| Nimi | Mikä se on |
|---|---|
| `desktop` | Työpöytä, jonka ikkunat luetellaan; konstruktorin argumentti. |
| `windows` | [WindowList](window-list.md). |
| `refresh()` | Luettelee työpöydän näkyvät ikkunat uudelleen, ylin ensin. |
| `accept()` | Kohdistimen alla oleva ikkuna: valintaikkunan vastaus. |
| `close_selected()` | Sulkee kohdistimen alla olevan ikkunan, kysyen ensin, jos sen täytyy. |

Se on 70 kertaa 14 kokoinen [Dialog](dialog.md), jonka jokainen suorakulmio on alkuperäisen. Sulje on harmaa, kun
kohdistimen alla oleva ikkuna ei ole `closable`, ja valintaikkuna sulkeutuu, kun viimeinen ikkuna sulkeutuu.

## Näppäimet

| Näppäin | Mitä se tekee |
|---|---|
| Enter, Alt+K | Vastaa kohdistimen alla olevalla ikkunalla |
| Alt+L | Sulkee kyseisen ikkunan |
| 1 .. 9 | Vastaa ikkunalla, jolla on tämä numero |
| Esc | Peruuttaa |
| Alt+H | Ohje: sovelluksen `Help`-komento |

## Katso myös

- [`WindowManagerDialog` kirjastoviitteessä](../../../reference/navml/widgets/window_manager/window_manager.md#windowmanagerdialog)
- [WindowList](window-list.md), [Window](window.md), [Desktop](desktop.md), [Dialog](dialog.md)
- [Ikkunat ja valikot](../10-windows-and-menus.md)
