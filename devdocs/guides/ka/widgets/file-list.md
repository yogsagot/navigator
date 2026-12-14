<!-- source: cef12f25ee01 -->
# FileList

ფაილის დიალოგის ერთ-ერთი სია, მისი ფაილების ან საქაღალდეების: DOS Navigator-ის `TFileList` და `TDirectoryList`. ეს
არის `FileItem` ჩანაწერების [ListViewer](list-viewer.md); საქაღალდის სახელი `/`-ით მთავრდება, ხოლო აკრეფა სიაში
ძებნას იწყებს. მის გვერდით დგას `FileInfoPane`, ორი ხაზი ფაილის დიალოგის სიების ქვემოთ, რომლებიც ამბობს, სად არიან
ისინი და რაზე დგას კურსორი.

![საქაღალდეები და ფაილები ორ სიაში, მათ ქვემოთ საინფორმაციო პანელი, რომელიც „notes.md“-ს აღწერს](../../en/widgets/shots/file-list.svg)

## მარკირებაში

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.file_list import FileInfoPane, FileList
from navml.widgets.dialog.label import Label

#: Pick a file from one directory.
PickDialog(Dialog):
    modal_width: 50
    modal_height: 16
    title: "Pick a file"

    Label:
        x: 2
        y: 2
        width: dirs.width
        text: "~D~irectories"
        link: dirs

    FileList:
        id: dirs
        framed: False
        x: 3
        y: 3
        width: 14
        height: 6

    Label:
        x: 19
        y: 2
        width: files.width
        text: "~F~iles"
        link: files

    FileList:
        id: files
        framed: False
        x: 20
        y: 3
        height: 6
        anchors:
            right: 3

    FileInfoPane:
        id: info
        y: 9
        height: 2
        anchors:
            left: 1
            right: 1
```

სიები Python-იდან `show(items)`-ით ივსება, რომელიც სიას თავიდან აჩვენებს და ძებნას თავიდან იწყებს. Enter ან
ორმაგი დაწკაპუნება ელემენტით აგზავნის მოვლენას `ChosenEvent`, რომელიც Python-ის ნახევარს `on_files_chosen`-ად და
`on_dirs_chosen`-ად აღწევს. პანელი მიჰყვება იმას, რასაც პროგრამა მის `item`-ში ჩადებს. [FileDialog](file-dialog.md)
არის ეს ყველაფერი ერთმანეთთან დაკავშირებული.

## Python-ში

<!-- shot: 54x18 -->
```python
import time

from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.file_list import FileInfoPane, FileItem, FileList
from navml.widgets.dialog.label import Label

WHEN = time.mktime((2026, 11, 3, 14, 20, 0, 0, 0, -1))


def example() -> Dialog:
    dialog = Dialog(title="Pick a file", modal_width=50, modal_height=16)
    dirs = FileList(parent=dialog, x=3, y=3, width=14, height=6, framed=False)
    files = FileList(parent=dialog, x=20, y=3, width=27, height=6, framed=False)
    Label(parent=dialog, x=2, y=2, width=14, text="~D~irectories", link=dirs)
    Label(parent=dialog, x=19, y=2, width=27, text="~F~iles", link=files)
    info = FileInfoPane(parent=dialog, x=1, y=9, width=48, height=2)

    dirs.show([FileItem("..", True, 0, WHEN), FileItem("drafts", True, 0, WHEN), FileItem("images", True, 0, WHEN)])
    files.show([
        FileItem("chapter-1.md", False, 18_204, WHEN),
        FileItem("chapter-2.md", False, 21_977, WHEN),
        FileItem("notes.md", False, 3_412, WHEN),
        FileItem("outline.txt", False, 960, WHEN),
    ])
    files.cursor = 2
    info.path = "/home/ann/book/*"
    info.item = files.selected
    return dialog
```

პროგრამა ნამდვილ საქაღალდეს ჩვეულებრივ `scan(directory, wildcard, hidden)`-ით კითხულობს, რომელიც ორივე ნახევარს
აბრუნებს: ჩანაცვლების ნიმუშის შესაბამის ფაილებს, სახელის მიხედვით, და საქაღალდეებს, `..`-ით დასაწყისში. ის დისკს
ელოდება, ამიტომ წაიკითხეთ ნაკადში, როგორც ამას `FileDialog` აკეთებს
[`Background`](../../../reference/navml/background.md#background)-ის მეშვეობით:

```python
from pathlib import Path

from navml.widgets.dialog.file_list import scan

files, dirs = scan(Path.home(), "*.md", hidden=False)
```

## თვისებები

| თვისება | ნაგულისხმევი | რა არის |
|---|---|---|
| `items` | `[]` | ჩამოთვლილი `FileItem`-ები; შეავსეთ `show()`-ით. |
| `search` | `""` | რა არის აკრეფილი სიაში საძებნად. |
| `framed`, `cursor`, `page_keys` | | როგორც [ListViewer](list-viewer.md)-ისა. |

`FileItem(name, is_dir, size=0, mtime=0.0)` არის ის, რასაც სია შეიცავს და პანელი აჩვენებს.

`FileInfoPane`:

| თვისება | ნაგულისხმევი | რა არის |
|---|---|---|
| `path` | `""` | პირველი ხაზი: ჩამოთვლილი საქაღალდე და ჩანაცვლების ნიმუში. |
| `item` | `None` | მეორე ხაზზე აღწერილი ჩანაწერი: სახელი, ზომა ან *საქაღალდე*, თარიღი. |
| `name_width` | `12` | სახელის სვეტის სიგანე: ჩამოთვლილთაგან ყველაზე გრძელი სახელი, მინიმუმ თორმეტი. |

როგორ წერს პანელი თარიღს, განსაზღვრავს `FileInfoPane.stamp`, წამების ფუნქცია (`DD-MM-YY HH:MM`, თუ აპლიკაცია მას
კლასზე არ ჩაანაცვლებს).

## მოვლენები და ღილაკები

| ღილაკი | რას აკეთებს |
|---|---|
| აკრეფა | გადადის პირველ ჩანაწერზე, რომელიც ასე იწყება, რეგისტრის მიუხედავად; ასო, რომლითაც არაფერი იწყება, იგნორირდება |
| Backspace | აბრუნებს ბოლო მოძებნილ ასოს |
| Up, Down, PgUp, PgDn, Home, End | გადაადგილება, როგორც სიაში, და ძებნის თავიდან დაწყება |
| Enter, ორმაგი დაწკაპუნება | აგზავნის `ChosenEvent(item)`-ს (`on_chosen`, ან მშობელზე `on_<id>_chosen`) |

## იხილეთ აგრეთვე

- [`FileList` ბიბლიოთეკის ცნობარში](../../../reference/navml/widgets/dialog/file_list/file_list.md#filelist)
- [FileDialog](file-dialog.md), [ListViewer](list-viewer.md)
- [დიალოგები და მართვის ელემენტები](../09-dialogs-and-controls.md)
