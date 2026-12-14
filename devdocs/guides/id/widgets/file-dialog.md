<!-- source: f2df04e013b9 -->
# FileDialog

Sebuah kotak dialog utuh untuk menamai berkas, diketik atau dipilih dari direktori tempat berkas itu berada:
`TFileDialog` milik DOS Navigator. Isinya sebuah baris nama dengan riwayat, sebuah [FileList](file-list.md) untuk
direktori dan satu lagi untuk berkas, panel info, serta OK, Batal dan Bantuan. Jalankan, dan ia menjawab dengan path
lengkap, atau `None`.

![Kotak dialog berkas yang mendaftar direktori sebuah buku, kursor pada "notes.md"](../../en/widgets/shots/file-dialog.svg)

## Dalam markup

`FileDialog` sendiri adalah komponen markup, jadi kotak dialog dengan bentuk yang sama adalah dokumen yang
diturunkan darinya. Anak-anaknya mempertahankan id mereka: `target` ([Field](field.md) nama), `dirs` dan `files`
(daftar-daftarnya), `info` (panel info), serta `pick`, `abandon` dan `helper` (tombol-tombolnya).

```nml
from navml.widgets.dialog.file_dialog import FileDialog

#: Save a palette: the same dialog, its button called Save.
SavePaletteDialog(FileDialog):
    title: "Save palette"
```

```python
from navml.widgets.dialog.file_dialog import FileDialog


class SavePaletteDialog(FileDialog):  # the hand-written half
    def __init__(self, **kwargs) -> None:
        super().__init__(label="~F~ile name", wildcard="*.nss", ok_text="~S~ave", **kwargs)
```

## Dalam Python

<!-- shot: 64x21 -->
```python
import os
import tempfile
import time
from pathlib import Path

from navml.widgets.dialog.file_dialog import FileDialog

WHEN = time.mktime((2026, 11, 3, 14, 20, 0, 0, 0, -1))


def example() -> FileDialog:
    with tempfile.TemporaryDirectory() as scratch:
        book = Path(scratch)
        for name in ("drafts", "images"):
            (book / name).mkdir()
        for name, size in (("chapter-1.md", 18_204), ("chapter-2.md", 21_977),
                           ("notes.md", 3_412), ("outline.txt", 960)):
            (book / name).write_bytes(b"x" * size)
            os.utime(book / name, (WHEN, WHEN))
        for name in ("drafts", "images"):
            os.utime(book / name, (WHEN, WHEN))
        # The dialog reads the directory here, in its constructor.
        return FileDialog(title="Open file", label="~F~ile name", history_id="open_file", directory=book)
```

Contoh ini membuat direktorinya sendiri agar gambarnya sama di mana pun. Sebuah program menyebut direktori yang
sungguhan:

```python
from navml.widgets.dialog.file_dialog import FileDialog


async def open_file(app) -> None:
    dialog = FileDialog(title="Open file", label="~F~ile name", history_id="open_file",
                        directory="~/book", wildcard="*.md")
    path = await dialog.execute(app)       # a full path as a string, or None
    if path is not None:
        ...
```

`execute` di-await dari sebuah task, tidak pernah di dalam handler: handler memulainya dengan
`self.spawn(open_file(app))` ([Dialog](dialog.md) menjelaskan alasannya).

Apa yang dilakukan OK bergantung pada isi baris nama, dibaca relatif terhadap direktori yang didaftar:

- wildcard (`*.txt`) mendaftar direktori melaluinya, dan kotak dialog tetap terbuka;
- direktori didaftar, dan kotak dialog tetap terbuka;
- nama di dalam direktori yang ada menutup kotak dialog dengan path tersebut;
- selain itu dilaporkan, dan baris harus diketik ulang.

Daftar mana pun yang memegang keyboard memasukkan entrinya ke baris nama dan panel info saat kursor bergerak. Path
lengkap dicatat di riwayat `history_id`, sehingga `▐↓▌` milik baris itu menurunkan berkas-berkas yang dibuka
sebelumnya.

## Konstruktor

| Kata kunci | Bawaan | Artinya |
|---|---|---|
| `title` | `"Open file"` | Judul bingkai. |
| `label` | `"~N~ame"` | Nama baris nama. |
| `history_id` | `""` | Riwayat tempat path lengkap dicatat; `▐↓▌` milik baris itu menurunkannya. |
| `directory` | direktori saat ini | Direktori yang didaftar pertama kali. |
| `wildcard` | `"*"` | Berkas mana yang didaftar. |
| `hidden` | `False` | Apakah nama yang diawali titik didaftar. |
| `ok_text` | `"O~K~"` | Keterangan tombol OK (*Buka*, *Simpan*). |
| `unlisted` | `None` | Tempat yang tidak dapat didaftar kotak dialog ini (drive milik program lain): daftar-daftarnya tetap kosong, dan baris dijawab apa adanya seperti diketik. |

Setelah dibuat, `directory` dan `wildcard` adalah apa yang didaftar, dan `file_name()` adalah isi baris sebagai path
lengkap.

## Tombol

| Tombol | Fungsinya |
|---|---|
| Enter, atau klik ganda di sebuah daftar | OK |
| Tab, Shift+Tab | Kontrol berikutnya atau sebelumnya; daftar *Berkas* yang kosong dilewati |
| Left, Right | Kontrol sebelumnya atau berikutnya, kecuali selama baris nama memegang keyboard |
| Down di baris nama | Menurunkan riwayatnya |
| Mengetik di sebuah daftar | Mencari di dalamnya ([FileList](file-list.md)) |
| F1, Bantuan | Perintah `Help`, untuk ditangani aplikasi |

## Lihat juga

- [`FileDialog` di referensi pustaka](../../../reference/navml/widgets/dialog/file_dialog/file_dialog.md#filedialog)
- [FileList](file-list.md), [HistoryList](history-list.md), [Dialog](dialog.md)
- [Kotak dialog dan kontrol](../09-dialogs-and-controls.md)
