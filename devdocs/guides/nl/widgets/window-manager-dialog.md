<!-- source: 52603f794f43 -->
# WindowManagerDialog

*Venster > Lijst* (Alt+0): het *Vensterbeheer* van DOS Navigator. Het toont de vensters van een
[Desktop](desktop.md), het bovenste eerst, in een [WindowList](window-list.md); OK antwoordt met het venster onder de
cursor, Sluiten sluit dat venster en blijft open zolang er nog vensters over zijn.

![Het dialoogvenster Windows Manager met drie vensters](../../en/widgets/shots/window-manager-dialog.svg)

Het bureaublad opent het zelf voor de opdracht `WindowManager` (Alt+0, Win+0) en brengt het gekozen venster naar
voren, dus een applicatie heeft meestal niets meer nodig dan de toets.

## In opmaak

Een document leidt ervan af om te wijzigen wat het zegt of naar welke helppagina zijn Help-knop vraagt; in de
handgeschreven helft is de lijst `windows` en zijn de knoppen `pick`, `shut`, `abandon` en `helper`:

```nml
from navml.widgets.window_manager import WindowManagerDialog

#: The Windows Manager, pointing F1 at the application's own page.
AppWindowManager(WindowManagerDialog):
    title: "Windows"
    help_topic: "windows.md"
```

## In Python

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

Voer het uit zoals elk dialoogvenster, vanuit een taak die de handler start, nooit afgewacht binnen de handler:

```python
from navml.widgets.window_manager import WindowManagerDialog


async def pick_window(app, desktop) -> None:
    chosen = await WindowManagerDialog(desktop).execute(app)
    if chosen is not None:
        desktop.activate(chosen)
```

## Eigenschappen

| Naam | Wat het is |
|---|---|
| `desktop` | Het bureaublad waarvan de vensters getoond worden; het argument van de constructor. |
| `windows` | De [WindowList](window-list.md). |
| `refresh()` | Toont de zichtbare vensters van het bureaublad opnieuw, het bovenste eerst. |
| `accept()` | Het venster onder de cursor: het antwoord van het dialoogvenster. |
| `close_selected()` | Sluit het venster onder de cursor, en vraagt het eerst als dat moet. |

Het is een [Dialog](dialog.md) van 70 bij 14, elke rechthoek die van het origineel. Sluiten is grijs zolang het
venster onder de cursor niet `closable` is, en het dialoogvenster sluit wanneer het laatste venster sluit.

## Toetsen

| Toets | Wat het doet |
|---|---|
| Enter, Alt+K | Antwoordt met het venster onder de cursor |
| Alt+L | Sluit dat venster |
| 1 .. 9 | Antwoordt met het venster met dat nummer |
| Esc | Annuleren |
| Alt+H | Help: de opdracht `Help` van de applicatie |

## Zie ook

- [`WindowManagerDialog` in de bibliotheekreferentie](../../../reference/navml/widgets/window_manager/window_manager.md#windowmanagerdialog)
- [WindowList](window-list.md), [Window](window.md), [Desktop](desktop.md), [Dialog](dialog.md)
- [Vensters en menu's](../10-windows-and-menus.md)
