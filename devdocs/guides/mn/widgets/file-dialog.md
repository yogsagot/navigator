<!-- source: f2df04e013b9 -->
# FileDialog

Файлыг нэрлэх бүтэн харилцах цонх, нэрийг бичих эсвэл түүний байгаа директороос сонгоно: DOS Navigator-ийн
`TFileDialog`. Энэ нь түүхтэй нэрийн мөр, директоруудын нэг ба файлуудын нэг [FileList](file-list.md), мэдээллийн
хэсэг, мөн OK, *Болих* ба *Тусламж* товчнуудаас бүрдэнэ. Ажиллуулахад бүтэн замыг эсвэл `None`-ийг хариу болгон
буцаана.

![Номын директорыг жагсаасан файлын харилцах цонх, заагч "notes.md" дээр](../../en/widgets/shots/file-dialog.svg)

## Тэмдэглэгээнд

`FileDialog` өөрөө тэмдэглэгээний компонент тул ижил хэлбэртэй харилцах цонх нь түүнээс удамшсан баримт бичиг байна.
Түүний хүүхдүүд id-аа хадгална: `target` (нэрийн [Field](field.md)), `dirs` ба `files` (жагсаалтууд), `info`
(хэсэг), мөн `pick`, `abandon` ба `helper` (товчнууд).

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

## Python-д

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

Зураг хаа сайгүй адилхан байхын тулд жишээ өөрийн гэсэн директор үүсгэдэг. Програм бодит директорыг нэрлэнэ:

```python
from navml.widgets.dialog.file_dialog import FileDialog


async def open_file(app) -> None:
    dialog = FileDialog(title="Open file", label="~F~ile name", history_id="open_file",
                        directory="~/book", wildcard="*.md")
    path = await dialog.execute(app)       # a full path as a string, or None
    if path is not None:
        ...
```

`execute`-ийг даалгавраас хүлээдэг (await), хэзээ ч боловсруулагч дотор биш: боловсруулагч үүнийг
`self.spawn(open_file(app))`-ээр эхлүүлнэ (яагаад гэдгийг [Dialog](dialog.md) тайлбарлана).

OK юу хийх нь жагсаасан директороос харьцангуйгаар уншсан нэрийн мөрөнд юу бичигдсэнээс хамаарна:

- орлуулах тэмдэгт (`*.txt`) нь директорыг түүгээр шүүж жагсаах бөгөөд харилцах цонх нээлттэй үлдэнэ;
- директорыг жагсаах бөгөөд харилцах цонх нээлттэй үлдэнэ;
- байгаа директор доторх нэр нь харилцах цонхыг тэр замаар хаана;
- бусад бүх зүйлийг мэдэгдэх бөгөөд мөрийг дахин бичих шаардлагатай.

Гарыг барьж буй аль ч жагсаалт заагч хөдлөх тусам өөрийн мөрийг нэрийн мөр ба мэдээллийн хэсэгт тавина. Бүтэн зам нь
`history_id` түүхэнд бичигдэх тул мөрийн `▐↓▌` нь өмнө нээсэн файлуудыг унжуулна.

## Байгуулагч (constructor)

| Түлхүүр үг | Анхдагч утга | Юу вэ |
|---|---|---|
| `title` | `"Open file"` | Хүрээний гарчиг. |
| `label` | `"~N~ame"` | Нэрийн мөрийг юу гэж нэрлэх. |
| `history_id` | `""` | Бүтэн зам бичигдэх түүх; мөрийн `▐↓▌` үүнийг унжуулна. |
| `directory` | одоогийнх | Эхлээд жагсаах директор. |
| `wildcard` | `"*"` | Аль файлуудыг жагсаах. |
| `hidden` | `False` | Цэгээр эхэлсэн нэрсийг жагсаах эсэх. |
| `ok_text` | `"O~K~"` | OK товчны бичвэр (*Open*, *Save*). |
| `unlisted` | `None` | Энэ харилцах цонхны жагсааж чадахгүй газар (өөр програмын диск): жагсаалтууд хоосон үлдэж, мөрийг бичсэнээр нь хариулна. |

Байгуулсны дараа `directory` ба `wildcard` нь жагсааж буй зүйл, `file_name()` нь мөрийг бүтэн зам болгосон утга байна.

## Товчнууд

| Товч | Юу хийдэг |
|---|---|
| Enter, эсвэл жагсаалтад давхар дарах | OK |
| Tab, Shift+Tab | Дараагийн эсвэл өмнөх удирдлагын элемент; хоосон *Файлууд* жагсаалтыг алгасна |
| Left, Right | Өмнөх эсвэл дараагийн удирдлагын элемент, нэрийн мөр гарыг барьж буй үеэс бусад үед |
| Нэрийн мөрөнд Down | Түүний түүхийг унжуулах |
| Жагсаалтад бичих | Түүнд хайх ([FileList](file-list.md)) |
| F1, *Тусламж* | Програмын боловсруулах `Help` тушаал |

## Мөн үзнэ үү

- [Сангийн лавлах дахь `FileDialog`](../../../reference/navml/widgets/dialog/file_dialog/file_dialog.md#filedialog)
- [FileList](file-list.md), [HistoryList](history-list.md), [Dialog](dialog.md)
- [Харилцах цонх ба удирдлагын элементүүд](../09-dialogs-and-controls.md)
