<!-- source: 52603f794f43 -->
# WindowManagerDialog

*Pencere > Liste* (Alt+0): DOS Navigator'ın *Windows Manager*'ı. Bir [Desktop](desktop.md)'un pencerelerini, en
üstteki önce olmak üzere, bir [WindowList](window-list.md) içinde listeler; OK imlecin altındaki pencereyle yanıt
verir, Close o pencereyi kapatır ve pencere kaldıkça açık kalır.

![Üç pencereyi listeleyen Windows Manager](../../en/widgets/shots/window-manager-dialog.svg)

Masaüstü onu `WindowManager` komutu (Alt+0, Win+0) için kendisi açar ve seçilen pencereyi öne getirir, bu yüzden bir
uygulamanın genellikle tuştan fazlasına ihtiyacı olmaz.

## İşaretleme dilinde

Bir belge, ne dediğini ya da Help düğmesinin hangi yardım sayfasını istediğini değiştirmek için ondan türer; elle
yazılmış yarıda liste `windows`, düğmeler ise `pick`, `shut`, `abandon` ve `helper`'dır:

```nml
from navml.widgets.window_manager import WindowManagerDialog

#: The Windows Manager, pointing F1 at the application's own page.
AppWindowManager(WindowManagerDialog):
    title: "Windows"
    help_topic: "windows.md"
```

## Python'da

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

Onu her iletişim kutusu gibi, işleyicinin başlattığı bir görevden çalıştırın, hiçbir zaman işleyicinin içinde
beklemeyin:

```python
from navml.widgets.window_manager import WindowManagerDialog


async def pick_window(app, desktop) -> None:
    chosen = await WindowManagerDialog(desktop).execute(app)
    if chosen is not None:
        desktop.activate(chosen)
```

## Özellikler

| Ad | Nedir |
|---|---|
| `desktop` | Pencereleri listelenen masaüstü; kurucunun argümanı. |
| `windows` | [WindowList](window-list.md). |
| `refresh()` | Masaüstünün görünür pencerelerini en üstteki önce olmak üzere yeniden listeler. |
| `accept()` | İmlecin altındaki pencere: iletişim kutusunun yanıtı. |
| `close_selected()` | İmlecin altındaki pencereyi kapatır, gerekiyorsa önce sorar. |

70'e 14'lük bir [Dialog](dialog.md)'dur; her dikdörtgeni orijinalinkidir. İmlecin altındaki pencere `closable`
değilken Close gridir ve son pencere kapandığında iletişim kutusu da kapanır.

## Tuşlar

| Tuş | Ne yapar |
|---|---|
| Enter, Alt+K | İmlecin altındaki pencereyle yanıt verir |
| Alt+L | O pencereyi kapatır |
| 1 .. 9 | O numaralı pencereyle yanıt verir |
| Esc | İptal eder |
| Alt+H | Yardım: uygulamanın `Help` komutu |

## Ayrıca bakınız

- [`WindowManagerDialog`, kütüphane başvurusunda](../../../reference/navml/widgets/window_manager/window_manager.md#windowmanagerdialog)
- [WindowList](window-list.md), [Window](window.md), [Desktop](desktop.md), [Dialog](dialog.md)
- [Pencereler ve menüler](../10-windows-and-menus.md)
