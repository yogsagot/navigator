<!-- source: f2df04e013b9 -->
# FileDialog

Bir dosyayı adlandırmak için eksiksiz bir iletişim kutusu; ad yazılır ya da bulunduğu dizinden seçilir: DOS
Navigator'ın `TFileDialog`'u. Geçmişi olan bir ad satırı, dizinler için bir [FileList](file-list.md) ile dosyalar için bir
başkası, bir bilgi bölmesi ve OK, Cancel ve Help düğmelerinden oluşur. Çalıştırın; tam yolu ya da `None` yanıtını
verir.

!["notes.md" üzerinde imleçle bir kitabın dizinini listeleyen dosya iletişim kutusu](../../en/widgets/shots/file-dialog.svg)

## İşaretleme dilinde

`FileDialog`'un kendisi bir işaretleme bileşenidir, bu yüzden aynı biçimde bir iletişim kutusu ondan türeyen bir
belgedir. Alt öğeleri kimliklerini korur: `target` (ad [Field](field.md)'ı), `dirs` ve `files` (listeler), `info`
(bölme) ile `pick`, `abandon` ve `helper` (düğmeler).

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

## Python'da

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

Örnek kendi dizinini oluşturur, böylece resim her yerde aynı olur. Bir program gerçek bir dizin verir:

```python
from navml.widgets.dialog.file_dialog import FileDialog


async def open_file(app) -> None:
    dialog = FileDialog(title="Open file", label="~F~ile name", history_id="open_file",
                        directory="~/book", wildcard="*.md")
    path = await dialog.execute(app)       # a full path as a string, or None
    if path is not None:
        ...
```

`execute` bir görevden beklenir (await), hiçbir zaman bir işleyicinin içinde değil: bir işleyici onu
`self.spawn(open_file(app))` ile başlatır (nedenini [Dialog](dialog.md) açıklar).

OK'in ne yaptığı ad satırının ne dediğine bağlıdır; satır listelenen dizine göre okunur:

- bir joker karakter (`*.txt`) dizini onun süzgecinden geçirerek listeler ve iletişim kutusu açık kalır;
- bir dizin listelenir ve iletişim kutusu açık kalır;
- var olan bir dizindeki bir ad iletişim kutusunu o yolla kapatır;
- başka her şey bildirilir ve satırın yeniden yazılması gerekir.

Klavye hangi listedeyse, imleç hareket ettikçe o listenin girdisini ad satırına ve bilgi bölmesine koyar. Tam yol
`history_id` geçmişine kaydedilir, böylece satırın `▐↓▌`'ı daha önce açılan dosyaları açar.

## Kurucu

| Anahtar sözcük | Varsayılan | Nedir |
|---|---|---|
| `title` | `"Open file"` | Çerçevenin başlığı. |
| `label` | `"~N~ame"` | Ad satırının adı. |
| `history_id` | `""` | Tam yolun kaydedildiği geçmiş; satırın `▐↓▌`'ı onu açar. |
| `directory` | geçerli dizin | İlk listelenen dizin. |
| `wildcard` | `"*"` | Hangi dosyaların listelendiği. |
| `hidden` | `False` | Nokta ile başlayan adların listelenip listelenmediği. |
| `ok_text` | `"O~K~"` | OK düğmesinin başlığı (*Open*, *Save*). |
| `unlisted` | `None` | Bu iletişim kutusunun listeleyemediği bir yer (başka bir programın sürücüsü): listeler boş kalır ve satır yazıldığı gibi yanıtlanır. |

Kurulumdan sonra `directory` ve `wildcard` listelenen şeydir, `file_name()` ise satırın tam yol olarak hâlidir.

## Tuşlar

| Tuş | Ne yapar |
|---|---|
| Enter ya da bir listede çift tıklama | OK |
| Tab, Shift+Tab | Sonraki ya da önceki denetim öğesi; boş bir *Files* listesi atlanır |
| Left, Right | Önceki ya da sonraki denetim öğesi; ad satırında klavye varken değil |
| Ad satırında Down | Geçmişini açar |
| Bir listede yazmak | Onda arar ([FileList](file-list.md)) |
| F1, Help | Uygulamanın işlemesi için `Help` komutu |

## Ayrıca bakınız

- [`FileDialog`, kütüphane başvurusunda](../../../reference/navml/widgets/dialog/file_dialog/file_dialog.md#filedialog)
- [FileList](file-list.md), [HistoryList](history-list.md), [Dialog](dialog.md)
- [İletişim kutuları ve denetim öğeleri](../09-dialogs-and-controls.md)
