<!-- source: f2df04e013b9 -->
# FileDialog

Faylni nomlash uchun butun bir muloqot oynasi: nom yoziladi yoki u turgan katalogdan tanlanadi; DOS Navigator ning
`TFileDialog` i. U tarixli nom satri, kataloglar uchun bitta va fayllar uchun bitta [FileList](file-list.md),
maʼlumot paneli hamda OK, *Bekor* va *Yordam* tugmalaridan iborat. Uni ishga tushiring -- u toʻliq yoʻl yoki `None`
bilan javob beradi.

![Kitob katalogini roʻyxatlayotgan fayl muloqot oynasi, kursor "notes.md" da](../../en/widgets/shots/file-dialog.svg)

## Belgilashda

`FileDialog` ning oʻzi belgilash komponenti, shuning uchun xuddi shu shakldagi muloqot oynasi undan hosil qilingan
hujjatdir. Uning bola vidjetlari oʻz id larini saqlaydi: `target` (nom [Field](field.md) i), `dirs` va `files`
(roʻyxatlar), `info` (panel) hamda `pick`, `abandon` va `helper` (tugmalar).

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

## Python da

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

Rasm hamma joyda bir xil chiqishi uchun misol oʻz katalogini yaratadi. Dastur esa haqiqiy katalogni nomlaydi:

```python
from navml.widgets.dialog.file_dialog import FileDialog


async def open_file(app) -> None:
    dialog = FileDialog(title="Open file", label="~F~ile name", history_id="open_file",
                        directory="~/book", wildcard="*.md")
    path = await dialog.execute(app)       # a full path as a string, or None
    if path is not None:
        ...
```

`execute` vazifa ichidan kutiladi (await), hech qachon ishlovchi ichida emas: ishlovchi uni
`self.spawn(open_file(app))` bilan boshlaydi (nima uchunligini [Dialog](dialog.md) tushuntiradi).

OK nima qilishi nom satrida nima yozilganiga bogʻliq; u roʻyxatlangan katalogga nisbatan oʻqiladi:

- almashtiruvchi belgili niqob (`*.txt`) katalogni shu niqob orqali roʻyxatlaydi va muloqot oynasi ochiq qoladi;
- katalog roʻyxatlanadi va muloqot oynasi ochiq qoladi;
- mavjud katalogdagi nom muloqot oynasini shu yoʻl bilan yopadi;
- boshqa har qanday narsa haqida xabar beriladi va satrni qayta yozish kerak boʻladi.

Klaviatura qaysi roʻyxatda boʻlsa, kursor harakatlanganda oʻsha roʻyxat oʻz yozuvini nom satriga va maʼlumot paneliga
qoʻyadi. Toʻliq yoʻl `history_id` tarixiga yoziladi, shuning uchun satrning `▐↓▌` tugmasi avval ochilgan fayllar
roʻyxatini ochadi.

## Konstruktor

| Kalit soʻz | Standart | Nima u |
|---|---|---|
| `title` | `"Open file"` | Ramka sarlavhasi. |
| `label` | `"~N~ame"` | Nom satri qanday ataladi. |
| `history_id` | `""` | Toʻliq yoʻl yoziladigan tarix; satrning `▐↓▌` tugmasi uni ochadi. |
| `directory` | joriy katalog | Birinchi roʻyxatlanadigan katalog. |
| `wildcard` | `"*"` | Qaysi fayllar roʻyxatlanadi. |
| `hidden` | `False` | Nuqta bilan boshlanadigan nomlar roʻyxatlanadimi. |
| `ok_text` | `"O~K~"` | OK tugmasining sarlavhasi (*Ochish*, *Saqlash*). |
| `unlisted` | `None` | Bu muloqot oynasi roʻyxatlay olmaydigan joy (boshqa dasturning diski): roʻyxatlar boʻsh qoladi va satrga yozilganicha javob beriladi. |

Yaratilgandan keyin `directory` va `wildcard` roʻyxatlangan narsani bildiradi, `file_name()` esa satrni toʻliq yoʻl
sifatida beradi.

## Tugmalar

| Tugma | Nima qiladi |
|---|---|
| Enter yoki roʻyxatda ikki marta bosish | OK |
| Tab, Shift+Tab | Keyingi yoki oldingi boshqaruv elementi; boʻsh *Fayllar* roʻyxati oʻtkazib yuboriladi |
| Left, Right | Oldingi yoki keyingi boshqaruv elementi, klaviatura nom satrida boʻlgan holatdan tashqari |
| Nom satrida Down | Uning tarixini ochish |
| Roʻyxatda yozish | Unda qidirish ([FileList](file-list.md)) |
| F1, *Yordam* | `Help` buyrugʻi, uni ilova bajaradi |

## Shuningdek qarang

- [`FileDialog` kutubxona maʼlumotnomasida](../../../reference/navml/widgets/dialog/file_dialog/file_dialog.md#filedialog)
- [FileList](file-list.md), [HistoryList](history-list.md), [Dialog](dialog.md)
- [Muloqot oynalari va boshqaruv elementlari](../09-dialogs-and-controls.md)
