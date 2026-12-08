<!-- source: a4f4642c6a46 -->
# `.nml` 언어

`.nml` 문서는 위젯 클래스 하나를 선언합니다. 그 프로퍼티, 자식과 그 배치, 그리고 이벤트에 대한 한 줄짜리 반응입니다. 빌드가 이것을 Python으로 바꿉니다([컴포넌트](08-components.md) 참조). 문법은 Kivy처럼 들여쓰기 기반이고, 모델은 QML과 같습니다. 프로퍼티 값이 항상 최신 상태로 유지되는 식인 위젯들의 트리입니다.

## 문서 전체

```nml
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.field import Field

#: Ask for a file's new name.
RenameDialog(Dialog):
    #: The name before the rename.
    property old_name: ""

    modal_width: 52
    modal_height: 10
    title: "Rename"

    Field:
        id: entry
        y: 2
        anchors:
            left: 2
            right: 14
        label_text: "~N~ew name"
        label_width: 10

    Button:
        id: browse
        y: 2
        width: 11
        height: 2
        anchors:
            right: 2
        text: "~B~rowse"

    CheckBoxes:
        id: options
        y: 4
        height: 1
        anchors:
            left: 2
            right: 2
        items: ["~K~eep the extension"]
        visible: "." in root.old_name
```

위에서 아래로: Python 임포트, `#:` 문서 주석, 클래스와 그 기반 클래스를 지정하는 루트 블록, 선언된 프로퍼티 하나, 기반 클래스가 선언한 프로퍼티를 설정하는 세 줄, 그리고 각각 자신의 블록인 자식 셋입니다.

## 어휘 규칙

- 블록은 공백 문자로 된 들여쓰기로 만듭니다. 탭은 오류입니다.
- `:`로 끝나고 그 뒤에 아무것도 없는 줄은 블록을 엽니다.
- 논리적인 줄은 Python에서처럼 괄호가 열려 있는 동안에만 이어집니다.
- `#`는 그 뒤에 공백, 줄 끝 또는 `:`가 올 때만 주석을 시작하므로, `style:` 블록 안의 `#1e1e2e`는 색입니다.
- 선언, 프로퍼티 줄 또는 자식 바로 위의 `#:` 줄은 그것의 문서입니다. 생성기는 이 줄을 자신이 작성하는 Python에 복사합니다.

```nml
from navml.widgets.dialog.static_text import StaticText

Banner:
    # An ordinary comment: dropped.
    #: The text shown.  Kept: it documents the property.
    property message: ""

    StaticText:
        x: 1
        width: max(0, parent.width - 2)
        text: parent.message
        style:
            bg: #1e1e2e
```

## 임포트와 루트 블록

문서는 일반적인 Python `from ... import ...` 줄로 타입을 지정하며, 이 줄은 생성된 모듈에 그대로 복사됩니다. `import *`와 `from __future__`는 거부됩니다.

