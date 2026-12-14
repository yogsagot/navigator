<!-- source: 52603f794f43 -->
# WindowManagerDialog

*창 > 목록*(Alt+0): DOS Navigator의 *창 관리자*입니다. [Desktop](desktop.md)의 창들을 맨 위의 것부터 [WindowList](window-list.md)에 나열합니다. OK는 커서 아래의 창으로 답하고, Close는 그 창을 닫으며 창이 남아 있는 동안은 대화 상자가 그대로 있습니다.

![창 세 개를 나열한 Windows Manager](../../en/widgets/shots/window-manager-dialog.svg)

데스크톱은 `WindowManager` 명령(Alt+0, Win+0)에 대해 스스로 이것을 열고 선택된 창을 앞으로 가져오므로, 애플리케이션에는 보통 그 키 말고는 아무것도 필요 없습니다.

## 마크업에서

이것을 상속하는 문서로 표시 내용이나 Help 단추가 요청하는 도움말 페이지를 바꿀 수 있습니다. 직접 작성한 절반에서 목록은 `windows`, 단추는 `pick`, `shut`, `abandon`, `helper`입니다.

```nml
from navml.widgets.window_manager import WindowManagerDialog

#: The Windows Manager, pointing F1 at the application's own page.
AppWindowManager(WindowManagerDialog):
    title: "Windows"
    help_topic: "windows.md"
```

## Python에서

<!-- shot: 74x17 -->
```python
from navml.widgets import Desktop, Window
from navml.widgets.window_manager import WindowManagerDialog


def example() -> WindowManagerDialog:
    desktop = Desktop(width=80, height=23)
    for title in ("Notes", "Log", "Bookmarks"):
        desktop.open(Window(title=title, width=30, height=8))
    return WindowManagerDialog(desktop)
```

여느 대화 상자처럼, 핸들러 안에서 await하지 말고 핸들러가 시작하는 태스크에서 실행하십시오.

```python
from navml.widgets.window_manager import WindowManagerDialog


async def pick_window(app, desktop) -> None:
    chosen = await WindowManagerDialog(desktop).execute(app)
    if chosen is not None:
        desktop.activate(chosen)
```

## 프로퍼티

| 이름 | 설명 |
|---|---|
| `desktop` | 창을 나열하는 데스크톱. 생성자의 인수. |
| `windows` | [WindowList](window-list.md). |
| `refresh()` | 데스크톱의 보이는 창을 맨 위의 것부터 다시 나열합니다. |
| `accept()` | 커서 아래의 창: 대화 상자의 답. |
| `close_selected()` | 커서 아래의 창을 닫습니다. 필요하면 먼저 묻습니다. |

70×14 크기의 [Dialog](dialog.md)이며, 모든 사각형이 원본의 것입니다. 커서 아래의 창이 `closable`이 아닌 동안 Close는 회색이며, 마지막 창이 닫히면 대화 상자도 닫힙니다.

## 키

| 키 | 동작 |
|---|---|
| Enter, Alt+K | 커서 아래의 창으로 답하기 |
| Alt+L | 그 창 닫기 |
| 1 .. 9 | 그 번호의 창으로 답하기 |
| Esc | 취소 |
| Alt+H | 도움말: 애플리케이션의 `Help` 명령 |

## 참고 항목

- [라이브러리 레퍼런스의 `WindowManagerDialog`](../../../reference/navml/widgets/window_manager/window_manager.md#windowmanagerdialog)
- [WindowList](window-list.md), [Window](window.md), [Desktop](desktop.md), [Dialog](dialog.md)
- [창과 메뉴](../10-windows-and-menus.md)
