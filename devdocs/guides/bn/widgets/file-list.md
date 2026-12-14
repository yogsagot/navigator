<!-- source: cef12f25ee01 -->
# FileList

একটি ফাইল ডায়ালগের তালিকাগুলোর একটি, তার ফাইলগুলোর বা তার ডিরেক্টরিগুলোর: DOS Navigator-এর `TFileList` ও `TDirectoryList`। এটি `FileItem` রেকর্ডের একটি [ListViewer](list-viewer.md), যেখানে ডিরেক্টরির নাম `/` দিয়ে শেষ হয়, এবং টাইপ করলে এতে খোঁজা হয়। এর পাশে থাকে `FileInfoPane`, একটি ফাইল ডায়ালগের তালিকাগুলোর নিচের দুটি লাইন, যা বলে তালিকাগুলো কোথায় আছে এবং কার্সর কিসের ওপর।

![দুটি তালিকায় ডিরেক্টরি ও ফাইল, তাদের নিচে তথ্য প্যানে "notes.md"-এর বিবরণ](../../en/widgets/shots/file-list.svg)

## মার্কআপে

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

তালিকাগুলো Python থেকে `show(items)` দিয়ে ভরানো হয়, যা ওপর থেকে তালিকা দেখায় এবং খোঁজা নতুন করে শুরু করে। Enter বা একটি ডাবল-ক্লিক আইটেমটিসহ `ChosenEvent` পাঠায় (emit), যা Python অংশে `on_files_chosen` ও `on_dirs_chosen` হিসেবে পৌঁছায়। প্যানটি প্রোগ্রাম তার `item`-এ যা রাখে তা-ই অনুসরণ করে। [FileDialog](file-dialog.md) হলো এই সবকিছু জোড়া লাগানো অবস্থায়।

## Python-এ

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

একটি প্রোগ্রাম সাধারণত একটি আসল ডিরেক্টরি পড়ে `scan(directory, wildcard, hidden)` দিয়ে, যা দুটি অংশেরই উত্তর দেয়: ওয়াইল্ডকার্ডের সাথে মেলা ফাইলগুলো, নাম অনুসারে, এবং ডিরেক্টরিগুলো, `..` সবার আগে। এটি ডিস্কের জন্য অপেক্ষা করে, তাই এটি একটি থ্রেডে পড়ুন, যেমন `FileDialog` [`Background`](../../../reference/navml/background.md#background) দিয়ে করে:

```python
from pathlib import Path

from navml.widgets.dialog.file_list import scan

files, dirs = scan(Path.home(), "*.md", hidden=False)
```

## প্রপার্টি

| প্রপার্টি | ডিফল্ট | বিবরণ |
|---|---|---|
| `items` | `[]` | তালিকাভুক্ত `FileItem`-গুলো; `show()` দিয়ে ভরান। |
| `search` | `""` | তালিকায় খোঁজার জন্য যা টাইপ করা হয়েছে। |
| `framed`, `cursor`, `page_keys` | | [ListViewer](list-viewer.md)-এর মতো। |

`FileItem(name, is_dir, size=0, mtime=0.0)` হলো যা একটি তালিকা ধরে রাখে এবং প্যান দেখায়।

`FileInfoPane`:

| প্রপার্টি | ডিফল্ট | বিবরণ |
|---|---|---|
| `path` | `""` | প্রথম লাইন: তালিকাভুক্ত ডিরেক্টরি ও ওয়াইল্ডকার্ড। |
| `item` | `None` | দ্বিতীয় লাইনে বর্ণিত এন্ট্রি: নাম, আকার বা *ডিরেক্টরি*, তারিখ। |
| `name_width` | `12` | নামের কলামের প্রস্থ: তালিকার সবচেয়ে লম্বা নাম, অন্তত বারো। |

প্যানটি একটি তারিখ কীভাবে লেখে তা হলো `FileInfoPane.stamp`, সেকেন্ডের একটি ফাংশন (`DD-MM-YY HH:MM`, যদি না অ্যাপ্লিকেশন ক্লাসে এটি বদলে দেয়)।

## ইভেন্ট ও কী

| কী | কাজ |
|---|---|
| টাইপ করা | এভাবে শুরু হওয়া প্রথম এন্ট্রিতে যায়, ছোট-বড় হাতের অক্ষর নির্বিশেষে; যে অক্ষর দিয়ে কিছুই শুরু হয় না তা উপেক্ষা করা হয় |
| Backspace | শেষ খোঁজা অক্ষরটি ফিরিয়ে নেয় |
| Up, Down, PgUp, PgDn, Home, End | একটি তালিকার মতো সরে, এবং খোঁজা নতুন করে শুরু করে |
| Enter, একটি ডাবল-ক্লিক | `ChosenEvent(item)` পাঠায় (`on_chosen`, বা প্যারেন্টে `on_<id>_chosen`) |

## আরও দেখুন

- [লাইব্রেরি রেফারেন্সে `FileList`](../../../reference/navml/widgets/dialog/file_list/file_list.md#filelist)
- [FileDialog](file-dialog.md), [ListViewer](list-viewer.md)
- [ডায়ালগ ও কন্ট্রোল](../09-dialogs-and-controls.md)
