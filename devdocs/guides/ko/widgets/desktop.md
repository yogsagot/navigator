<!-- source: 1c0cf3dcafd1 -->
# Desktop

창들이 놓이는 층으로, 배경을 뺀 Turbo Vision의 `TDeskTop`입니다. 창들의 순서를 관리하고(맨 위의 창이 키보드를 가집니다), 창에 1부터 9까지 번호를 매기며, 창 명령을 실행합니다: 확대, 다음 창, 닫기, 바둑판식, 계단식, 목록. 데스크톱은 스스로 아무것도 그리지 않으므로 창들 사이로 그 뒤에 있는 것이 보입니다. 여기서는 DOS Navigator의 데스크톱 무늬입니다.

![데스크톱 위에 겹쳐진 창 두 개. 두 번째 창이 위에 있고 활성 상태입니다](../../en/widgets/shots/desktop.svg)

## 마크업에서

데스크톱의 자식으로 선언한 창은 처음부터 그 위에 있으며 순서대로 번호가 매겨지고, 마지막 창이 맨 위에 옵니다. 창의 사각형은 사용자가 바꾸는 상태이므로 바인딩하지 않고 `=`로 줍니다.

```nml
from navml.widgets.desktop import Desktop
from navml.widgets.dialog.list_viewer import ListViewer
from navml.widgets.window import Window

#: Two windows to start with.
Workspace(Desktop):
    Window:
        id: folders
        title: "Folders"
        x = 2
        y = 1
        width = 26
        height = 9

        ListViewer:
            items: ["bin", "docs", "src", "tests"]
            framed: False
            anchors:
                fill: 1

    Window:
        id: notes
        title: "Notes"
        x = 18
        y = 4
        width = 34
        height = 10

        ListViewer:
            items: ["Release on Friday", "Answer the mail", "Back up /srv"]
            framed: False
            anchors:
                fill: 1
```

데스크톱은 창이 놓일 수 있는 곳에 둡니다. 보통 메뉴 막대와 키 막대 사이의 띠를 채웁니다. 크기는 데스크톱을 배치하는 쪽이 바인딩하며, 데스크톱이 줄어들면 모든 창이 그 안으로 다시 끌려옵니다.

## Python에서

`open()`은 창을 맨 위에 추가하고 번호를 매긴 뒤 키보드를 줍니다.

<!-- shot: 56x16 -->
```python
from navml.widgets.desktop import Desktop
from navml.widgets.dialog.list_viewer import ListViewer
from navml.widgets.window import Window


def example() -> Desktop:
    desktop = Desktop(width=56, height=16)
    for title, x, y, items in (("Folders", 2, 1, ["bin", "docs", "src", "tests"]),
                               ("Notes", 18, 4, ["Release on Friday", "Answer the mail", "Back up /srv"])):
        window = Window(title=title, x=x, y=y, width=34 if title == "Notes" else 26, height=10)
        lines = ListViewer(parent=window, items=items, framed=False)
        lines.pin_edges(left=1, top=1, right=1, bottom=1)
        desktop.open(window)
    return desktop
```

그다음, 애플리케이션이 실행 중일 때:

```python
from navml.widgets.desktop import Desktop
from navml.widgets.window import Window

desktop = Desktop()
notes = desktop.open(Window(title="Notes", x=2, y=1, width=30, height=10))
log = desktop.open(Window(title="Log", x=10, y=4, width=30, height=10))
desktop.active_window          # log: the last opened is on top
desktop.activate(notes)        # bring it forward, with the control that had its keyboard
desktop.window_numbered(1)     # notes: Win+1, or Alt+Shift+F1
desktop.tile()                 # Window > Tile; also cascade() and close_all()
```

## 프로퍼티와 메서드

| 이름 | 설명 |
|---|---|
| `active_window` | 키보드를 가진 맨 위의 창. 빈 데스크톱에서는 `None`입니다. 반응형입니다. |
| `open_windows` | 창들이 온 순서대로 담긴 튜플로, 창이 열리거나 닫힐 때 교체됩니다. 반응형이므로 창 목록을 보여 주려면 여기에 바인딩합니다. |
| `open(window)` | 창을 맨 위에 두고 번호를 매긴 뒤 키보드를 줍니다. |
| `activate(window)` | 창을 앞으로 가져오고, 마지막으로 그 창의 키보드를 가졌던 컨트롤에 키보드를 돌려줍니다. |
| `close_window(window)` | 창을 내립니다. 다음 창이 활성화되고 번호가 당겨집니다. |
| `windows()` | 아래에서 위 순서의 창들. |
| `window_numbered(n)` | 번호가 *n*인 창. 없을 수도 있습니다. |
| `next_window()`, `previous_window()` | 다음 창이나 이전 창을 활성화합니다. |
| `tile()`, `cascade()`, `close_all()` | DOS Navigator의 *창 > 바둑판식*, *계단식*, *모두 닫기*. |

## 이벤트와 키

| 이벤트 | 시점 |
|---|---|
| `OpenedEvent` | 애플리케이션 실행 중에 창이 열렸습니다. |
| `EmptiedEvent` | 마지막 창이 닫혔습니다. |

| 키 | 동작 |
|---|---|
| Ctrl+F5 | 활성 창의 크기를 바꾸거나 옮깁니다 |
| Alt+Z | 활성 창을 확대합니다 |
| F9, Shift+F9 | 다음 창이나 이전 창 |
| Ctrl+F4 | 활성 창을 닫습니다 |
| Alt+0, Win+0 | 창 목록 |
| Win+1 .. Win+9, Alt+Shift+F1 .. F9 | 그 번호의 창 |

키는 활성 창 자신의 자식들을 거친 뒤에 데스크톱에 닿으므로, 창이 키를 직접 가져갈 수 있습니다.

## 참고 항목

- [라이브러리 레퍼런스의 `Desktop`](../../../reference/navml/widgets/desktop/desktop.md#desktop)
- [Window](window.md), [WindowList](window-list.md), [WindowStrip](window-strip.md), [WindowManagerDialog](window-manager-dialog.md)
- [창과 메뉴](../10-windows-and-menus.md)
