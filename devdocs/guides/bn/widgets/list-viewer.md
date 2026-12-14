<!-- source: 5b7e60cc24ee -->
# ListViewer

কার্সর সহ একটি স্ক্রল করা তালিকা, নিজের একটি ফ্রেমের ভেতরে: Turbo Vision-এর `TListViewer`। এটি নিজের সারিগুলো নিজেই আঁকে, তাই একটি সারি যেকোনো মান হতে পারে, কখনো উইজেট নয়; তালিকা তার সারির চেয়ে লম্বা হলেই ডান ফ্রেমে একটি স্ক্রল বার দেখা দেয়। [TreeView](tree-view.md), [FileList](file-list.md) ও [HistoryList](history-list.md) এই ধরনের তালিকা।

![একটি ডায়ালগে রঙের স্কিমের তালিকা, কার্সর "nord"-এ](../../en/widgets/shots/list-viewer.svg)

## মার্কআপে

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.list_viewer import ListViewer

#: Pick a colour scheme.
SchemeDialog(Dialog):
    modal_width: 36
    modal_height: 14
    title: "Colour scheme"

    Label:
        x: 2
        y: 2
        width: 20
        text: "~S~chemes"
        link: schemes

    ListViewer:
        id: schemes
        framed: False
        x: 3
        y: 3
        height: 6
        anchors:
            right: 3
        items: ["default", "dark", "norton", "nord", "gruvbox", "paper", "phosphor", "sepia"]
```

ডায়ালগে একটি তালিকা নিজের ফ্রেম ছাড়াই থাকে (`framed: False`), যেমন DOS Navigator-এ থাকত: ডায়ালগের ফ্রেমই যথেষ্ট, আর স্ক্রল বার শেষ কলামটি নেয়। `items` ও `cursor`-এ শুরুর মান বসানো হয়, কখনো বাইন্ড করা হয় না: তালিকা কার্সর নিজেই সরায়, আর একটি তালিকা পরিবর্তিত বলে গণ্য হতে হলে তাকে জায়গায় বদলানো নয়, প্রতিস্থাপন করতে হয় (`schemes.items = [*schemes.items, "ember"]`)।

## Python-এ

<!-- shot: 42x16 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.list_viewer import ListViewer

SCHEMES = ["default", "dark", "norton", "nord", "gruvbox", "paper", "phosphor", "sepia"]


def example() -> Dialog:
    dialog = Dialog(title="Colour scheme", modal_width=36, modal_height=14)
    schemes = ListViewer(parent=dialog, x=3, y=3, width=30, height=6, framed=False, items=SCHEMES, cursor=3)
    Label(parent=dialog, x=2, y=2, width=20, text="~S~chemes", link=schemes)
    schemes.focus()
    return dialog
```

`selected` হলো কার্সরের নিচের আইটেম (`schemes.selected == "nord"`), অথবা খালি তালিকায় `None`।

একটি সারি কী বলে, ফ্রেমের ক্যাপশনগুলো এবং Enter-এর অর্থ -- এগুলো ওভাররাইড করার মেথড:

```python
from typing import Any

from navml.widgets.dialog.list_viewer import ListViewer


class SchemeList(ListViewer):
    def row_text(self, index: int, item: Any) -> str:
        return f" {index + 1}. {item}"       # str(item) by default

    def title_text(self) -> str:
        return "Schemes"                     # written into the top frame

    def footer_text(self) -> str:
        return f"{len(self.items)} schemes"  # written into the bottom frame

    async def choose(self) -> bool:
        """Enter, or a double click on a row: close the dialog with it."""
        self.parent.close(self.selected)
        return True
```

## প্রপার্টি

| প্রপার্টি | ডিফল্ট | বিবরণ |
|---|---|---|
| `items` | `[]` | যা তালিকাভুক্ত। শুরুর মান বসানো হয়, কখনো বাইন্ড করা হয় না; বদলাতে হলে প্রতিস্থাপন করুন। |
| `cursor` | `0` | কার্সর যে সারিতে আছে। শুরুর মান বসানো হয়, কখনো বাইন্ড করা হয় না। |
| `scroll` | `0` | দেখানো প্রথম সারি; এটি নিজে থেকেই কার্সরকে অনুসরণ করে। |
| `header` | `0` | কলামের শিরোনামের জন্য ওপরের ফ্রেমের নিচে রাখা লাইন। |
| `framed` | `True` | তালিকা নিজের ফ্রেম আঁকে কি না; বন্ধ থাকলে স্ক্রল বার শেষ কলামটি নেয়। |
| `tooltips` | `[]` | প্রতিটি আইটেমের জন্য একটি টুলটিপ, আইটেমগুলোর ক্রমে। |
| `page_keys` | `True` | PgUp ও PgDn তালিকায় পাতা ওল্টায় কি না; বন্ধ থাকলে এগুলো বাইরের দিকে চলে যায় (একটি ট্যাব ভিউতে)। |
| `error` | `None` | সারিগুলোর বদলে দেখানো একটি বার্তা। |

কার্সরের সারি শুধু তখনই দেখা যায়, যখন তালিকার কাছে কীবোর্ড থাকে।

## কী

| কী | কাজ |
|---|---|
| Up, Down | আগের বা পরের সারি |
| PgUp, PgDn | এক পাতা ওপরে বা নিচে |
| Home, End | প্রথম বা শেষ সারি |
| Enter | `choose()`: কিছুই না, যতক্ষণ না কোনো সাবক্লাস বলে |

একটি ক্লিক কার্সর সরায় এবং চেপে ধরা বোতাম একে টেনে নেয়, কিনারা পেরোলে স্ক্রল করে; ডাবল-ক্লিক হলো `choose()`; মাউসের চাকা তিন সারি স্ক্রল করে।

## আরও দেখুন

- [লাইব্রেরি রেফারেন্সে `ListViewer`](../../../reference/navml/widgets/dialog/list_viewer/list_viewer.md#listviewer)
- [TreeView](tree-view.md), [FileList](file-list.md), [HistoryList](history-list.md), [ScrollBar](scroll-bar.md)
- [ডায়ালগ ও কন্ট্রোল](../09-dialogs-and-controls.md)
