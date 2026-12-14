<!-- source: 52603f794f43 -->
# WindowManagerDialog

*Pəncərə > Siyahı* (Alt+0): DOS Navigator-un *Pəncərə meneceri*. O, [Desktop](desktop.md)-un pəncərələrini,
yuxarıdakı birinci olmaqla, [WindowList](window-list.md)-də sadalayır; OK kursorun altındakı pəncərə ilə cavab verir,
Bağla həmin pəncərəni bağlayır və pəncərə qaldıqca açıq qalır.

![Üç pəncərəni sadalayan Windows Manager](../../en/widgets/shots/window-manager-dialog.svg)

İş masası onu `WindowManager` əmri (Alt+0, Win+0) üçün özü açır və seçilmiş pəncərəni önə gətirir, ona görə də
tətbiqə adətən düymədən başqa heç nə lazım olmur.

## Nişanlamada

Sənəd onun dediyini və ya Kömək düyməsinin hansı kömək səhifəsini istədiyini dəyişmək üçün ondan törəyir; əl ilə
yazılmış yarıda siyahı `windows`, düymələr isə `pick`, `shut`, `abandon` və `helper`-dir:

```nml
from navml.widgets.window_manager import WindowManagerDialog

#: The Windows Manager, pointing F1 at the application's own page.
AppWindowManager(WindowManagerDialog):
    title: "Windows"
    help_topic: "windows.md"
```

## Python-da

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

Onu istənilən dialoq kimi, emaledicinin başlatdığı tapşırıqdan işə salın, heç vaxt emaledicinin içində gözləməyin
(await):

```python
from navml.widgets.window_manager import WindowManagerDialog


async def pick_window(app, desktop) -> None:
    chosen = await WindowManagerDialog(desktop).execute(app)
    if chosen is not None:
        desktop.activate(chosen)
```

## Xassələr

| Ad | Nədir |
|---|---|
| `desktop` | Pəncərələri sadalanan iş masası; konstruktorun arqumenti. |
| `windows` | [WindowList](window-list.md). |
| `refresh()` | İş masasının görünən pəncərələrini yenidən sadalamaq, yuxarıdakı birinci olmaqla. |
| `accept()` | Kursorun altındakı pəncərə: dialoqun cavabı. |
| `close_selected()` | Kursorun altındakı pəncərəni bağlamaq, lazımdırsa əvvəlcə soruşaraq. |

Bu, 70-ə 14 [Dialog](dialog.md)-dur, hər düzbucaqlısı orijinaldakı kimi. Kursorun altındakı pəncərə `closable`
olmadıqca Bağla boz olur və sonuncu pəncərə bağlananda dialoq da bağlanır.

## Düymələr

| Düymə | Nə edir |
|---|---|
| Enter, Alt+K | Kursorun altındakı pəncərə ilə cavab vermək |
| Alt+L | Həmin pəncərəni bağlamaq |
| 1 .. 9 | Həmin nömrəli pəncərə ilə cavab vermək |
| Esc | Ləğv etmək |
| Alt+H | Kömək: tətbiqin `Help` əmri |

## Həmçinin baxın

- [`WindowManagerDialog` kitabxana arayışında](../../../reference/navml/widgets/window_manager/window_manager.md#windowmanagerdialog)
- [WindowList](window-list.md), [Window](window.md), [Desktop](desktop.md), [Dialog](dialog.md)
- [Pəncərələr və menyular](../10-windows-and-menus.md)
