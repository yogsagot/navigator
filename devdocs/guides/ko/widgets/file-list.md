<!-- source: cef12f25ee01 -->
# FileList

파일 대화 상자의 목록 하나로, 그 파일 목록이거나 디렉터리 목록입니다. DOS Navigator의 `TFileList`와 `TDirectoryList`에
해당합니다. `FileItem` 레코드의 [ListViewer](list-viewer.md)이며, 디렉터리 이름은 `/`로 끝나고, 입력하면 목록을
검색합니다. 그 옆에는 `FileInfoPane`이 놓입니다. 파일 대화 상자의 목록 아래에서 목록이 어디를 보여 주는지와 커서가 무엇 위에
있는지 알려 주는 두 줄입니다.

![두 목록에 있는 디렉터리와 파일, 그 아래 정보 영역이 "notes.md"를 설명함](../../en/widgets/shots/file-list.svg)

## 마크업에서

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

목록은 Python에서 `show(items)`로 채웁니다. 이것은 맨 위부터 나열하고 검색을 새로 시작합니다. Enter나 더블 클릭은 항목과 함께
`ChosenEvent`를 내보내며, 이것은 Python 절반에 `on_files_chosen`과 `on_dirs_chosen`으로 도달합니다. 정보 영역은 프로그램이
그 `item`에 넣는 것을 따라갑니다. [FileDialog](file-dialog.md)는 이 모두를 연결해 놓은 것입니다.

## Python에서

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

프로그램은 보통 실제 디렉터리를 `scan(directory, wildcard, hidden)`으로 읽습니다. 이것은 두 절반을 모두 응답합니다.
와일드카드에 맞는 파일을 이름순으로, 그리고 `..`이 맨 앞에 오는 디렉터리들입니다. 디스크를 기다리므로,
`FileDialog`가 [`Background`](../../../reference/navml/background.md#background)를 통해 하듯이 스레드에서 읽으십시오.

```python
from pathlib import Path

from navml.widgets.dialog.file_list import scan

files, dirs = scan(Path.home(), "*.md", hidden=False)
```

## 프로퍼티

| 프로퍼티 | 기본값 | 설명 |
|---|---|---|
| `items` | `[]` | 나열된 `FileItem`들. `show()`로 채웁니다. |
| `search` | `""` | 목록을 검색하려고 입력한 내용. |
| `framed`, `cursor`, `page_keys` | | [ListViewer](list-viewer.md)의 것과 같습니다. |

`FileItem(name, is_dir, size=0, mtime=0.0)`은 목록이 담고 정보 영역이 보여 주는 것입니다.

`FileInfoPane`:

| 프로퍼티 | 기본값 | 설명 |
|---|---|---|
| `path` | `""` | 첫째 줄: 나열된 디렉터리와 와일드카드. |
| `item` | `None` | 둘째 줄에 설명되는 항목: 이름, 크기 또는 *디렉터리*, 날짜. |
| `name_width` | `12` | 이름 열의 너비: 나열된 가장 긴 이름, 최소 12. |

정보 영역이 날짜를 쓰는 방식은 초를 받는 함수 `FileInfoPane.stamp`입니다(애플리케이션이 클래스에서 바꾸지 않으면
`DD-MM-YY HH:MM`).

## 이벤트와 키

| 키 | 동작 |
|---|---|
| 입력 | 대소문자 구분 없이 그렇게 시작하는 첫 항목으로 이동합니다. 아무것도 그렇게 시작하지 않는 글자는 무시됩니다 |
| Backspace | 마지막으로 검색한 글자를 취소합니다 |
| Up, Down, PgUp, PgDn, Home, End | 목록에서처럼 이동하고, 검색을 새로 시작합니다 |
| Enter, 더블 클릭 | `ChosenEvent(item)`을 내보냅니다(`on_chosen`, 또는 부모의 `on_<id>_chosen`) |

## 참고 항목

- [라이브러리 레퍼런스의 `FileList`](../../../reference/navml/widgets/dialog/file_list/file_list.md#filelist)
- [FileDialog](file-dialog.md), [ListViewer](list-viewer.md)
- [대화 상자와 컨트롤](../09-dialogs-and-controls.md)
