<!-- source: f2df04e013b9 -->
# FileDialog

파일 이름을 입력하거나 그 파일이 있는 디렉터리에서 골라 정하는 대화 상자 하나로, DOS Navigator의 `TFileDialog`입니다. 기록이 딸린 이름 줄, 디렉터리의 [FileList](file-list.md)와 파일의 목록 하나, 정보 창, 그리고 OK, Cancel, Help 단추로 이루어집니다. 실행하면 전체 경로나 `None`을 돌려줍니다.

![책의 디렉터리를 나열하고 커서가 "notes.md"에 있는 파일 대화 상자](../../en/widgets/shots/file-dialog.svg)

## 마크업에서

`FileDialog`는 그 자체가 마크업 컴포넌트이므로, 같은 모양의 대화 상자는 그것을 상속하는 문서입니다. 자식들은 id를 그대로 유지합니다. `target`(이름 [Field](field.md)), `dirs`와 `files`(목록), `info`(정보 창), 그리고 `pick`, `abandon`, `helper`(단추)입니다.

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

## Python에서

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

이 예제는 그림이 어디서나 같도록 자기 디렉터리를 만듭니다. 프로그램에서는 실제 디렉터리를 지정합니다.

```python
from navml.widgets.dialog.file_dialog import FileDialog


async def open_file(app) -> None:
    dialog = FileDialog(title="Open file", label="~F~ile name", history_id="open_file",
                        directory="~/book", wildcard="*.md")
    path = await dialog.execute(app)       # a full path as a string, or None
    if path is not None:
        ...
```

`execute`는 태스크에서 await하며, 핸들러 안에서는 절대 그러지 않습니다. 핸들러는 `self.spawn(open_file(app))`로 그것을 시작합니다(이유는 [Dialog](dialog.md)에서 설명합니다).

OK가 하는 일은 이름 줄에 적힌 내용에 따라 다르며, 나열된 디렉터리를 기준으로 읽습니다.

- 와일드카드(`*.txt`)이면 그것으로 디렉터리를 나열하고, 대화 상자는 남아 있습니다.
- 디렉터리이면 그것을 나열하고, 대화 상자는 남아 있습니다.
- 존재하는 디렉터리 안의 이름이면 그 경로로 대화 상자를 닫습니다.
- 그 밖의 것은 오류로 알리고, 줄을 다시 입력하게 합니다.

키보드를 가진 목록은 커서가 움직일 때마다 그 항목을 이름 줄과 정보 창에 넣습니다. 전체 경로는 `history_id` 기록에 남으므로, 줄의 `▐↓▌`는 전에 연 파일들을 펼칩니다.

## 생성자

| 키워드 | 기본값 | 설명 |
|---|---|---|
| `title` | `"Open file"` | 테두리의 제목. |
| `label` | `"~N~ame"` | 이름 줄의 이름. |
| `history_id` | `""` | 전체 경로를 기록하는 기록. 줄의 `▐↓▌`가 그것을 펼칩니다. |
| `directory` | 현재 디렉터리 | 처음에 나열하는 디렉터리. |
| `wildcard` | `"*"` | 나열할 파일. |
| `hidden` | `False` | 점으로 시작하는 이름을 나열할지 여부. |
| `ok_text` | `"O~K~"` | OK 단추의 캡션(*열기*, *저장*). |
| `unlisted` | `None` | 이 대화 상자가 나열할 수 없는 장소(다른 프로그램의 드라이브). 목록은 비어 있고, 줄은 입력한 그대로 답이 됩니다. |

생성한 뒤에는 `directory`와 `wildcard`가 나열된 대상이고, `file_name()`은 줄의 내용을 전체 경로로 돌려줍니다.

## 키

| 키 | 동작 |
|---|---|
| Enter, 또는 목록에서 더블 클릭 | OK |
| Tab, Shift+Tab | 다음 또는 이전 컨트롤. 빈 *파일* 목록은 건너뜁니다 |
| Left, Right | 이전 또는 다음 컨트롤. 이름 줄이 키보드를 가진 동안은 예외 |
| 이름 줄에서 Down | 그 기록을 펼치기 |
| 목록에서 입력 | 그 목록을 검색([FileList](file-list.md)) |
| F1, Help | 애플리케이션이 처리할 `Help` 명령 |

## 참고 항목

- [라이브러리 레퍼런스의 `FileDialog`](../../../reference/navml/widgets/dialog/file_dialog/file_dialog.md#filedialog)
- [FileList](file-list.md), [HistoryList](history-list.md), [Dialog](dialog.md)
- [대화 상자와 컨트롤](../09-dialogs-and-controls.md)
