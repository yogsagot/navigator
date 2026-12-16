<!-- source: 52603f794f43 -->
# WindowManagerDialog

*Pace > Lîste* (Alt+0): qutiya *Rêveberê paceyan* ya DOS Navigator-ê. Ew paceyên [Desktop](desktop.md)-ekê, ya jorîn pêşî, di
[WindowList](window-list.md)-ekê de lîste dike; OK bi paceya di bin nîşankerê de bersiv dide, Bigire wê paceyê
digire û dema ku hîn pace hebin vekirî dimîne.

![Windows Manager ku sê paceyan lîste dike](../../en/widgets/shots/window-manager-dialog.svg)

Sermase wê bi xwe ji bo fermana `WindowManager` (Alt+0, Win+0) vedike û paceya hilbijartî tîne pêş, ji ber vê yekê
sepanek bi gelemperî ji bişkojkê pêve tiştekî din hewce nake.

## Di nîşankirinê de

Belgeyek jê tê derxistin da ku biguherîne ka ew çi dibêje an bişkojka wê ya Alîkarî kîjan rûpela alîkariyê dixwaze; di
nîvê bi destan nivîsandî de lîste `windows` e û bişkojk `pick`, `shut`, `abandon` û `helper` in:

```nml
from navml.widgets.window_manager import WindowManagerDialog

#: The Windows Manager, pointing F1 at the application's own page.
AppWindowManager(WindowManagerDialog):
    title: "Windows"
    help_topic: "windows.md"
```

## Di Python-ê de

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

Wê wekî her diyalogê bixebitîne, ji erkekê (task) ku handler dide destpêkirin, qet di hundirê handler-ê de await neke:

```python
from navml.widgets.window_manager import WindowManagerDialog


async def pick_window(app, desktop) -> None:
    chosen = await WindowManagerDialog(desktop).execute(app)
    if chosen is not None:
        desktop.activate(chosen)
```

## Taybetmendî

| Nav | Çi ye |
|---|---|
| `desktop` | Sermaseya ku paceyên wê tên lîstekirin; argûmana constructor-ê. |
| `windows` | [WindowList](window-list.md). |
| `refresh()` | Paceyên xuya yên sermaseyê dîsa lîste dike, ya jorîn pêşî. |
| `accept()` | Paceya di bin nîşankerê de: bersiva diyalogê. |
| `close_selected()` | Paceya di bin nîşankerê de digire, ger divê pêşî dipirse. |

Ew [Dialog](dialog.md)-eke 70 bi 14 e, her çarçik wekî ya orîjînal. Bigire gewr e dema paceya di bin nîşankerê de ne
`closable` be, û diyalog digire dema paceya dawî digire.

## Bişkojk

| Bişkojk | Çi dike |
|---|---|
| Enter, Alt+K | Bi paceya di bin nîşankerê de bersiv dide |
| Alt+L | Wê paceyê digire |
| 1 .. 9 | Bi paceya bi wê hejmarê bersiv dide |
| Esc | Betal dike |
| Alt+H | Alîkarî: fermana `Help` a sepanê |

## Binêre jî

- [`WindowManagerDialog` di referansa pirtûkxaneyê de](../../../reference/navml/widgets/window_manager/window_manager.md#windowmanagerdialog)
- [WindowList](window-list.md), [Window](window.md), [Desktop](desktop.md), [Dialog](dialog.md)
- [Pace û menu](../10-windows-and-menus.md)
