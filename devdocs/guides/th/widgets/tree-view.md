<!-- source: e94529c5565f -->
# TreeView

ต้นไม้ของโหนดที่มีชื่อ พร้อมกิ่งที่เปิดและปิดได้ ตรงกับ `TTreeView` ของ DOS Navigator มันเป็น [ListViewer](list-viewer.md) ที่แถวคือโหนดที่แสดงอยู่ จึงมีกรอบ เคอร์เซอร์ แถบเลื่อน และล้อเมาส์แบบรายการ โหนดเป็นอ็อบเจกต์ `TreeNode` ธรรมดา ไม่ใช่วิดเจ็ต และกิ่งหนึ่งสามารถอ่านลูกของมันได้ในครั้งแรกที่ถูกเปิด

![ต้นไม้ของไดเรกทอรีในโปรเจกต์ โดย "widgets" เปิดอยู่และเคอร์เซอร์อยู่ที่ "dialog"](../../en/widgets/shots/tree-view.svg)

## ในมาร์กอัป

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.tree_view import TreeView

#: Pick a directory of a project.
FolderDialog(Dialog):
    modal_width: 36
    modal_height: 15
    title: "Choose folder"

    TreeView:
        id: tree
        framed: False
        x: 2
        y: 2
        height: 9
        anchors:
            right: 2
```

ตัวต้นไม้ส่งเข้ามาจาก Python: ในมาร์กอัป `root` หมายถึงรูทของเอกสาร บรรทัดในมาร์กอัปจึงอ้างถึงพร็อพเพอร์ตีนี้ไม่ได้ ให้กำหนดในครึ่งที่เขียนด้วยมือ หลัง `super().__init__()` หรือจากผู้ที่เปิดกล่องโต้ตอบ (`dialog.tree.root = TreeNode(...)`) Enter บนโหนดจะส่ง (emit) `ChosenEvent` ซึ่งไปถึงครึ่ง Python ในชื่อ `on_tree_chosen`:

```python
from navml.widgets.dialog.tree_view import ChosenEvent


class FolderDialog:  # the hand-written half of the document above
    async def on_tree_chosen(self, event: ChosenEvent) -> bool:
        self.close("/".join(event.node.names()))
        return True
```

## ใน Python

<!-- shot: 40x17 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.tree_view import TreeNode, TreeView


def example() -> Dialog:
    dialog = Dialog(title="Choose folder", modal_width=36, modal_height=15)
    tree = TreeView(parent=dialog, x=2, y=2, width=32, height=9, framed=False)
    dialog_node = TreeNode("dialog", [TreeNode("button"), TreeNode("list_viewer"), TreeNode("tree_view")])
    tree.root = TreeNode("navml", [
        TreeNode("locales"),
        TreeNode("models"),
        TreeNode("widgets", [dialog_node, TreeNode("layout"), TreeNode("menu")]),
        TreeNode("tests"),
    ], expanded=True)
    tree.select(dialog_node)
    tree.focus()
    return dialog
```

`select(node)` เปิดทุกกิ่งที่อยู่เหนือโหนดและวางเคอร์เซอร์บนมัน `selected_node` คือโหนดที่อยู่ใต้เคอร์เซอร์ กิ่งแสดง `[+]` ขณะปิดและ `[-]` ขณะเปิด

### อ่านลูกเมื่อถูกถาม

โหนดที่ได้รับ `loader` แทนลูกของมันจะอ่านลูกในครั้งแรกที่กิ่งของมันถูกเปิด นี่คือวิธีที่ต้นไม้ไดเรกทอรีที่มีรูทที่ `/` หลีกเลี่ยงการอ่านทั้งดิสก์ `probe` ตอบคำถาม "มีลูกบ้างไหม" สำหรับ `[+]` โดยไม่ต้องอ่านทั้งหมด หากไม่มี probe โหนดที่มี loader จะแสดง `[+]` จนกว่าจะถูกเปิดและพบว่าว่าง

