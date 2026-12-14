<!-- source: 1c0cf3dcafd1 -->
# Desktop

Lapisan tempat tetingkap berada: `TDeskTop` Turbo Vision, tanpa latar belakangnya. Ia menyimpan susunan tetingkap (yang teratas memegang papan kekunci), menomborkannya 1 hingga 9, dan menjalankan arahan tetingkap: zum, seterusnya, tutup, jubin, lata, senarai. Desktop tidak melukis apa-apa sendiri, jadi apa sahaja yang berada di belakangnya kelihatan di antara tetingkap; di sini, itulah corak desktop DOS Navigator.

![Dua tetingkap bertindih pada desktop, yang kedua di atas dan aktif](../../en/widgets/shots/desktop.svg)

## Dalam penanda

Tetingkap yang diisytiharkan sebagai anak desktop berada padanya sejak awal, bernombor mengikut susunan; yang terakhir berada di atas. Segi empat tepatnya ialah keadaan yang diubah oleh pengguna, jadi ia diberikan dengan `=`, tidak pernah diikat.

```nml
from navml.widgets.desktop import Desktop
from navml.widgets.dialog.list_viewer import ListViewer
from navml.widgets.window import Window

#: Two windows to start with.
Workspace(Desktop):
    Window:
        id: folders
        title: "Folders"
        x = 2
        y = 1
        width = 26
        height = 9

        ListViewer:
            items: ["bin", "docs", "src", "tests"]
            framed: False
            anchors:
                fill: 1

    Window:
        id: notes
        title: "Notes"
        x = 18
        y = 4
        width = 34
        height = 10

        ListViewer:
            items: ["Release on Friday", "Answer the mail", "Back up /srv"]
            framed: False
            anchors:
                fill: 1
```

Letakkan desktop di tempat tetingkap boleh pergi, biasanya memenuhi jalur antara bar menu dan bar kekunci; saiznya diikat oleh sesiapa yang meletakkannya, dan setiap tetingkap ditarik balik ke atasnya apabila ia mengecil.

## Dalam Python

`open()` menambah tetingkap di atas, menomborkannya dan memberinya papan kekunci:

<!-- shot: 56x16 -->
```python
from navml.widgets.desktop import Desktop
from navml.widgets.dialog.list_viewer import ListViewer
from navml.widgets.window import Window


def example() -> Desktop:
    desktop = Desktop(width=56, height=16)
    for title, x, y, items in (("Folders", 2, 1, ["bin", "docs", "src", "tests"]),
                               ("Notes", 18, 4, ["Release on Friday", "Answer the mail", "Back up /srv"])):
        window = Window(title=title, x=x, y=y, width=34 if title == "Notes" else 26, height=10)
        lines = ListViewer(parent=window, items=items, framed=False)
        lines.pin_edges(left=1, top=1, right=1, bottom=1)
        desktop.open(window)
    return desktop
```

Kemudian, semasa aplikasi berjalan:

```python
from navml.widgets.desktop import Desktop
from navml.widgets.window import Window

desktop = Desktop()
notes = desktop.open(Window(title="Notes", x=2, y=1, width=30, height=10))
log = desktop.open(Window(title="Log", x=10, y=4, width=30, height=10))
desktop.active_window          # log: the last opened is on top
desktop.activate(notes)        # bring it forward, with the control that had its keyboard
desktop.window_numbered(1)     # notes: Win+1, or Alt+Shift+F1
desktop.tile()                 # Window > Tile; also cascade() and close_all()
```

## Sifat dan kaedah

| Nama | Maksudnya |
|---|---|
| `active_window` | Tetingkap teratas, yang memegang papan kekunci; `None` pada desktop kosong. Reaktif. |
| `open_windows` | Tetingkap mengikut susunan ia datang, tuple yang diganti apabila satu dibuka atau ditutup. Reaktif: ikat kepadanya untuk menyenaraikannya. |
| `open(window)` | Letakkan tetingkap di atas, nomborkannya dan berikan papan kekunci kepadanya. |
| `activate(window)` | Naikkan tetingkap dan kembalikan kepadanya kawalan yang terakhir memegang papan kekuncinya. |
| `close_window(window)` | Keluarkan tetingkap; yang seterusnya diaktifkan dan nombornya dirapatkan. |
| `windows()` | Tetingkap, dari bawah ke atas. |
| `window_numbered(n)` | Tetingkap bernombor *n*, jika ada. |
| `next_window()`, `previous_window()` | Aktifkan tetingkap seterusnya atau sebelumnya. |
| `tile()`, `cascade()`, `close_all()` | *Tetingkap > Jubin*, *Lata* dan *Tutup semua* DOS Navigator. |

## Peristiwa dan kekunci

| Peristiwa | Bila |
|---|---|
| `OpenedEvent` | Satu tetingkap telah dibuka semasa aplikasi berjalan. |
| `EmptiedEvent` | Tetingkap terakhir telah ditutup. |

| Kekunci | Fungsinya |
|---|---|
| Ctrl+F5 | Ubah saiz atau alihkan tetingkap aktif |
| Alt+Z | Zum tetingkap aktif |
| F9, Shift+F9 | Tetingkap seterusnya atau sebelumnya |
| Ctrl+F4 | Tutup tetingkap aktif |
| Alt+0, Win+0 | Senarai tetingkap |
| Win+1 .. Win+9, Alt+Shift+F1 .. F9 | Tetingkap bernombor itu |

Kekunci sampai ke desktop selepas anak-anak tetingkap aktif itu sendiri, jadi sesebuah tetingkap boleh mengambil satu untuk dirinya.

## Lihat juga

- [`Desktop` dalam rujukan pustaka](../../../reference/navml/widgets/desktop/desktop.md#desktop)
- [Window](window.md), [WindowList](window-list.md), [WindowStrip](window-strip.md), [WindowManagerDialog](window-manager-dialog.md)
- [Tetingkap dan menu](../10-windows-and-menus.md)
