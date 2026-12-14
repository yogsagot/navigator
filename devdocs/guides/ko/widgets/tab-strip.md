<!-- source: 2c764be8188a -->
# TabStrip

문서마다 하나씩, 각각 닫기 표시가 있는 탭의 행입니다. 편집기 창이 텍스트 위에 보여 주는 것입니다. [TabView](tab-view.md)와
달리 페이지를 소유하지 않습니다. 캡션을 담고, 마우스가 요청한 것을 이벤트로 알릴 뿐입니다. 문서를 전환하고, 닫고, 순서를
바꾸는 것은 이것이 놓인 창입니다.

![탭 세 개가 한 행으로 있는 창, 두 번째 탭은 저장되지 않음으로 표시됨](../../en/widgets/shots/tab-strip.svg)

## 마크업에서

`items`는 Python에서 설정하는 `TabItem`의 튜플입니다. 마크업은 탭 줄을 배치하고 그 이벤트를 처리합니다.

```nml
from navml.widgets.tab_strip import TabStrip
from navml.widgets.window import Window

#: Several documents, a tab each.
DocumentsWindow(Window):
    title: "Documents"

    TabStrip:
        id: tabs
        x: 1
        y: 1
        height: 1
        anchors:
            right: 1
```

```python
# documents_window.py
from navml.widgets.tab_strip import TabClosing, TabItem, TabMoved, TabSelected
from navml.widgets.window import Window


class DocumentsWindow(Window):
    def show(self, names: list[str]) -> None:
        self.tabs.items = tuple(TabItem(name) for name in names)
        self.tabs.current = 0

    async def on_tabs_tab_selected(self, event: TabSelected) -> bool:
        self.tabs.current = event.index         # the strip only asks; the window decides
        return True

    async def on_tabs_tab_closing(self, event: TabClosing) -> bool:
        items = list(self.tabs.items)
        del items[event.index]
        self.tabs.items = tuple(items)          # a new tuple: a changed one would not count
        self.tabs.current = min(self.tabs.current, len(items) - 1)
        return True

    async def on_tabs_tab_moved(self, event: TabMoved) -> bool:
        items = list(self.tabs.items)
        items.insert(event.new, items.pop(event.old))
        self.tabs.items = tuple(items)
        self.tabs.current = event.new
        return True
```

## Python에서

<!-- shot: 52x7 -->
```python
from navml.widgets.tab_strip import TabItem, TabStrip
from navml.widgets.window import Window


def example() -> Window:
    window = Window(x=1, y=0, width=50, height=6, title="Documents")
    strip = TabStrip(parent=window, x=1, y=1, width=48, height=1)
    strip.items = (
        TabItem("main.py"),
        TabItem("README.md", marked=True, tooltip="Not saved"),
        TabItem("setup.cfg"),
    )
    strip.current = 1
    return window
```

## 프로퍼티

| 프로퍼티 | 기본값 | 설명 |
|---|---|---|
| `items` | `()` | 왼쪽에서 오른쪽 순서의 탭, `TabItem`으로. 바꾸려면 튜플을 교체하십시오. |
| `current` | `-1` | 현재 탭의 인덱스. 없으면 `-1`. |
| `first` | `0` | 너비에 비해 너무 긴 행에서, 보이는 첫 탭. |

`TabItem`은 `caption`, `marked`(저장되지 않음: 이름 앞에 `☼`), `tooltip`으로 이루어집니다.

파트: `::tab`(현재 탭에는 `:selected`), `::close`, `::mark`, `::arrow`.

| 메서드 | 동작 |
|---|---|
| `reveal(index)` | 탭 *index*가 보이도록 스크롤합니다 |
| `scroll(delta)` | 행을 탭 *delta*개만큼 옮깁니다 |
| `tab_at(x)` | 열 *x* 아래의 탭 |

## 이벤트

| 이벤트 | 시점 | 핸들러 |
|---|---|---|
| `TabSelected(index)` | 탭을 눌렀을 때 | `on_tab_selected` |
| `TabClosing(index)` | 그 `×`를 클릭했을 때 | `on_tab_closing` |
| `TabMoved(old, new)` | 잡은 탭을 이웃 탭의 절반 넘게 끌었을 때 | `on_tab_moved` |

오른쪽 클릭은 *닫기*, *모두 닫기*, *이 탭 외 모두 닫기* 메뉴를 엽니다. 이 항목들은 탭 줄에서 바깥쪽으로 명령 `CloseTab`,
`CloseAllTabs`, `CloseOtherTabs`(`navml.widgets.tab_strip.commands`)를 요청하며, 그것을 처리하는 것은 창입니다. 휠과
화살표는 너비에 비해 너무 긴 행을 스크롤합니다.

## 참고 항목

- [라이브러리 레퍼런스의 `TabStrip`](../../../reference/navml/widgets/tab_strip/tab_strip.md#tabstrip)
- [TabView](tab-view.md), [WindowStrip](window-strip.md), [Window](window.md)
- [이벤트, 명령, 키](../05-events-commands-keys.md)
