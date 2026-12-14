<!-- source: 7ab097e11283 -->
# Window

Įrėmintas langas [Desktop](desktop.md), kurį naudotojas gali vilkti, keisti jo dydį, išdidinti ir uždaryti: Turbo
Vision `TWindow`. Langai persidengia; viršutinis yra aktyvus ir turi klaviatūrą.

![Langas pavadinimu „Bookmarks“ su sąrašu](../../en/widgets/shots/window.svg)

## Žymėjime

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

Stačiakampis yra būsena: vilkimas, dydžio keitimas ir išdidinimas priskiria `x`, `y`, `width` ir `height`, todėl
pradines jų reikšmes nurodykite su `=`, niekada ne susiejimu.

## Python kalba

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

Langas parodomas atveriant jį darbalaukyje, kuris jį sunumeruoja, iškelia į viršų ir atiduoda jam klaviatūrą:

```python
from navml.widgets import Desktop, Window

desktop = Desktop()
notes = desktop.open(Window(title="Notes", x=2, y=1, width=30, height=10))
notes.move_to(4, 2)       # kept on the desktop
notes.resize_to(36, 12)   # kept above min_width and min_height
notes.toggle_zoom()       # fill the desktop, or go back
notes.close()             # off the desktop; the next one is activated
```

## Savybės

| Savybė | Numatytoji reikšmė | Kas tai yra |
|---|---|---|
| `title` | `""` | Rodomas centruotas viršutiniame krašte. |
| `number` | `0` | Jo vieta tarp Win+1 .. Win+9 ir langų juostoje; jį suteikia darbalaukis. |
| `closable` | `True` | Ar piešiamas ženkliukas `[■]` ir ar jis langą uždaro. |
| `zoomable` | `True` | Ar piešiamas ženkliukas `[↑]` ir ar dvigubas spustelėjimas ant pavadinimo išdidina. |
| `resizable` | `True` | Ar apatinis dešinysis kampas yra rankenėlė. |
| `tileable` | `True` | Ar jį išdėsto *Langas > Išklotinė* ir *Kaskada*. |
| `min_width`, `min_height` | `16`, `6` | Mažiausias dydis, iki kurio jį galima sumažinti. |
| `zoomed` | `False` | Užpildo visą darbalaukį; perjungiamas `toggle_zoom()`, niekada nesusiejamas. |
| `first_focus` | `None` | Valdymo elementas, į kurį patenka klaviatūra kaskart, kai langas tampa aktyvus. |
| `local_menu` | `None` | Meniu, kurį virš jo atveria dešiniojo mygtuko spustelėjimas arba Shift+F10; žr. [ContextMenu](context-menu.md). |
| `help_topic` | `""` | Ką rodo F1, kol jis aktyvus. |

Langas, kuris turi ką prarasti, iš `must_ask()` grąžina `True` ir klausia per `ask_to_close()`; per juos eina
uždarymo ženkliukas, Ctrl+F4, *Užverti visus* ir išėjimas iš programos.

## Klavišai

Darbalaukio klavišai veikia aktyvų langą:

| Klavišas | Ką jis daro |
|---|---|
| Ctrl+F5 | Dydis ir perkėlimas: rodyklės perkelia, Shift+rodyklės keičia dydį, Enter palieka, Esc atšaukia |
| Alt+Z | Išdidina arba grąžina atgal |
| F9, Shift+F9 | Kitas arba ankstesnis langas |
| Ctrl+F4 | Uždaro |
| Alt+0 | Langų sąrašas ([WindowManagerDialog](window-manager-dialog.md)) |
| Alt+Shift+F1 .. F9 | To numerio langas |

Vilkimas už pavadinimo langą perkelia, vilkimas už rankenėlės keičia jo dydį, spustelėjimas ant `[■]` jį uždaro.

## Taip pat žr.

- [`Window` bibliotekos žinyne](../../../reference/navml/widgets/window/window.md#window)
- [Desktop](desktop.md), [WindowStrip](window-strip.md), [WindowManagerDialog](window-manager-dialog.md)
- [Langai ir meniu](../10-windows-and-menus.md)
