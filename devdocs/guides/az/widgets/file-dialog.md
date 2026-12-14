<!-- source: f2df04e013b9 -->
# FileDialog

Faylı adlandırmaq üçün bütöv dialoq, ad yazılır və ya faylın olduğu qovluqdan seçilir: DOS Navigator-un
`TFileDialog`-u. O, tarixçəsi olan ad sətrindən, qovluqların və faylların iki [FileList](file-list.md)-indən, məlumat
panelindən və OK, Ləğv et və Kömək düymələrindən ibarətdir. İşə salın, o tam yolu və ya `None` qaytarır.

![Kitabın qovluğunu göstərən fayl dialoqu, kursor "notes.md" üzərində](../../en/widgets/shots/file-dialog.svg)

## Nişanlamada

`FileDialog`-un özü nişanlama komponentidir, ona görə də eyni formalı dialoq ondan törəyən sənəddir. Onun uşaq
elementləri öz id-lərini saxlayır: `target` (ad [Field](field.md)-i), `dirs` və `files` (siyahılar), `info` (panel),
həmçinin `pick`, `abandon` və `helper` (düymələr).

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

## Python-da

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

Nümunə öz qovluğunu yaradır ki, şəkil hər yerdə eyni olsun. Proqram isə real qovluğu göstərir:

```python
from navml.widgets.dialog.file_dialog import FileDialog


async def open_file(app) -> None:
    dialog = FileDialog(title="Open file", label="~F~ile name", history_id="open_file",
                        directory="~/book", wildcard="*.md")
    path = await dialog.execute(app)       # a full path as a string, or None
    if path is not None:
        ...
```

`execute` heç vaxt emaledicinin içində deyil, tapşırıqdan gözlənilir (await): emaledici onu
`self.spawn(open_file(app))` ilə başladır (səbəbini [Dialog](dialog.md) izah edir).

OK-nin nə etdiyi ad sətrində yazılandan asılıdır; bu, göstərilən qovluğa nisbətən oxunur:

- şablon (`*.txt`) qovluğu onun vasitəsilə göstərir və dialoq açıq qalır;
- qovluq göstərilir və dialoq açıq qalır;
- mövcud qovluqdakı ad dialoqu həmin yolla bağlayır;
- qalan hər şey barədə xəbər verilir və sətri yenidən yazmaq lazımdır.

Klaviatura hansı siyahıdadırsa, kursor hərəkət etdikcə o öz elementini ad sətrinə və məlumat panelinə qoyur. Tam
yol `history_id` tarixçəsinə yazılır, ona görə də sətrin `▐↓▌`-u əvvəl açılmış faylları açılan siyahıda göstərir.

## Konstruktor

| Açar söz | Standart | Nədir |
|---|---|---|
| `title` | `"Open file"` | Çərçivənin başlığı. |
| `label` | `"~N~ame"` | Ad sətrinin necə adlandığı. |
| `history_id` | `""` | Tam yolun yazıldığı tarixçə; sətrin `▐↓▌`-u onu açır. |
| `directory` | cari qovluq | İlk göstərilən qovluq. |
| `wildcard` | `"*"` | Hansı faylların göstərildiyi. |
| `hidden` | `False` | Nöqtə ilə başlayan adların göstərilib-göstərilmədiyi. |
| `ok_text` | `"O~K~"` | OK düyməsinin başlığı (*Aç*, *Saxla*). |
| `unlisted` | `None` | Bu dialoqun göstərə bilmədiyi yer (başqa proqramın sürücüsü): siyahılar boş qalır və sətir yazıldığı kimi cavab verilir. |

Qurulduqdan sonra `directory` və `wildcard` göstərilənlərdir, `file_name()` isə tam yol kimi sətirdir.

## Düymələr

| Düymə | Nə edir |
|---|---|
| Enter və ya siyahıda cüt klik | OK |
| Tab, Shift+Tab | Növbəti və ya əvvəlki idarəetmə elementi; boş *Fayllar* siyahısı ötürülür |
| Left, Right | Əvvəlki və ya növbəti idarəetmə elementi, ad sətrində klaviatura olduğu vaxtdan başqa |
| Ad sətrində Down | Onun tarixçəsini açmaq |
| Siyahıda yazmaq | Onda axtarmaq ([FileList](file-list.md)) |
| F1, Kömək | Tətbiqin emal etməsi üçün `Help` əmri |

## Həmçinin baxın

- [`FileDialog` kitabxana arayışında](../../../reference/navml/widgets/dialog/file_dialog/file_dialog.md#filedialog)
- [FileList](file-list.md), [HistoryList](history-list.md), [Dialog](dialog.md)
- [Dialoqlar və idarəetmə elementləri](../09-dialogs-and-controls.md)
