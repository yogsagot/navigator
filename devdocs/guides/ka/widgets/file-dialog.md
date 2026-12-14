<!-- source: f2df04e013b9 -->
# FileDialog

მთლიანი დიალოგური ფანჯარა ფაილის დასასახელებლად, აკრეფილის ან იმ დირექტორიიდან არჩეულის, სადაც ის არის: DOS Navigator-ის `TFileDialog`. ის შედგება სახელის ხაზისგან ისტორიით, დირექტორიების [FileList](file-list.md)-ისა და ფაილების მეორე ასეთი სიისგან, საინფორმაციო პანელისა და ღილაკებისგან OK, გაუქმება და ცნობარი. გაუშვით და ის სრულ ბილიკს უპასუხებს, ან `None`-ს.

![ფაილის დიალოგი, რომელიც წიგნის დირექტორიას აჩვენებს, კურსორი „notes.md“-ზე](../../en/widgets/shots/file-dialog.svg)

## მარკირებაში

`FileDialog` თავად მარკირების კომპონენტია, ამიტომ იმავე ფორმის დიალოგი არის დოკუმენტი, რომელიც მისგან მემკვიდრეობს. მისი შვილები თავიანთ id-ებს ინარჩუნებენ: `target` (სახელის [Field](field.md)), `dirs` და `files` (სიები), `info` (პანელი) და `pick`, `abandon` და `helper` (ღილაკები).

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

## Python-ში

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

მაგალითი საკუთარ დირექტორიას ქმნის, რომ სურათი ყველგან ერთნაირი იყოს. პროგრამა ნამდვილს ასახელებს:

```python
from navml.widgets.dialog.file_dialog import FileDialog


async def open_file(app) -> None:
    dialog = FileDialog(title="Open file", label="~F~ile name", history_id="open_file",
                        directory="~/book", wildcard="*.md")
    path = await dialog.execute(app)       # a full path as a string, or None
    if path is not None:
        ...
```

`execute`-ს ელოდებიან (await) ამოცანიდან, არასოდეს დამმუშავებლის შიგნით: დამმუშავებელი მას `self.spawn(open_file(app))`-ით იწყებს (რატომ, ხსნის [Dialog](dialog.md)).

რას აკეთებს OK, დამოკიდებულია იმაზე, რა წერია სახელის ხაზში, ნაჩვენები დირექტორიის მიმართ წაკითხული:

- შაბლონი (`*.txt`) დირექტორიას მისი გავლით აჩვენებს და დიალოგი ღია რჩება;
- დირექტორია ნაჩვენები ხდება და დიალოგი ღია რჩება;
- არსებულ დირექტორიაში მყოფი სახელი დიალოგს ამ ბილიკით ხურავს;
- ყველაფერი დანარჩენის შესახებ ეცნობება და ხაზი თავიდან უნდა აიკრიფოს.

რომელ სიასაც აქვს კლავიატურა, ის კურსორის მოძრაობისას თავის ელემენტს სახელის ხაზსა და საინფორმაციო პანელში სვამს. სრული ბილიკი `history_id`-ის ისტორიაში იწერება, ამიტომ ხაზის `▐↓▌` ადრე გახსნილ ფაილებს ჩამოშლის.

## კონსტრუქტორი

| საკვანძო არგუმენტი | ნაგულისხმევი | რა არის |
|---|---|---|
| `title` | `"Open file"` | ჩარჩოს სათაური. |
| `label` | `"~N~ame"` | რა ჰქვია სახელის ხაზს. |
| `history_id` | `""` | ისტორია, რომელშიც სრული ბილიკი იწერება; ხაზის `▐↓▌` მას ჩამოშლის. |
| `directory` | მიმდინარე | პირველად ნაჩვენები დირექტორია. |
| `wildcard` | `"*"` | რომელი ფაილები ჩანს. |
| `hidden` | `False` | ჩანს თუ არა წერტილით დაწყებული სახელები. |
| `ok_text` | `"O~K~"` | ღილაკის OK წარწერა (*გახსნა*, *შენახვა*). |
| `unlisted` | `None` | ადგილი, რომლის ჩვენებაც ამ დიალოგს არ შეუძლია (სხვა პროგრამის დისკი): სიები ცარიელი რჩება და ხაზი ისე მიიღება, როგორც აიკრიფა. |

შექმნის შემდეგ `directory` და `wildcard` ის არის, რაც ნაჩვენებია, ხოლო `file_name()` ხაზია სრული ბილიკის სახით.

## ღილაკები

| ღილაკი | რას აკეთებს |
|---|---|
| Enter, ან ორმაგი დაწკაპუნება სიაში | OK |
| Tab, Shift+Tab | შემდეგი ან წინა მართვის ელემენტი; ცარიელი სია *ფაილები* გამოიტოვება |
| Left, Right | წინა ან შემდეგი მართვის ელემენტი, გარდა იმ დროისა, როცა კლავიატურა სახელის ხაზს აქვს |
| Down სახელის ხაზში | მისი ისტორიის ჩამოშლა |
| აკრეფა სიაში | მასში ძებნა ([FileList](file-list.md)) |
| F1, ცნობარი | ბრძანება `Help`, რომელსაც აპლიკაცია ამუშავებს |

## იხილეთ აგრეთვე

- [`FileDialog` ბიბლიოთეკის ცნობარში](../../../reference/navml/widgets/dialog/file_dialog/file_dialog.md#filedialog)
- [FileList](file-list.md), [HistoryList](history-list.md), [Dialog](dialog.md)
- [დიალოგები და მართვის ელემენტები](../09-dialogs-and-controls.md)
