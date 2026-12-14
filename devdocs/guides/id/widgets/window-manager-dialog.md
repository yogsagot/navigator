<!-- source: 52603f794f43 -->
# WindowManagerDialog

Jendela > Daftar (Alt+0): *Pengelola Jendela* milik DOS Navigator. Ia mendaftar jendela-jendela sebuah
[Desktop](desktop.md), yang teratas lebih dulu, dalam sebuah [WindowList](window-list.md); OK menjawab dengan jendela
di bawah kursor, Close menutup jendela itu dan tetap terbuka selama masih ada jendela tersisa.

![Windows Manager yang mendaftar tiga jendela](../../en/widgets/shots/window-manager-dialog.svg)

Desktop membukanya sendiri untuk perintah `WindowManager` (Alt+0, Win+0) dan memajukan jendela yang dipilih,
sehingga aplikasi biasanya tidak memerlukan apa pun selain tombol itu.

## Dalam markup

Sebuah dokumen diturunkan darinya untuk mengubah tulisannya atau halaman bantuan yang diminta tombol Help-nya; di
bagian yang ditulis tangan, daftarnya adalah `windows` dan tombol-tombolnya `pick`, `shut`, `abandon` dan `helper`:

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

Jalankan seperti kotak dialog lain, dari task yang dimulai handler, jangan pernah di-await di dalam handler:

```python
from navml.widgets.window_manager import WindowManagerDialog


async def pick_window(app, desktop) -> None:
    chosen = await WindowManagerDialog(desktop).execute(app)
    if chosen is not None:
        desktop.activate(chosen)
```

## Properti

| Nama | Artinya |
|---|---|
| `desktop` | Desktop yang jendela-jendelanya didaftar; argumen konstruktor. |
| `windows` | [WindowList](window-list.md)-nya. |
| `refresh()` | Mendaftar ulang jendela-jendela desktop yang terlihat, yang teratas lebih dulu. |
| `accept()` | Jendela di bawah kursor: jawaban kotak dialog. |
| `close_selected()` | Menutup jendela di bawah kursor, dengan bertanya lebih dulu jika perlu. |

Ia adalah [Dialog](dialog.md) berukuran 70 kali 14, setiap persegi panjangnya sama dengan aslinya. Close tampil
kelabu selama jendela di bawah kursor tidak `closable`, dan kotak dialog tertutup ketika jendela terakhir tertutup.

## Tombol

| Tombol | Fungsinya |
|---|---|
| Enter, Alt+K | Menjawab dengan jendela di bawah kursor |
| Alt+L | Menutup jendela itu |
| 1 .. 9 | Menjawab dengan jendela bernomor itu |
| Esc | Batal |
| Alt+H | Bantuan: perintah `Help` milik aplikasi |

## Lihat juga

- [`WindowManagerDialog` di referensi pustaka](../../../reference/navml/widgets/window_manager/window_manager.md#windowmanagerdialog)
- [WindowList](window-list.md), [Window](window.md), [Desktop](desktop.md), [Dialog](dialog.md)
- [Jendela dan menu](../10-windows-and-menus.md)
