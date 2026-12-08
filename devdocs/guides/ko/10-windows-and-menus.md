<!-- source: 805c5d2b0d41 -->
# 창과 메뉴

창은 [`Desktop`](../../reference/navml/widgets/desktop/desktop.md#desktop) 위에서 서로 겹쳐 놓입니다. 각각은 사용자가 끌고, 크기를 바꾸고, 최대화하고, 닫을 수 있는 [`Window`](../../reference/navml/widgets/window/window.md#window)입니다. 메뉴는 보이지 않는 항목 위젯들의 트리이며, [`MenuBar`](../../reference/navml/widgets/menu/menu_bar/menu_bar.md#menubar)나 [`PopupMenu`](../../reference/navml/widgets/menu/popup_menu/popup_menu.md#popupmenu)가 이를 보여 줍니다.

## 마크업으로 만든 창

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
    height = 15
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

- **사각형은 상태입니다.** 끌기, 크기 바꾸기, 최대화는 `x`, `y`, `width`, `height`에 대입합니다. 그러므로 이들의 시작값은 바인딩이 아니라 `=`로 주십시오.
- `first_focus`는 창이 활성화될 때마다 키보드가 가는 컨트롤을 지정합니다.
- `zoomable`, `resizable`, `closable`, `tileable`(모두 기본으로 켜짐)은 창 장식의 해당 부분을 끕니다.
- `zoomed = True`이면 데스크톱을 가득 채운 채로 열립니다.

## 열기, 앞으로 가져오기, 닫기

```python
from navml.widgets import Desktop, Window

desktop = Desktop()
notes = desktop.open(Window(title="Notes", x=2, y=1, width=30, height=10))
log = desktop.open(Window(title="Log", x=10, y=4, width=30, height=10))

desktop.active_window          # log: the last opened is on top
desktop.activate(notes)        # bring notes forward with its keyboard
desktop.windows()              # bottom to top
desktop.window_numbered(1)     # notes: Win+1 / Alt+Shift+F1
notes.close()                  # off the desktop; the next one is activated
```

| 호출 | 하는 일 |
|---|---|
| [`Desktop.open(window)`](../../reference/navml/widgets/desktop/desktop.md#desktopopen) | 맨 위에 추가하고, 번호를 매기고, 키보드를 줌 |
| [`Desktop.activate(window)`](../../reference/navml/widgets/desktop/desktop.md#desktopactivate) | 앞으로 가져오고, 키보드를 가졌던 컨트롤에 키보드를 돌려줌 |
| [`Window.move_to(x, y)`](../../reference/navml/widgets/window/window.md#windowmove_to), [`resize_to(w, h)`](../../reference/navml/widgets/window/window.md#windowresize_to), [`locate(x, y, w, h)`](../../reference/navml/widgets/window/window.md#windowlocate) | 배치함; 데스크톱 안에, 최소 크기 이상으로 유지됨 |
| [`Window.toggle_zoom()`](../../reference/navml/widgets/window/window.md#windowtoggle_zoom) | 데스크톱을 채우거나 원래대로 돌아감 |
| [`Window.begin_move()`](../../reference/navml/widgets/window/window.md#windowbegin_move) | Ctrl+F5: 화살표는 이동, Shift+화살표는 크기 조절, Enter는 유지, Esc는 되돌림 |
| [`Desktop.tile()`](../../reference/navml/widgets/desktop/desktop.md#desktoptile), [`cascade()`](../../reference/navml/widgets/desktop/desktop.md#desktopcascade), [`close_all()`](../../reference/navml/widgets/desktop/desktop.md#desktopclose_all) | *창 > 바둑판식*, *계단식*, *모두 닫기* |
| [`Window.request_close()`](../../reference/navml/widgets/window/window.md#windowrequest_close) | 사용자가 요청한 것처럼 닫음: 창이 물어야 하면 먼저 물음 |
| [`Window.close()`](../../reference/navml/widgets/window/window.md#windowclose) | 묻지 않고 지금 닫음 |

`Desktop.open_windows`는 창들의 반응형 튜플이며, 창이 열리거나 닫힐 때 교체됩니다. 창을 모두 보여 주려면 이것에 바인딩하십시오. *창 > 목록*(Alt+0)은 데스크톱이 실행하는 `WindowManager` 명령입니다. 이 명령은 각 창을 [`list_name()`](../../reference/navml/widgets/window/window.md#windowlist_name)으로 나열하며, 창은 이 메서드를 재정의할 수 있습니다.

데스크톱 자체의 키: Ctrl+F5 크기/이동, Alt+Z 최대화, F9/Shift+F9 다음/이전, Ctrl+F4 닫기, Alt+0 목록.

## 닫기 전에 묻기

잃을 것이 있는 창은 동기 메서드인 [`must_ask()`](../../reference/navml/widgets/window/window.md#windowmust_ask)에서 그렇다고 알리고, 대화 상자를 보여 줄 수 있는 [`ask_to_close()`](../../reference/navml/widgets/window/window.md#windowask_to_close)에서 묻습니다. 닫기 아이콘, Ctrl+F4, *모두 닫기*, 프로그램 종료가 모두 이 둘을 거칩니다.

<!-- test -->
```python
from navkit.application import Application
from navkit.events import KeyEvent
from navkit.widget import Widget
from navml.widgets import Desktop, Dialog, Window
from navigator.testing import FakeTerminal, Until, run_app


class Notes(Window):
    def __init__(self, **kwargs) -> None:
        super().__init__(**kwargs)
        self.changed = True

    def must_ask(self) -> bool:
        return self.changed

    async def ask_to_close(self) -> bool:
        answer = await Dialog(
            title=self.title, prompt="Discard the changes?", buttons="yes-no"
        ).execute(self.application)
        return answer is True


root = Widget()
desktop = Desktop(parent=root)
desktop.fill_parent()
app = Application(root, terminal=FakeTerminal(80, 24))

notes = desktop.open(Notes(title="One", x=2, y=1, width=30, height=10))
other = desktop.open(Window(title="Two", x=10, y=4, width=30, height=10))
assert [w.number for w in desktop.windows()] == [1, 2]

desktop.tile()                       # one above the other
assert (notes.y, other.y) == (0, 12)

desktop.activate(notes)
run_app(app, [
    KeyEvent(key="f4", ctrl=True),   # Ctrl+F4: close the active window
    Until(lambda app: isinstance(app.modal, Dialog)),
    KeyEvent(key="enter"),           # Yes
    Until(lambda app: notes not in desktop.windows()),
])
assert desktop.active_window is other and other.number == 1
```

## 마크업으로 만든 메뉴 막대

메뉴는 트리로 작성합니다. `SubMenu`는 상자를 열고, `MenuItem`은 명령을 요청하며, `MenuLine`은 구분선입니다. 인라인 형식을 쓰면 항목 하나가 한 줄에 들어갑니다.

```nml
from navml.commands import CascadeWindows, CloseWindow, NextWindow, TileWindows, WindowManager, ZoomWindow
from navml.widgets.menu.menu_bar import MenuBar
from navml.widgets.menu.menu_item import MenuItem
from navml.widgets.menu.menu_line import MenuLine
from navml.widgets.menu.sub_menu import SubMenu

#: The application's menu.
MainMenu(MenuBar):
    SubMenu: text='~W~indow'
        id: window
        tooltip: "Arrange and switch windows"
        MenuItem: text='~Z~oom', command=ZoomWindow
        MenuItem: text='~N~ext', command=NextWindow
        MenuLine:
        MenuItem: text='~T~ile', command=TileWindows
        MenuItem: text='C~a~scade', command=CascadeWindows
        SubMenu: text='~M~ore'
            id: window_more
            MenuItem: text='~L~ist...', command=WindowManager, key='Alt-0'
        MenuLine:
        MenuItem: text='~C~lose', command=CloseWindow
            tooltip: "Close the active window"
```

- 지금 아무것도 실행할 수 없는 명령의 항목은 회색으로 표시됩니다. `command`가 없는 항목은 항상 회색입니다.
- `key`는 어떤 키 테이블도 그 명령을 바인딩하지 않을 때만 표시됩니다. 바인딩된 키는 바인딩에서 읽어 옵니다.
- `tooltip`은 열린 메뉴 위에 표시되고, `help_topic`은 그 항목이 강조된 동안 F1이 보여 주는 것입니다.
- 항목 옆의 ✓는 명령의 `checks()`(`commands:` 블록의 `checked:` 줄)입니다. `ticked: True`이면 그와 상관없이 체크됩니다.
- 모든 하위 메뉴에 `id`를 주십시오. Python이 그것을 찾는 방법입니다(`main_menu.window`).

## 창 자체의 메뉴

창의 자식인 `SubMenu`는 그 창이 활성인 동안 메뉴 막대에 합류하며, `after`/`before`(메뉴 막대의 영어 캡션)로 위치가 정해집니다. `local_menu`는 같은 메뉴를 그 창의 오른쪽 클릭 메뉴와 Shift+F10 메뉴로 만듭니다.

```nml
from navml.commands import CloseWindow, ZoomWindow
from navml.widgets.menu.menu_item import MenuItem
from navml.widgets.menu.menu_line import MenuLine
from navml.widgets.menu.sub_menu import SubMenu
from navml.widgets.window import Window

GameWindow(Window):
    title: "Game"
    local_menu: game_menu

    SubMenu: text='~G~ame', after='File'
        id: game_menu
        tooltip: "This window's commands"
        MenuItem: text='~Z~oom', command=ZoomWindow
        MenuLine:
        MenuItem: text='~C~lose', command=CloseWindow
```

메뉴 막대는 [`context`](../../reference/navml/widgets/menu/menu_bar/menu_bar.md#menubarcontext)가 그 창일 때 이런 메뉴를 보여 줍니다. Navigator는 이것을 데스크톱의 활성 창에 바인딩합니다.

## Python에서 메뉴 다루기

`MenuBar`와 `SubMenu`는 [`MenuContainer`](../../reference/navml/widgets/menu/sub_menu/sub_menu.md#menucontainer)의 메서드를 공유합니다. 기준점(`before=`, `after=`, `remove_entry`)은 항목, 물결표 없는 그 항목의 영어 캡션, 또는 명령입니다.

<!-- test -->
```python
from navkit.commands import Command
from navml.widgets import MenuBar


class Greet(Command):
    title = "Greet"


bar = MenuBar()
file = bar.add_submenu("~F~ile")
file.add_item("~O~pen", key="F3")
file.add_line()
file.add_item("~Q~uit")
file.add_item("~G~reet", Greet, before="Quit")

assert [getattr(e, "text", "---") for e in file.entries()] == ["~O~pen", "---", "~G~reet", "~Q~uit"]
assert bar.item_for(Greet).text == "~G~reet"
assert [e.text for e in bar.path_to(Greet)] == ["~F~ile", "~G~reet"]

file.entry("Open").disabled = True    # greyed whatever its command says
file.entry("Quit").hidden = True      # left out of the box
file.move_entry(Greet, after="Open")
file.remove_entry(Greet)
```

## 팝업 메뉴

[`PopupMenu`](../../reference/navml/widgets/menu/popup_menu/popup_menu.md#popupmenu)는 `SubMenu` 하나를 어디에든 보여 주고, 선택된 `MenuItem`이나 `None`을 응답합니다. 대화 상자처럼 `spawn`으로 시작하고 거기서 기다립니다.

<!-- test -->
```python
from navkit.application import Application
from navkit.events import KeyEvent
from navkit.widget import Widget
from navml.widgets import PopupMenu, SubMenu
from navigator.testing import FakeTerminal, Until, run_app

sort = SubMenu()
for caption in ("By ~n~ame", "By ~s~ize", "By ~d~ate"):
    sort.add_item(caption)       # no command: a choice, never greyed

chosen = []


async def pick(app: Application) -> None:
    item = await PopupMenu(sort, 5, 2, title="Sort").execute(app)
    chosen.append(item.text if item is not None else None)


app = Application(Widget(), terminal=FakeTerminal(60, 16))
run_app(app, [
    lambda app: app.spawn(pick(app)),
    KeyEvent(key="s", char="s"),
    Until(lambda app: chosen),
])
assert chosen == ["By ~s~ize"]
```

## 컨텍스트 메뉴

오른쪽 클릭, Menu 키, Shift+F10은 위젯의 컨텍스트 메뉴를 엽니다. 창은 `local_menu`에서 컨텍스트 메뉴를 얻습니다. 다른 위젯은 [`ContextMenuHost`](../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenuhost)를 믹스인하고 [`ContextMenu`](../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenu) 자식을 가집니다. 이 자식은 메뉴 막대에 합류하지 않습니다.

```python
from navml.widgets import ContextMenu, ContextMenuHost, ListViewer
from navml.widgets.dialog.commands import ClipboardCopy


class FileList(ContextMenuHost, ListViewer):
    def __init__(self, **kwargs) -> None:
        super().__init__(**kwargs)
        menu = ContextMenu(parent=self)
        menu.add_item("~C~opy", ClipboardCopy)

    def prepare_context(self, x: int, y: int) -> None:
        index = self.index_at(x, y)          # move to the row clicked first
        if index is not None:
            self.cursor = index
```

선택된 명령은 키보드를 가진 위젯이 아니라 호스트에서 실행됩니다. 포인터 아래에 있는 것에 따라 달라지는 메뉴를 만들려면 [`context_menu()`](../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenuhostcontext_menu)를 재정의하십시오.

## 명령 팔레트

Alt+Shift+P는 Navigator의 명령 팔레트를 엽니다. 키보드가 있던 곳에서 본, 명령을 가진 모든 `MenuItem`(활성이든 회색이든)과, 그곳에서 키 테이블이 바인딩하는 제목 있는 모든 명령이 나옵니다. 새 명령이 여기에 나타나는 데는 따로 필요한 것이 없습니다. `title`이 있는 메뉴 항목이나 키 바인딩이면 충분합니다.
