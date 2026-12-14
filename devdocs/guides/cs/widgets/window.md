<!-- source: 7ab097e11283 -->
# Window

Okno v rámečku na ploše ([Desktop](desktop.md)), které uživatel může přetahovat, měnit mu velikost, zvětšit a zavřít:
`TWindow` z Turbo Vision. Okna se překrývají; horní je aktivní a má klávesnici.

![Okno s titulkem „Bookmarks“ obsahující seznam](../../en/widgets/shots/window.svg)

## Ve značkování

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

Obdélník je stav: přetažení, změna velikosti i zvětšení přiřazují `x`, `y`, `width` a `height`, takže jim dejte
počáteční hodnoty pomocí `=`, nikdy vazbu.

## V Pythonu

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

Okno se zobrazí otevřením na ploše, která je očísluje, dá je navrch a předá mu klávesnici:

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

| Vlastnost | Výchozí | Co to je |
|---|---|---|
| `title` | `""` | Zobrazený vystředěně na horním okraji. |
| `number` | `0` | Jeho místo v Win+1 .. Win+9 a v pruhu oken; přiděluje je plocha. |
| `closable` | `True` | Zda se kreslí ikona `[■]` a zavírá okno. |
| `zoomable` | `True` | Zda se kreslí ikona `[↑]` a dvojklik na titulek okno zvětší. |
| `resizable` | `True` | Zda je pravý dolní roh úchytem pro změnu velikosti. |
| `tileable` | `True` | Zda je uspořádají *Okno > Dlaždice* a *Kaskáda*. |
| `min_width`, `min_height` | `16`, `6` | Nejmenší velikost, na kterou je změna velikosti smí zmenšit. |
| `zoomed` | `False` | Vyplňuje celou plochu; přepíná se metodou `toggle_zoom()`, nikdy se neváže. |
| `first_focus` | `None` | Ovládací prvek, do kterého přejde klávesnice, kdykoli se okno stane aktivním. |
| `local_menu` | `None` | Nabídka, kterou nad ním otevře kliknutí pravým tlačítkem nebo Shift+F10; viz [ContextMenu](context-menu.md). |
| `help_topic` | `""` | Co ukáže F1, dokud je okno aktivní. |

Okno, které má co ztratit, vrací z `must_ask()` `True` a ptá se v `ask_to_close()`; ikona zavření, Ctrl+F4,
*Zavřít vše* i ukončení aplikace procházejí přes ně.

## Klávesy

Klávesy plochy působí na aktivní okno:

| Klávesa | Co dělá |
|---|---|
| Ctrl+F5 | Velikost a přesun: šipky přesouvají, Shift+šipky mění velikost, Enter ponechá, Esc vrátí zpět |
| Alt+Z | Zvětší, nebo vrátí velikost |
| F9, Shift+F9 | Další nebo předchozí okno |
| Ctrl+F4 | Zavře |
| Alt+0 | Seznam oken ([WindowManagerDialog](window-manager-dialog.md)) |
| Alt+Shift+F1 .. F9 | Okno s tím číslem |

Přetažení za titulek okno přesune, přetažení za úchyt mu změní velikost, kliknutí na `[■]` je zavře.

## Viz také

- [`Window` v referenční příručce knihovny](../../../reference/navml/widgets/window/window.md#window)
- [Desktop](desktop.md), [WindowStrip](window-strip.md), [WindowManagerDialog](window-manager-dialog.md)
- [Okna a nabídky](../10-windows-and-menus.md)
