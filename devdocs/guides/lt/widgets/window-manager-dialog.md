<!-- source: 52603f794f43 -->
# WindowManagerDialog

*Langas > Sąrašas* (Alt+0): DOS Navigator *Langų tvarkytuvė*. Ji pateikia [Desktop](desktop.md) langus, viršutinį
pirmą, sąraše [WindowList](window-list.md); OK atsako langu po žymekliu, Užverti užveria tą langą ir lieka atverta,
kol dar yra langų.

![Langų tvarkytuvė su trimis langais](../../en/widgets/shots/window-manager-dialog.svg)

Darbalaukis ją atveria pats komandai `WindowManager` (Alt+0, Win+0) ir iškelia į priekį pasirinktą langą, todėl
programai paprastai nieko daugiau nei klavišo nereikia.

## Žymėjime

Dokumentas iš jos paveldi, kad pakeistų tai, ką ji sako, arba kurio pagalbos puslapio prašo jos mygtukas Pagalba;
ranka rašytoje pusėje sąrašas yra `windows`, o mygtukai – `pick`, `shut`, `abandon` ir `helper`:

```nml
from navml.widgets.window_manager import WindowManagerDialog

#: The Windows Manager, pointing F1 at the application's own page.
AppWindowManager(WindowManagerDialog):
    title: "Windows"
    help_topic: "windows.md"
```

## Python kalba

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

Paleiskite ją kaip bet kurį dialogo langą, iš užduoties, kurią pradeda apdorojimo funkcija, niekada nelaukdami
(await) apdorojimo funkcijos viduje:

```python
from navml.widgets.window_manager import WindowManagerDialog


async def pick_window(app, desktop) -> None:
    chosen = await WindowManagerDialog(desktop).execute(app)
    if chosen is not None:
        desktop.activate(chosen)
```

## Savybės

| Pavadinimas | Kas tai yra |
|---|---|
| `desktop` | Darbalaukis, kurio langai pateikiami; konstruktoriaus argumentas. |
| `windows` | [WindowList](window-list.md). |
| `refresh()` | Iš naujo pateikia matomus darbalaukio langus, viršutinį pirmą. |
| `accept()` | Langas po žymekliu: dialogo lango atsakymas. |
| `close_selected()` | Užveria langą po žymekliu, jei reikia, prieš tai paklausęs. |

Tai 70 iš 14 [Dialog](dialog.md), visi stačiakampiai – kaip originale. Užverti papilkinamas, kol langas po žymekliu
nėra `closable`, o dialogo langas užsidaro, kai užsidaro paskutinis langas.

## Klavišai

| Klavišas | Ką jis daro |
|---|---|
| Enter, Alt+K | Atsako langu po žymekliu |
| Alt+L | Užveria tą langą |
| 1 .. 9 | Atsako to numerio langu |
| Esc | Atšaukia |
| Alt+H | Pagalba: programos komanda `Help` |

## Taip pat žr.

- [`WindowManagerDialog` bibliotekos žinyne](../../../reference/navml/widgets/window_manager/window_manager.md#windowmanagerdialog)
- [WindowList](window-list.md), [Window](window.md), [Desktop](desktop.md), [Dialog](dialog.md)
- [Langai ir meniu](../10-windows-and-menus.md)