```python
import os
from pathlib import Path

from navml.widgets.dialog.tree_view import TreeNode


def directories(node: TreeNode) -> list[TreeNode]:
    path = Path(node.data)
    return [
        TreeNode(entry.name, loader=directories, data=entry.path)
        for entry in sorted(os.scandir(path), key=lambda entry: entry.name)
        if entry.is_dir(follow_symlinks=False)
    ]


home = TreeNode("~", loader=directories, data=os.path.expanduser("~"), expanded=True)
```

สำหรับต้นไม้ที่การอ่านอาจต้องรอ (เซิร์ฟเวอร์ หรือจุดเมานต์ที่ไม่ตอบสนอง) ให้ตั้งค่า `load_in_background` และ `probe_in_background` บนวิว: การอ่านจะไปทำบนเธรด และกิ่งจะแสดงเป็นเปิดและว่างจนกว่าผลจะมาถึง หลังจากเปลี่ยนโหนดโดยไม่ผ่านวิว (`node.forget()`, `node.set_children(...)`) ให้เรียก `tree.refresh()`

## พร็อพเพอร์ตี

| พร็อพเพอร์ตี | ค่าเริ่มต้น | คืออะไร |
|---|---|---|
| `root` | `None` | `TreeNode` บนสุด การกำหนดโหนดอื่นจะแสดงมันจากด้านบน |
| `collapsible` | `True` | กิ่งเปิดและปิดได้หรือไม่ (`[+]`, `[-]`) ถ้าปิด ต้นไม้ทั้งหมดจะแสดงอยู่เสมอ |
| `type_to_search` | `True` | การพิมพ์เริ่มการค้นหาด่วนหรือไม่ ถ้าปิด มีเพียง Ctrl+S ที่เริ่มได้ |
| `load_in_background` | `False` | ลูกของโหนดที่ถูกเปิดอ่านบนเธรดหรือไม่ |
| `probe_in_background` | `False` | probe ของโหนดที่ยังไม่ถูกเปิดรันบนเธรดหรือไม่ |
| `framed`, `cursor`, `page_keys`, `error` | | เหมือนของ [ListViewer](list-viewer.md) |

`TreeNode(name, children=None, *, loader=None, probe=None, data=None, expanded=False)` เก็บสิ่งที่โปรแกรมผูกไว้กับมันใน `data` และ `names()` คือพาธของชื่อจากรูทลงมาถึงมัน

## เหตุการณ์และปุ่ม

| ปุ่ม | ทำอะไร |
|---|---|
| Up, Down, PgUp, PgDn, Home, End | ย้าย เหมือนในรายการ |
| Right | เปิดกิ่งและไปยังลูกตัวแรก |
| Left | ไปยังโหนดพาเรนต์ |
| Backspace | ปิดกิ่งของพาเรนต์ แล้วเคอร์เซอร์ไปอยู่บนพาเรนต์ |
| Space, `+`, `-` | เปิดหรือปิดกิ่งที่อยู่ใต้เคอร์เซอร์ |
| `*` | เปิดทุกกิ่งที่อ่านมาแล้ว |
| Enter, ดับเบิลคลิก | ส่ง `ChosenEvent(node)` (`on_chosen` หรือ `on_<id>_chosen` บนพาเรนต์) |
| Ctrl+S หรือการพิมพ์ | การค้นหาด่วน: ชื่อถัดไปที่ขึ้นต้นเช่นนั้น `/` เข้าไปในกิ่งที่ตรงกัน และ Esc จบการค้นหา |

การคลิกบน `[+]` ของแถวจะเปิดกิ่งนั้น

## ดูเพิ่มเติม

- [`TreeView` ในเอกสารอ้างอิงไลบรารี](../../../reference/navml/widgets/dialog/tree_view/tree_view.md#treeview)
- [ListViewer](list-viewer.md), [FileList](file-list.md)
- [กล่องโต้ตอบและตัวควบคุม](../09-dialogs-and-controls.md)
