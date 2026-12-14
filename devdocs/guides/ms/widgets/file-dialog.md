<!-- source: f2df04e013b9 -->
# FileDialog

Satu kotak dialog lengkap untuk menamakan fail, sama ada ditaip atau dipilih daripada direktori tempat ia berada: `TFileDialog` DOS Navigator. Ia terdiri daripada baris nama dengan sejarah, satu [FileList](file-list.md) bagi direktori dan satu bagi fail, anak tetingkap maklumat, serta OK, Batal dan Bantuan. Jalankannya dan ia menjawab dengan laluan penuh, atau `None`.

![Kotak dialog fail menyenaraikan direktori sebuah buku, kursor pada "notes.md"](../../en/widgets/shots/file-dialog.svg)

## Dalam penanda

`FileDialog` sendiri ialah komponen penanda, maka kotak dialog yang sama bentuknya ialah dokumen yang diterbitkan daripadanya. Anak-anaknya mengekalkan id mereka: `target` ([Field](field.md) nama), `dirs` dan `files` (senarai), `info` (anak tetingkap) serta `pick`, `abandon` dan `helper` (butang).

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

Contoh ini membuat direktorinya sendiri supaya gambarnya sama di mana-mana. Sesebuah program menamakan direktori sebenar:

```python
from navml.widgets.dialog.file_dialog import FileDialog


async def open_file(app) -> None:
    dialog = FileDialog(title="Open file", label="~F~ile name", history_id="open_file",
                        directory="~/book", wildcard="*.md")
    path = await dialog.execute(app)       # a full path as a string, or None
    if path is not None:
        ...
```

`execute` ditunggu (await) daripada tugasan, tidak sekali-kali di dalam pengendali: pengendali memulakannya dengan `self.spawn(open_file(app))` ([Dialog](dialog.md) menerangkan sebabnya).

Apa yang dilakukan oleh OK bergantung pada isi baris nama, dibaca secara relatif kepada direktori yang disenaraikan:

- kad bebas (`*.txt`) menyenaraikan direktori melaluinya, dan kotak dialog kekal terbuka;
- direktori disenaraikan, dan kotak dialog kekal terbuka;
- nama dalam direktori yang wujud menutup kotak dialog dengan laluan itu;
- selain itu dilaporkan, dan baris itu perlu ditaip semula.

Mana-mana senarai yang memegang papan kekunci meletakkan entrinya ke dalam baris nama dan anak tetingkap maklumat apabila kursor bergerak. Laluan penuh direkodkan dalam sejarah `history_id`, maka `▐↓▌` baris itu melungsurkan fail yang dibuka sebelum ini.

## Pembina (constructor)

| Kata kunci | Lalai | Maksudnya |
|---|---|---|
| `title` | `"Open file"` | Tajuk bingkai. |
| `label` | `"~N~ame"` | Nama baris nama. |
| `history_id` | `""` | Sejarah tempat laluan penuh direkodkan; `▐↓▌` baris itu melungsurkannya. |
| `directory` | direktori semasa | Direktori yang disenaraikan dahulu. |
| `wildcard` | `"*"` | Fail mana yang disenaraikan. |
| `hidden` | `False` | Sama ada nama yang bermula dengan titik disenaraikan. |
| `ok_text` | `"O~K~"` | Kapsyen butang OK (*Buka*, *Simpan*). |
| `unlisted` | `None` | Tempat yang tidak dapat disenaraikan oleh kotak dialog ini (pemacu program lain): senarai kekal kosong, dan baris itu dijawab seperti yang ditaip. |

Selepas pembinaan, `directory` dan `wildcard` ialah apa yang disenaraikan dan `file_name()` ialah baris itu sebagai laluan penuh.

## Kekunci

| Kekunci | Fungsinya |
|---|---|
| Enter, atau klik dua kali dalam senarai | OK |
| Tab, Shift+Tab | Kawalan seterusnya atau sebelumnya; senarai *Fail* yang kosong dilangkau |
| Left, Right | Kawalan sebelumnya atau seterusnya, kecuali semasa baris nama memegang papan kekunci |
| Down dalam baris nama | Melungsurkan sejarahnya |
| Menaip dalam senarai | Mencari di dalamnya ([FileList](file-list.md)) |
| F1, Bantuan | Arahan `Help`, untuk dikendalikan oleh aplikasi |

## Lihat juga

- [`FileDialog` dalam rujukan pustaka](../../../reference/navml/widgets/dialog/file_dialog/file_dialog.md#filedialog)
- [FileList](file-list.md), [HistoryList](history-list.md), [Dialog](dialog.md)
- [Kotak dialog dan kawalan](../09-dialogs-and-controls.md)
