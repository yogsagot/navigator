<!-- source: 7ab097e11283 -->
# Window

[Desktop](desktop.md) 위의 테두리 있는 창으로, 사용자가 끌고, 크기를 바꾸고, 확대하고, 닫을 수 있습니다. Turbo Vision의 `TWindow`입니다. 창은 서로 겹치며, 맨 위의 창이 활성 창이고 키보드를 가집니다.

![목록을 담은 "Bookmarks" 제목의 창](../../en/widgets/shots/window.svg)

## 마크업에서

```nml
from navml.commands import CloseWindow
from navml.widgets.dialog.list_viewer import ListViewer
from navml.widgets.window import Window

#: A list of bookmarks, in a window of its own.
BookmarkWindow(Window):
    title: "Bookmarks"
    help_topic: "bookmarks.md"
    x = 10
    y = 3
    width = 40
    height = 12
    min_width: 24
    first_focus: list

    keys:
        escape: CloseWindow

    ListViewer:
        id: list
        framed: False
        anchors:
            fill: 1
```

사각형은 상태입니다. 끌기, 크기 바꾸기, 확대가 `x`, `y`, `width`, `height`에 값을 대입하므로, 시작 값은 바인딩이 아니라 `=`로 주십시오.

## Python에서

<!-- shot: 50x12 -->
```python
from navml.widgets.dialog.list_viewer import ListViewer
from navml.widgets.window import Window


def example() -> Window:
    window = Window(title="Bookmarks", x=5, y=1, width=40, height=10, min_width=24)
    places = ListViewer(parent=window, framed=False)
    places.pin_edges(left=1, right=1, top=1, bottom=1)   # markup's `anchors: fill: 1`
    places.items = ["/home/user", "/etc", "/var/log", "/srv/backup", "/tmp"]
    window.first_focus = places
    return window
```

창은 데스크톱에서 열어서 보여 주며, 데스크톱은 창에 번호를 붙이고 맨 위에 놓고 키보드를 줍니다.

```python
from navml.widgets import Desktop, Window

desktop = Desktop()
notes = desktop.open(Window(title="Notes", x=2, y=1, width=30, height=10))
notes.move_to(4, 2)       # kept on the desktop
notes.resize_to(36, 12)   # kept above min_width and min_height
notes.toggle_zoom()       # fill the desktop, or go back
notes.close()             # off the desktop; the next one is activated
```

## 프로퍼티

| 프로퍼티 | 기본값 | 설명 |
|---|---|---|
| `title` | `""` | 위쪽 테두리 가운데에 표시됩니다. |
| `number` | `0` | Win+1 .. Win+9와 창 띠에서의 자리입니다. 데스크톱이 줍니다. |
| `closable` | `True` | `[■]` 아이콘을 그리고 그것으로 닫는지 여부입니다. |
| `zoomable` | `True` | `[↑]` 아이콘을 그리고 제목을 더블 클릭하면 확대하는지 여부입니다. |
| `resizable` | `True` | 오른쪽 아래 모서리가 크기 조절 손잡이인지 여부입니다. |
| `tileable` | `True` | *창 > 바둑판식*과 *계단식*이 이 창을 배치하는지 여부입니다. |
| `min_width`, `min_height` | `16`, `6` | 크기 조절로 줄일 수 있는 최소 크기입니다. |
| `zoomed` | `False` | 데스크톱 전체를 채우고 있는지 여부입니다. `toggle_zoom()`이 바꾸며, 바인딩하지 않습니다. |
| `first_focus` | `None` | 창이 활성화될 때마다 키보드가 가는 컨트롤입니다. |
| `local_menu` | `None` | 창 위에서 오른쪽 클릭이나 Shift+F10이 여는 메뉴입니다. [ContextMenu](context-menu.md)를 보십시오. |
| `help_topic` | `""` | 창이 활성인 동안 F1이 보여 주는 것입니다. |

잃을 것이 있는 창은 `must_ask()`에서 `True`를 돌려주고 `ask_to_close()`에서 묻습니다. 닫기 아이콘, Ctrl+F4, *모두 닫기*, 종료는 모두 이것들을 거칩니다.

## 키

데스크톱의 키가 활성 창에 작용합니다.

| 키 | 동작 |
|---|---|
| Ctrl+F5 | 크기와 위치 조정입니다. 화살표는 이동, Shift+화살표는 크기 조절, Enter는 유지, Esc는 되돌리기입니다 |
| Alt+Z | 확대하거나 원래대로 되돌립니다 |
| F9, Shift+F9 | 다음 또는 이전 창 |
| Ctrl+F4 | 닫기 |
| Alt+0 | 창 목록([WindowManagerDialog](window-manager-dialog.md)) |
| Alt+Shift+F1 .. F9 | 그 번호의 창 |

제목을 끌면 창이 움직이고, 손잡이를 끌면 크기가 바뀌며, `[■]`를 클릭하면 닫힙니다.

## 참고 항목

- [라이브러리 레퍼런스의 `Window`](../../../reference/navml/widgets/window/window.md#window)
- [Desktop](desktop.md), [WindowStrip](window-strip.md), [WindowManagerDialog](window-manager-dialog.md)
- [창과 메뉴](../10-windows-and-menus.md)