루트 블록의 머리는 클래스 이름을 정합니다. `Name(Base):`는 임포트한 클래스에서 파생하고, 그냥 `Name:`은 [`Widget`](../../reference/navkit/widget.md#widget)에서 파생합니다.

```nml
from navml.widgets.window import Window

#: A window on the desktop.
NotesWindow(Window):
    title: "Notes"
```

- 루트 블록은 `id`를 받지 않습니다. 모든 식에서 루트는 `root`입니다.
- `Banner(Widget):`이 아니라 그냥 `Banner:`라고 쓰십시오. 이름을 밝힌 기반 클래스는 임포트되어 있어야 합니다.
- 자식의 타입은 인자 없이 생성할 수 있어야 합니다. 자식 블록은 `Type(parent=self)`로 컴파일됩니다.

## 자식과 id

블록 안에서 대문자로 시작하는 머리는 자식 위젯입니다. `id`를 주면 그 자식은 루트의 속성이 되어, 문서의 모든 식과 Python 절반에서 접근할 수 있습니다.

```nml
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label

Prompt:
    Label:
        x: 0
        width: 8
        text: "~Q~uery"
        link: query

    InputLine:
        id: query
        x: 9
        width: max(0, parent.width - 9)
```

- id는 문서 안에서 유일해야 하며, 루트의 프로퍼티를 가려서는 안 됩니다(`name`은 `Widget.name`이므로 거부됩니다).
- Python에서 이 자식은 `prompt.query`입니다.

## 프로퍼티 줄

`name: expression`은 프로퍼티를 설정합니다. 반응형인 무언가를 읽는 식은 **바인딩**이 됩니다. 읽은 것이 바뀔 때마다 다시 평가됩니다.

```nml
from navml.widgets.dialog.static_text import StaticText

Status:
    property count: 0

    StaticText:
        id: line
        width: parent.width
        text: "Nothing" if root.count == 0 else str(root.count)
        visible: parent.height > 0
```

식 안의 이름은 다음 순서로 결정됩니다.

| 이름 | 뜻 |
|---|---|
| `self` | 그 줄이 있는 위젯 |
| `parent` | 그 위젯의 부모 |
| `root` | 문서가 선언하는 컴포넌트 |
| 위젯 자신의 프로퍼티 (`width`, `text`) | 그 프로퍼티 |
| `id` | 루트의 그 자식 |
| 그 밖의 모든 것 | 전역 이름: 내장 이름 또는 임포트 |

그냥 쓴 이름은 위젯 자신의 프로퍼티를 먼저 뜻합니다. `Label` 아래에서 `text`는 `id: text`가 있더라도 레이블의 캡션입니다. 그 자식에 접근하려면 `root.text`라고 쓰십시오.

반응형인 것을 아무것도 읽지 않는 줄은 평범한 대입입니다(`width: 11`). 임포트한 모듈이나 객체를 읽는 줄(`SETTINGS.interface.clock`)은 그 값이 바뀔 수 있으므로 바인딩됩니다.

## 한 번 설정: `name = expression`

`:` 대신 `=`를 쓰면 위젯이 만들어지는 동안 식을 한 번 평가하고 그 결과를 대입합니다. 위젯 자신이 나중에 바꾸는 프로퍼티(패널의 경로, 창의 사각형)에 쓰십시오. 바인딩이라면 이를 금지할 것입니다.

```nml
from navml.widgets.window import Window

#: Opens at a fixed place; the user moves it afterwards.
ToolWindow(Window):
    x = 4
    y = 2
    width = 40
    height = 12
    title: "Tools"
```

살아 있는 바인딩 위에 대입하면 예외가 발생하므로, 프로퍼티를 탐색하며 바꾸는 것은 그 프로퍼티를 바인딩해서는 안 됩니다.

## 선언

다섯 가지 지시 줄이 루트의 클래스에 무언가를 선언합니다. 모두 루트 블록의 줄입니다.

```nml
from navml.widgets.dialog.input_line import InputLine

Search:
    #: A new reactive property, with its default.
    property case_sensitive: False

    #: A property a stylesheet sets: its default, then the other values allowed.
    style_property icons: auto | none

    #: Another name for a child's property, read and written through.
    alias query: entry.value

    #: Override a plain class attribute the base already has.
    class default_height: 1

    #: An event class this component emits, created in the generated module.
    event Submitted

    InputLine:
        id: entry
        width: parent.width
```

- `property` 값은 식입니다. 타입은 기본값에서 추론됩니다.
- `style_property` 값은 Python이 아니라 스타일시트의 값입니다: `auto | none`, `0`, `true`.
- `alias` 대상은 `id.attribute`이며, 한 단계 깊이까지만 됩니다. 별칭을 통해 대입한 바인딩은 별칭을 가진 위젯을 기준으로 평가됩니다.
- `class`는 기반 클래스에 이미 있는 속성을 지정해야 하며, 그 값에는 임포트만 쓸 수 있습니다.
- `event Submitted`는 클래스에 `emits` 항목과 핸들러 이름 `on_submitted`를 줍니다. Python 절반이 내보내는 이벤트는 대신 Python에서 선언하며, 절대 양쪽 모두에서 선언하지 않습니다.

## 핸들러

위젯에 쓴 `on_<event>: statement`는 한 줄짜리 핸들러입니다. 인자는 `event` 하나이며, 언제나 이벤트를 소비합니다. `await`를 쓸 수 있습니다.

```nml
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog

AskDialog(Dialog):
    buttons: "none"
    event Picked

    Button:
        id: pick
        x: 2
        y: 2
        width: 11
        height: 2
        text: "~P~ick"
        on_click: await root.emit(Picked())

    Button:
        id: later
        x: 15
        y: 2
        width: 11
        height: 2
        text: "~L~ater"
        on_click: root.close("later")
```

- 한 줄은 그 위젯의 클래스가 내보내는 이벤트만 처리할 수 있습니다(`Button`은 `ClickEvent`를 내보내므로 `on_click`).
- 문장 하나보다 긴 것은 Python 절반의 메서드로 만들고, 그 줄에서 그 메서드를 호출합니다.
- 핸들러에서 대화 상자를 시작하려면 `spawn`에 넘기십시오: `on_click: root.spawn(root.edit_link())`. 핸들러 안에서 대화 상자를 절대 await하지 마십시오.

`id`가 있는 모든 자식은 그 클래스가 내보내는 각 이벤트에 대해 `on_<id>_<event>` 메서드도 받습니다. 생성된 메서드는 아무것도 하지 않으니, Python 절반에서 오버라이드하십시오.

```nml
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog

PathDialog(Dialog):
    Button:
        id: browse
        x: 2
        y: 2
        width: 11
        height: 2
        text: "~B~rowse"
```

```python
# path_dialog.py
from navkit.events import Event
from navml.widgets.dialog.dialog import Dialog


class PathDialog(Dialog):
    async def on_browse_click(self, event: Event) -> bool:
        self.spawn(self.browse())
        return True

    async def browse(self) -> None:
        ...
```

그 자식에 명시적인 `on_click:` 줄이 있으면 `on_browse_click` 경로를 대신합니다.

## 인라인 자식 형식

자식의 머리에는 프로퍼티를 키워드 인자로 적을 수 있습니다. 각 인자는 자신이 나타내는 프로퍼티 줄이 되므로, 결과는 블록 형식과 같습니다. 본문이 여전히 뒤따를 수 있습니다.

```nml
from navml.commands import CloseWindow, ZoomWindow
from navml.widgets.menu.menu_item import MenuItem
from navml.widgets.menu.menu_line import MenuLine
from navml.widgets.menu.sub_menu import SubMenu
from navml.widgets.window import Window

ViewerWindow(Window):
    SubMenu: text='~V~iew', after='File'
        id: view_menu
        tooltip: "What the viewer shows"
        MenuItem: text='~Z~oom', command=ZoomWindow, key='Alt-Z'
        MenuLine:
        MenuItem: text='~C~lose', command=CloseWindow
            tooltip: "Close this window"
```

머리에 쓸 수 없는 것: `id=`, `on_*=`, 그리고 블록들(`style`, `keys`, `anchors`, `when`). 루트 블록에는 인라인 형식이 없습니다.

## `style:`

어느 위젯에든 쓸 수 있는 `style:` 블록은 그 위젯 하나만을 위한 스타일시트 선언 집합입니다. 빌드할 때 검사되며, `$variables`는 프로그램이 실행될 때 결정됩니다. [스타일시트](06-stylesheets.md)를 참조하십시오.

```nml
from navml.widgets.dialog.static_text import StaticText

Footer:
    style:
        bg: $dialog-bg

    StaticText:
        width: parent.width
        text: "Ready"
        style:
            fg: yellow
            bold: true
```

## `keys:`

루트에서만 씁니다. 컴포넌트의 키 테이블이며, 키 사양을 명령에 대응시킵니다.

```nml
from navml.commands import CloseWindow, ZoomWindow
from navml.widgets.window import Window

LogWindow(Window):
    keys:
        escape: CloseWindow
        f5: ZoomWindow
        ctrl+k z: ZoomWindow
```

`ctrl+k z`는 연속 키(chord)입니다. 두 키를 차례로 누릅니다. [이벤트, 명령, 키](05-events-commands-keys.md)를 참조하십시오.

## `commands:`

루트에서만 씁니다. 이 컴포넌트가 처리하는 명령들이며, 각각 문장 하나입니다. 명령 아래의 `enabled:`와 `checked:` 줄은 언제 실행할 수 있는지, 그리고 메뉴가 체크 표시를 할지를 말합니다.

```nml
from navml.commands import ZoomWindow
from navml.widgets.dialog.commands import Clear
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.window import Window

EditorWindow(Window):
    commands:
        ZoomWindow: root.toggle_zoom()
            checked: root.zoomed
        Clear: root.entry.value = ""
            enabled: root.entry.value != ""

    InputLine:
        id: entry
        x: 1
        y: 1
        width: max(0, parent.width - 2)
```

각 줄은 명령이 전달되는 메서드(`on_zoom_window`, `on_clear`)로 컴파일됩니다. 문장이 둘 이상 필요하거나 명령을 거절해야 하는 핸들러는 Python에 둡니다.

## `anchors:`

위젯이 놓이는 곳을 가장자리로 말합니다. 빌드가 이것을 `x`/`y`/`width`/`height` 바인딩으로 바꿉니다.

```nml
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.list_viewer import ListViewer
from navml.widgets.dialog.static_text import StaticText

Picker:
    StaticText:
        id: heading
        anchors:
            left: 1
            right: 1
            top: 0
        text: "Pick one"

    ListViewer:
        id: list
        anchors:
            left: 1
            right: 1
            below: heading + 1
            bottom: 3

    Button:
        id: ok
        width: 11
        height: 2
        anchors:
            center: horizontal
            bottom: 0
        text: "O~K~"
```

| 키 | 뜻 |
|---|---|
| `left`, `top` | 부모의 시작 가장자리로부터의 간격 |
| `right`, `bottom` | 부모의 끝 가장자리로부터의 간격. 이것만 있으면 위젯은 크기를 유지함 |
| `after: id + gap`, `below: id + gap` | 형제의 끝 가장자리를 그만큼 지나서 |
| `before: id + gap`, `above: id + gap` | 형제의 시작 가장자리에서 그만큼 못 미쳐서 |
| 한 축의 시작과 끝 | 그 사이로 늘어남 |
| `fill: N` | 네 간격 모두 |
| `center: horizontal`, `vertical`, `both` | 부모의 가운데 |

앵커로 지정한 변은 프로퍼티 줄로 다시 쓸 수 없습니다. 레이아웃의 자식은 레이아웃이 배치하므로 앵커를 받지 않습니다.

## `when` 블록

`when CONDITION:`은 조건이 성립하는 동안 위젯 자신의 줄을 대신하는 프로퍼티 줄들(그리고 `anchors:` 블록 많아야 하나)을 담습니다. 이것이 대신하는 각 줄은 블록 바깥에도 쓰여 있어야 합니다.

```nml
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.radio_buttons import RadioButtons

Choice:
    Label:
        x: 2
        y: 1
        width: 14
        when parent.width < 60:
            y: 2
        text: "~M~ode"
        link: mode

    RadioButtons:
        id: mode
        x: 18
        y: 1
        width: max(0, parent.width - 20)
        height: 1
        when parent.width < 60:
            x: 2
            y: 3
            width: max(0, parent.width - 4)
            height: 2
        items: ["~F~ast", "~S~afe"]
```

`when` 블록이 여럿이면 조건이 성립하는 첫 블록이 이깁니다.

## 예약된 이름

- `self`, `root`, `parent`, `event`는 모든 식에서 뜻이 정해져 있습니다. 어떤 id, 프로퍼티, 임포트도 이 이름을 쓸 수 없습니다.
- `when`은 키워드입니다. 어떤 프로퍼티나 id도 이 이름을 쓸 수 없습니다.
- 생성기가 자신을 위해 쓰는 것은 모두 `_`로 시작하므로, 그 밖의 이름은 자유롭게 쓸 수 있습니다.

## 캡션은 번역됩니다

`text`, `title`, `label_text`, `items` 또는 `prompt`에 준 문자열 리터럴은 자동으로 번역되며 언어 변경을 따라갑니다. 다른 프로퍼티의 문자열(`key:`, `history_id:`)은 이름이므로 쓴 그대로 남습니다. [번역과 오른쪽에서 왼쪽으로 쓰는 텍스트](13-i18n.md)를 참조하십시오.
