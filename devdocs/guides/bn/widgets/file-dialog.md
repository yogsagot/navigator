<!-- source: f2df04e013b9 -->
# FileDialog

একটি ফাইলের নাম দেওয়ার পুরো একটি ডায়ালগ, টাইপ করে বা যে ডিরেক্টরিতে আছে সেখান থেকে বেছে: DOS Navigator-এর `TFileDialog`। এতে আছে ইতিহাস সহ একটি নামের লাইন, ডিরেক্টরির একটি ও ফাইলের একটি [FileList](file-list.md), একটি তথ্যের প্যানেল, এবং OK, Cancel ও Help। এটি চালালে উত্তর দেয় পূর্ণ পাথ, অথবা `None`।

![একটি বইয়ের ডিরেক্টরির তালিকা দেখানো ফাইল ডায়ালগ, কার্সর "notes.md"-এ](../../en/widgets/shots/file-dialog.svg)

## মার্কআপে

`FileDialog` নিজেই একটি মার্কআপ কম্পোনেন্ট, তাই একই আকারের ডায়ালগ হলো এ থেকে উদ্ভূত একটি ডকুমেন্ট। এর চাইল্ডগুলো নিজেদের id রাখে: `target` (নামের [Field](field.md)), `dirs` ও `files` (তালিকাগুলো), `info` (প্যানেলটি), এবং `pick`, `abandon` ও `helper` (বোতামগুলো)।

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

## Python-এ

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

ছবিটি যাতে সব জায়গায় একই থাকে, সেজন্য উদাহরণটি নিজের একটি ডিরেক্টরি বানায়। একটি প্রোগ্রাম আসল ডিরেক্টরির নাম দেয়:

```python
from navml.widgets.dialog.file_dialog import FileDialog


async def open_file(app) -> None:
    dialog = FileDialog(title="Open file", label="~F~ile name", history_id="open_file",
                        directory="~/book", wildcard="*.md")
    path = await dialog.execute(app)       # a full path as a string, or None
    if path is not None:
        ...
```

`execute` একটি টাস্ক থেকে await করা হয়, কখনো হ্যান্ডলারের ভেতরে নয়: হ্যান্ডলার এটি `self.spawn(open_file(app))` দিয়ে শুরু করে (কেন, তা [Dialog](dialog.md) ব্যাখ্যা করে)।

OK কী করে তা নির্ভর করে নামের লাইনে কী লেখা আছে তার ওপর, যা তালিকাভুক্ত ডিরেক্টরির সাপেক্ষে পড়া হয়:

- একটি ওয়াইল্ডকার্ড (`*.txt`) ডিরেক্টরিটিকে তার মাধ্যমে তালিকাভুক্ত করে, আর ডায়ালগ খোলাই থাকে;
- একটি ডিরেক্টরি তালিকাভুক্ত হয়, আর ডায়ালগ খোলাই থাকে;
- বিদ্যমান ডিরেক্টরিতে একটি নাম ডায়ালগটি সেই পাথ দিয়ে বন্ধ করে;
- অন্য যেকোনো কিছু জানানো হয়, এবং লাইনটি আবার টাইপ করতে হয়।

যে তালিকার কাছে কীবোর্ড আছে, কার্সর সরার সঙ্গে সঙ্গে সেটি নিজের এন্ট্রি নামের লাইনে ও তথ্যের প্যানেলে বসায়। পূর্ণ পাথটি `history_id` ইতিহাসে লেখা থাকে, তাই লাইনের `▐↓▌` আগে খোলা ফাইলগুলো নামায়।

## কনস্ট্রাক্টর

| কীওয়ার্ড | ডিফল্ট | বিবরণ |
|---|---|---|
| `title` | `"Open file"` | ফ্রেমের শিরোনাম। |
| `label` | `"~N~ame"` | নামের লাইনটিকে কী বলা হয়। |
| `history_id` | `""` | যে ইতিহাসে পূর্ণ পাথ লেখা হয়; লাইনের `▐↓▌` এটি নামায়। |
| `directory` | বর্তমানটি | প্রথমে তালিকাভুক্ত ডিরেক্টরি। |
| `wildcard` | `"*"` | কোন ফাইলগুলো তালিকাভুক্ত হয়। |
| `hidden` | `False` | বিন্দু দিয়ে শুরু হওয়া নামগুলো তালিকাভুক্ত হয় কি না। |
| `ok_text` | `"O~K~"` | OK বোতামের ক্যাপশন (*খুলুন*, *সংরক্ষণ*)। |
| `unlisted` | `None` | এমন জায়গা যা এই ডায়ালগ তালিকাভুক্ত করতে পারে না (অন্য প্রোগ্রামের ড্রাইভ): তালিকাগুলো খালি থাকে, আর লাইনটির উত্তর টাইপ করা অবস্থাতেই দেওয়া হয়। |

তৈরির পরে তালিকাভুক্ত জিনিস হলো `directory` ও `wildcard`, আর `file_name()` হলো পূর্ণ পাথ হিসেবে লাইনটি।

## কী

| কী | কাজ |
|---|---|
| Enter, বা কোনো তালিকায় ডাবল-ক্লিক | OK |
| Tab, Shift+Tab | পরের বা আগের কন্ট্রোল; খালি *ফাইল* তালিকা বাদ পড়ে |
| Left, Right | আগের বা পরের কন্ট্রোল, তবে নামের লাইনের কাছে কীবোর্ড থাকলে নয় |
| নামের লাইনে Down | এর ইতিহাস নামায় |
| কোনো তালিকায় টাইপ করা | তালিকায় খোঁজে ([FileList](file-list.md)) |
| F1, Help | `Help` কমান্ড, অ্যাপ্লিকেশন সামলানোর জন্য |

## আরও দেখুন

- [লাইব্রেরি রেফারেন্সে `FileDialog`](../../../reference/navml/widgets/dialog/file_dialog/file_dialog.md#filedialog)
- [FileList](file-list.md), [HistoryList](history-list.md), [Dialog](dialog.md)
- [ডায়ালগ ও কন্ট্রোল](../09-dialogs-and-controls.md)
