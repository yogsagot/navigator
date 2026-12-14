<!-- source: 52603f794f43 -->
# WindowManagerDialog

*Oyna > Roʻyxat* (Alt+0): DOS Navigator ning *Oynalar menejeri* (Windows Manager). U [Desktop](desktop.md) oynalarini,
eng yuqoridagisidan boshlab, [WindowList](window-list.md) da roʻyxatlaydi; OK kursor ostidagi oyna bilan javob
beradi, *Yopish* esa oʻsha oynani yopadi va oynalar qolgan ekan, muloqot oynasi ochiq turadi.

![Uchta oynani roʻyxatlayotgan Windows Manager](../../en/widgets/shots/window-manager-dialog.svg)

Ish stoli `WindowManager` buyrugʻi (Alt+0, Win+0) uchun uni oʻzi ochadi va tanlangan oynani oldinga chiqaradi,
shuning uchun ilovaga odatda tugmadan boshqa hech narsa kerak emas.

## Belgilashda

Nima deyishini yoki *Yordam* tugmasi qaysi yordam sahifasini soʻrashini oʻzgartirish uchun hujjat undan hosil
qilinadi; qoʻlda yozilgan yarmida roʻyxat `windows`, tugmalar esa `pick`, `shut`, `abandon` va `helper` deb ataladi:

```nml
from navml.widgets.window_manager import WindowManagerDialog

#: The Windows Manager, pointing F1 at the application's own page.
AppWindowManager(WindowManagerDialog):
    title: "Windows"
    help_topic: "windows.md"
```

## Python da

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

Uni har qanday muloqot oynasi kabi ishlovchi boshlaydigan vazifadan ishga tushiring, hech qachon ishlovchi ichida
kutmang:

```python
from navml.widgets.window_manager import WindowManagerDialog


async def pick_window(app, desktop) -> None:
    chosen = await WindowManagerDialog(desktop).execute(app)
    if chosen is not None:
        desktop.activate(chosen)
```

## Xususiyatlar

| Nom | Nima u |
|---|---|
| `desktop` | Oynalari roʻyxatlanadigan ish stoli; konstruktor argumenti. |
| `windows` | [WindowList](window-list.md). |
| `refresh()` | Ish stolining koʻrinadigan oynalarini, yuqoridagisidan boshlab, qayta roʻyxatlash. |
| `accept()` | Kursor ostidagi oyna: muloqot oynasining javobi. |
| `close_selected()` | Kursor ostidagi oynani yopish, kerak boʻlsa, avval soʻrab. |

Bu 70 ga 14 oʻlchamdagi [Dialog](dialog.md), har bir toʻrtburchagi asl nusxadagidek. Kursor ostidagi oyna
`closable` boʻlmasa, *Yopish* kulrang boʻladi, oxirgi oyna yopilganda esa muloqot oynasi ham yopiladi.

## Tugmalar

| Tugma | Nima qiladi |
|---|---|
| Enter, Alt+K | Kursor ostidagi oyna bilan javob berish |
| Alt+L | Oʻsha oynani yopish |
| 1 .. 9 | Shu raqamli oyna bilan javob berish |
| Esc | Bekor qilish |
| Alt+H | Yordam: ilovaning `Help` buyrugʻi |

## Shuningdek qarang

- [`WindowManagerDialog` kutubxona maʼlumotnomasida](../../../reference/navml/widgets/window_manager/window_manager.md#windowmanagerdialog)
- [WindowList](window-list.md), [Window](window.md), [Desktop](desktop.md), [Dialog](dialog.md)
- [Oynalar va menyular](../10-windows-and-menus.md)
