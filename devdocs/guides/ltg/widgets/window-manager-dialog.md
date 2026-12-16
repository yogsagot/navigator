<!-- source: 52603f794f43 -->
# WindowManagerDialog

*Lūgs > Saroksts* (Alt+0): DOS Navigator *Lūgu puorvaldnīks*. Jis saroksta [Desktop](desktop.md) lūgus, viersejū pyrmū, lūgreikā [WindowList](window-list.md); OK atbiļd ar lūgu zam kursora, poga *Aiztaisit* aiztaisa itū lūgu i palīk attaiseits, cikom vēl kaids lūgs ir palics.

![Lūgu puorvaldnīks, kas saroksta treis lūgus](../../en/widgets/shots/window-manager-dialog.svg)

Dorbavērsma pati jū attaisa komandai `WindowManager` (Alt+0, Win+0) i izvad prīkšā izvālātū lūgu, tuodēļ lītuotnei parostai navajag nikuo vairuok kai tausteņa.

## Īzeimēšonā

Dokuments nu juo atvasynojās, kab maineitu, kū jis soka voi kuru paleiga lopu prosa juo poga *Paleigs*; ar rūku raksteitajā pusē saroksts ir `windows`, a pogys `pick`, `shut`, `abandon` i `helper`:

```nml
from navml.widgets.window_manager import WindowManagerDialog

#: The Windows Manager, pointing F1 at the application's own page.
AppWindowManager(WindowManagerDialog):
    title: "Windows"
    help_topic: "windows.md"
```

## Python kodā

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

Paleidit jū kai kuru nabejs dialogu, nu uzdavuma, kū paleid apstruoduotuojs, nikod nagaidūt apstruoduotuojā ar `await`:

```python
from navml.widgets.window_manager import WindowManagerDialog


async def pick_window(app, desktop) -> None:
    chosen = await WindowManagerDialog(desktop).execute(app)
    if chosen is not None:
        desktop.activate(chosen)
```

## Eipašeibys

| Vuords | Kas tys ir |
|---|---|
| `desktop` | Dorbavērsma, kuras lūgi teik saroksteiti; konstruktora arguments. |
| `windows` | [WindowList](window-list.md). |
| `refresh()` | Saroksteit dorbavērsmys radzamūs lūgus vēļreiz, viersejū pyrmū. |
| `accept()` | Lūgs zam kursora: dialoga atbiļde. |
| `close_selected()` | Aiztaiseit lūgu zam kursora, īprīkš vaicojūt, ka tys juodora. |

Jis ir 70 reiz 14 lels [Dialog](dialog.md), vysi taisnstyuri ir kai originalā. Poga *Aiztaisit* ir palāka, cikom lūgs zam kursora nav `closable`, i dialogs aiztaisuos, kod aiztaisuos pādejais lūgs.

## Tausteni

| Tausteņs | Kū dora |
|---|---|
| Enter, Alt+K | Atbiļdēt ar lūgu zam kursora |
| Alt+L | Aiztaiseit itū lūgu |
| 1 .. 9 | Atbiļdēt ar lūgu, kuram ir itys numurs |
| Esc | Atceļt |
| Alt+H | Paleigs: lītuotnis komanda `Help` |

## Verīs ari

- [`WindowManagerDialog` bibliotekys rūkysgruomotā](../../../reference/navml/widgets/window_manager/window_manager.md#windowmanagerdialog)
- [WindowList](window-list.md), [Window](window.md), [Desktop](desktop.md), [Dialog](dialog.md)
- [Lūgi i izvieļnis](../10-windows-and-menus.md)
