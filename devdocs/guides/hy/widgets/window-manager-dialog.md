<!-- source: 52603f794f43 -->
# WindowManagerDialog

*Պատուհան > Ցանկ* (Alt+0). DOS Navigator-ի *Պատուհանների կառավարիչը*։ Այն ցուցակում է [Desktop](desktop.md)-ի պատուհանները՝ վերևինը առաջինը, [WindowList](window-list.md)-ում. *OK*-ը պատասխանում է կուրսորի տակի պատուհանով, *Փակել*-ը փակում է այդ պատուհանը և մնում է բաց, քանի դեռ պատուհաններ են մնացել։

![Պատուհանների կառավարիչը՝ երեք պատուհանի ցուցակով](../../en/widgets/shots/window-manager-dialog.svg)

Աշխատասեղանն ինքն է բացում այն `WindowManager` հրամանի համար (Alt+0, Win+0) և առաջ բերում ընտրված պատուհանը, ուստի հավելվածին սովորաբար ստեղնից բացի ուրիշ ոչինչ պետք չէ։

## Նշագրման մեջ

Փաստաթուղթը ժառանգում է դրանից՝ փոխելու համար, թե ինչ է այն ասում կամ ուղեցույցի որ էջն է խնդրում նրա *Ուղեցույց* կոճակը. ձեռքով գրված կեսում ցուցակը `windows`-ն է, իսկ կոճակները՝ `pick`, `shut`, `abandon` և `helper`.

```nml
from navml.widgets.window_manager import WindowManagerDialog

#: The Windows Manager, pointing F1 at the application's own page.
AppWindowManager(WindowManagerDialog):
    title: "Windows"
    help_topic: "windows.md"
```

## Python-ում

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

Գործարկեք այն ինչպես ցանկացած երկխոսության պատուհան՝ մշակիչի սկսած առաջադրանքից, երբեք մի սպասեք (await) մշակիչի ներսում.

```python
from navml.widgets.window_manager import WindowManagerDialog


async def pick_window(app, desktop) -> None:
    chosen = await WindowManagerDialog(desktop).execute(app)
    if chosen is not None:
        desktop.activate(chosen)
```

## Հատկություններ

| Անուն | Ինչ է այն |
|---|---|
| `desktop` | Աշխատասեղանը, որի պատուհաններն են ցուցակվում. կոնստրուկտորի արգումենտը։ |
| `windows` | [WindowList](window-list.md)-ը։ |
| `refresh()` | Նորից ցուցակել աշխատասեղանի տեսանելի պատուհանները՝ վերևինը առաջինը։ |
| `accept()` | Կուրսորի տակի պատուհանը. երկխոսության պատուհանի պատասխանը։ |
| `close_selected()` | Փակել կուրսորի տակի պատուհանը՝ նախապես հարցնելով, եթե պետք է։ |

Այն 70 x 14 չափի [Dialog](dialog.md) է, յուրաքանչյուր ուղղանկյուն՝ բնօրինակինը։ *Փակել*-ը մոխրագույն է, քանի դեռ կուրսորի տակի պատուհանը `closable` չէ, և երկխոսության պատուհանը փակվում է, երբ փակվում է վերջին պատուհանը։

## Ստեղներ

| Ստեղն | Ինչ է անում |
|---|---|
| Enter, Alt+K | Պատասխանել կուրսորի տակի պատուհանով |
| Alt+L | Փակել այդ պատուհանը |
| 1 .. 9 | Պատասխանել այդ համարի պատուհանով |
| Esc | Չեղարկել |
| Alt+H | Ուղեցույց. հավելվածի `Help` հրամանը |

## Տե՛ս նաև

- [`WindowManagerDialog` գրադարանի տեղեկատուում](../../../reference/navml/widgets/window_manager/window_manager.md#windowmanagerdialog)
- [WindowList](window-list.md), [Window](window.md), [Desktop](desktop.md), [Dialog](dialog.md)
- [Պատուհաններ և մենյուներ](../10-windows-and-menus.md)
