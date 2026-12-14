<!-- source: 52603f794f43 -->
# WindowManagerDialog

*Tetingkap > Senarai* (Alt+0): *Pengurus Tetingkap* DOS Navigator. Ia menyenaraikan tetingkap sebuah [Desktop](desktop.md), yang teratas dahulu, dalam [WindowList](window-list.md); OK menjawab dengan tetingkap di bawah kursor, *Tutup* menutup tetingkap itu dan kotak kekal terbuka selagi masih ada tetingkap yang tinggal.

![Windows Manager menyenaraikan tiga tetingkap](../../en/widgets/shots/window-manager-dialog.svg)

Desktop membukanya sendiri bagi arahan `WindowManager` (Alt+0, Win+0) dan membawa ke hadapan tetingkap yang dipilih, maka aplikasi biasanya tidak memerlukan apa-apa selain kekunci itu.

## Dalam penanda

Sesebuah dokumen diterbitkan daripadanya untuk mengubah apa yang dipaparkannya atau halaman bantuan mana yang diminta oleh butang Bantuannya; dalam separuh tulisan tangan, senarai itu ialah `windows` dan butang-butangnya `pick`, `shut`, `abandon` dan `helper`:

```nml
from navml.widgets.window_manager import WindowManagerDialog

#: The Windows Manager, pointing F1 at the application's own page.
AppWindowManager(WindowManagerDialog):
    title: "Windows"
    help_topic: "windows.md"
```

## Dalam Python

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

Jalankannya seperti mana-mana kotak dialog, daripada tugasan yang dimulakan oleh pengendali, tidak sekali-kali ditunggu (await) di dalam pengendali:

```python
from navml.widgets.window_manager import WindowManagerDialog


async def pick_window(app, desktop) -> None:
    chosen = await WindowManagerDialog(desktop).execute(app)
    if chosen is not None:
        desktop.activate(chosen)
```

## Sifat

| Nama | Maksudnya |
|---|---|
| `desktop` | Desktop yang tetingkapnya disenaraikan; argumen pembina. |
| `windows` | [WindowList](window-list.md) itu. |
| `refresh()` | Menyenaraikan semula tetingkap desktop yang kelihatan, yang teratas dahulu. |
| `accept()` | Tetingkap di bawah kursor: jawapan kotak dialog. |
| `close_selected()` | Menutup tetingkap di bawah kursor, bertanya dahulu jika perlu. |

Ia sebuah [Dialog](dialog.md) berukuran 70 kali 14, setiap segi empatnya sama seperti yang asal. *Tutup* dikelabukan selagi tetingkap di bawah kursor tidak `closable`, dan kotak dialog ditutup apabila tetingkap terakhir ditutup.

## Kekunci

| Kekunci | Fungsinya |
|---|---|
| Enter, Alt+K | Menjawab dengan tetingkap di bawah kursor |
| Alt+L | Menutup tetingkap itu |
| 1 .. 9 | Menjawab dengan tetingkap bernombor itu |
| Esc | Membatalkan |
| Alt+H | Bantuan: arahan `Help` aplikasi |

## Lihat juga

- [`WindowManagerDialog` dalam rujukan pustaka](../../../reference/navml/widgets/window_manager/window_manager.md#windowmanagerdialog)
- [WindowList](window-list.md), [Window](window.md), [Desktop](desktop.md), [Dialog](dialog.md)
- [Tetingkap dan menu](../10-windows-and-menus.md)
