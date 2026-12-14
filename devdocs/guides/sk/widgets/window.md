<!-- source: 7ab097e11283 -->
# Window

Okno s rámom na [Desktop](desktop.md), ktoré môže používateľ presúvať, meniť mu veľkosť, zväčšiť a zavrieť: `TWindow`
z Turbo Vision. Okná sa prekrývajú; vrchné je aktívne a má klávesnicu.

![Okno s titulkom „Bookmarks“, ktoré obsahuje zoznam](../../en/widgets/shots/window.svg)

## V značkovaní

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

Obdĺžnik je stav: presunutie, zmena veľkosti aj zväčšenie priraďujú `x`, `y`, `width` a `height`, preto im dajte
počiatočné hodnoty cez `=`, nikdy nie väzbou.

## V Pythone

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

Okno sa zobrazí tak, že sa otvorí na pracovnej ploche, ktorá ho očísluje, dá ho navrch a dá mu klávesnicu:

```python
from navml.widgets import Desktop, Window

desktop = Desktop()
notes = desktop.open(Window(title="Notes", x=2, y=1, width=30, height=10))
notes.move_to(4, 2)       # kept on the desktop
notes.resize_to(36, 12)   # kept above min_width and min_height
notes.toggle_zoom()       # fill the desktop, or go back
notes.close()             # off the desktop; the next one is activated
```

## Vlastnosti

| Vlastnosť | Predvolená hodnota | Čo to je |
|---|---|---|
| `title` | `""` | Ukazuje sa vycentrovaný na hornom okraji. |
| `number` | `0` | Jeho miesto vo Win+1 .. Win+9 a na lište okien; dáva mu ho pracovná plocha. |
| `closable` | `True` | Či sa kreslí ikona `[■]` a zatvára ho. |
| `zoomable` | `True` | Či sa kreslí ikona `[↑]` a dvojité kliknutie na titulok ho zväčší. |
| `resizable` | `True` | Či je pravý dolný roh úchytom. |
| `tileable` | `True` | Či ho usporiadajú *Okno > Vedľa seba* a *Kaskáda*. |
| `min_width`, `min_height` | `16`, `6` | Najmenšia veľkosť, na ktorú ho smie zmenšiť zmena veľkosti. |
| `zoomed` | `False` | Vypĺňa celú pracovnú plochu; prepína ho `toggle_zoom()`, nikdy sa neviaže. |
| `first_focus` | `None` | Ovládací prvok, na ktorý ide klávesnica vždy, keď sa okno stane aktívnym. |
| `local_menu` | `None` | Ponuka, ktorú nad ním otvorí kliknutie pravým tlačidlom alebo Shift+F10; pozri [ContextMenu](context-menu.md). |
| `help_topic` | `""` | Čo ukáže F1, kým je aktívne. |

Okno, ktoré môže niečo stratiť, vráti z `must_ask()` `True` a pýta sa v `ask_to_close()`; ikona zavretia, Ctrl+F4,
*Zavrieť všetko* aj ukončenie programu prechádzajú cez ne.

## Klávesy

Klávesy pracovnej plochy pôsobia na aktívne okno:

| Kláves | Čo robí |
|---|---|
| Ctrl+F5 | Veľkosť a presun: šípky presúvajú, Shift+šípky menia veľkosť, Enter ponechá, Esc vráti späť |
| Alt+Z | Zväčší, alebo vráti späť |
| F9, Shift+F9 | Ďalšie alebo predchádzajúce okno |
| Ctrl+F4 | Zavrie |
| Alt+0 | Zoznam okien ([WindowManagerDialog](window-manager-dialog.md)) |
| Alt+Shift+F1 .. F9 | Okno s týmto číslom |

Ťahanie za titulok ho presúva, ťahanie za úchyt mu mení veľkosť, kliknutie na `[■]` ho zavrie.

## Pozri tiež

- [`Window` v referenčnej príručke knižnice](../../../reference/navml/widgets/window/window.md#window)
- [Desktop](desktop.md), [WindowStrip](window-strip.md), [WindowManagerDialog](window-manager-dialog.md)
- [Okná a ponuky](../10-windows-and-menus.md)
