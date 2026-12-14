<!-- source: 52603f794f43 -->
# WindowManagerDialog

*Finestra > Llista* (Alt+0): el *Gestor de finestres* de DOS Navigator. Mostra les finestres d'un
[Desktop](desktop.md), la de dalt primer, en una [WindowList](window-list.md); OK respon amb la finestra sota el
cursor, Tanca tanca aquella finestra i el quadre es queda obert mentre en quedi alguna.

![El Gestor de finestres amb una llista de tres finestres](../../en/widgets/shots/window-manager-dialog.svg)

L'escriptori l'obre ell mateix per a l'ordre `WindowManager` (Alt+0, Win+0) i porta al davant la finestra triada, de
manera que una aplicació normalment no necessita res més que la tecla.

## En marcatge

Un document en deriva per canviar el que diu o quina pàgina d'ajuda demana el seu botó Ajuda; a la meitat escrita a mà
la llista és `windows` i els botons `pick`, `shut`, `abandon` i `helper`:

```nml
from navml.widgets.window_manager import WindowManagerDialog

#: The Windows Manager, pointing F1 at the application's own page.
AppWindowManager(WindowManagerDialog):
    title: "Windows"
    help_topic: "windows.md"
```

## En Python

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

Executeu-lo com qualsevol quadre de diàleg, des d'una tasca que el gestor engega, mai esperat (await) dins del gestor:

```python
from navml.widgets.window_manager import WindowManagerDialog


async def pick_window(app, desktop) -> None:
    chosen = await WindowManagerDialog(desktop).execute(app)
    if chosen is not None:
        desktop.activate(chosen)
```

## Propietats

| Nom | Què és |
|---|---|
| `desktop` | L'escriptori les finestres del qual es mostren; l'argument del constructor. |
| `windows` | La [WindowList](window-list.md). |
| `refresh()` | Torna a mostrar les finestres visibles de l'escriptori, la de dalt primer. |
| `accept()` | La finestra sota el cursor: la resposta del quadre de diàleg. |
| `close_selected()` | Tanca la finestra sota el cursor, preguntant abans si cal. |

És un [Dialog](dialog.md) de 70 per 14, amb tots els rectangles de l'original. Tanca està en gris mentre la finestra
sota el cursor no és `closable`, i el quadre de diàleg es tanca quan es tanca l'última finestra.

## Tecles

| Tecla | Què fa |
|---|---|
| Enter, Alt+K | Respon amb la finestra sota el cursor |
| Alt+L | Tanca aquella finestra |
| 1 .. 9 | Respon amb la finestra d'aquest número |
| Esc | Cancel·la |
| Alt+H | Ajuda: l'ordre `Help` de l'aplicació |

## Vegeu també

- [`WindowManagerDialog` a la referència de la biblioteca](../../../reference/navml/widgets/window_manager/window_manager.md#windowmanagerdialog)
- [WindowList](window-list.md), [Window](window.md), [Desktop](desktop.md), [Dialog](dialog.md)
- [Finestres i menús](../10-windows-and-menus.md)
