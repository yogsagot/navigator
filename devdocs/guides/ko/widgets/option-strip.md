<!-- source: 0c7682ce2495 -->
# OptionStrip

창의 옵션을 한 행으로 늘어놓은 것입니다. 각 옵션은 괄호 안의 짧은 레이블이며, 켜져 있는 동안 밝게 표시되고 클릭으로
전환됩니다. 편집기와 뷰어의 아래쪽 테두리에 있는 `═[↩]═[¶]═`가 그 예입니다. 각 항목은 명령입니다. 밝게 표시되는지는 그 명령의
`checks` 응답이, 흐리게 표시되는지는 `enables` 응답이 정하므로, 이 줄과 메뉴가 서로 어긋날 수 없습니다.

![아래쪽 테두리에 옵션 줄이 있는 창, Wrap은 켜져 있고 Hidden은 꺼져 있음](../../en/widgets/shots/option-strip.svg)

## 마크업에서

```nml
from navml.widgets.option_strip import OptionStrip
from navml.widgets.window import Window

#: A window with its options on the bottom frame, right-aligned.
NotesWindow(Window):
    title: "Notes"

    OptionStrip:
        id: options
        target: root
        room: max(0, parent.width - 6)
        width: self.used_width
        height: 1
        anchors:
            right: 3
            bottom: 0
```

항목은 `OptionItem`이며, 그 레이블은 호출 가능한 객체이므로 직접 작성한 절반에서 생성자 다음에 줍니다:
`self.options.items = (OptionItem(ToggleWrap, lambda: "Wrap"), ...)`.

## Python에서

<!-- shot: 40x9 -->
```python
from navkit.commands import Command
from navkit.reactive import bind, reactive
from navml.widgets.option_strip import OptionItem, OptionStrip
from navml.widgets.window import Window


class ToggleWrap(Command):
    title = "Wrap lines"


class ToggleHidden(Command):
    title = "Show hidden characters"


class Notes(Window):
    keys = {"ctrl+w": ToggleWrap}

    wrap: bool = reactive(True)
    hidden: bool = reactive(False)

    def checks(self, command):
        if isinstance(command, ToggleWrap):
            return self.wrap
        if isinstance(command, ToggleHidden):
            return self.hidden
        return super().checks(command)

    async def on_toggle_wrap(self, command) -> bool:
        self.wrap = not self.wrap
        return True

    async def on_toggle_hidden(self, command) -> bool:
        self.hidden = not self.hidden
        return True


def example() -> Notes:
    notes = Notes(title="Notes", x=2, y=1, width=36, height=7)
    strip = OptionStrip(parent=notes)
    strip.target = notes
    strip.items = (
        OptionItem(ToggleWrap, lambda: "Wrap", tooltip=lambda: "Wrap long lines"),
        OptionItem(ToggleHidden, lambda: "Hidden", tooltip=lambda: "Show tabs and line ends"),
    )
    strip.room = bind(lambda s: max(0, s.parent.width - 6))
    strip.width = bind(lambda s: s.used_width)
    strip.height = 1
    strip.x = bind(lambda s: s.parent.width - s.width - 3)
    strip.y = bind(lambda s: s.parent.height - 1)
    return notes
```

이 줄은 항목만 그리고 그 사이에는 아무것도 그리지 않으므로, 테두리 위에서는 테두리 자신의 선이 비쳐 보입니다. 색은 자신이
놓인 위젯의 것을 따릅니다. 라이브러리의 스타일시트에는 켜진 항목을 나머지와 구별하는 규칙이 없으므로, 놓이는 곳에서 규칙을
하나 주십시오.

```nss
Notes OptionStrip::item:checked   { reverse: true }
Notes OptionStrip::item:disabled  { dim: true }
```

Ctrl+W(창의 키)와 `[Wrap]` 클릭은 같은 명령을 실행하고, 줄은 같은 응답에 따라 밝게 표시됩니다. 따로 알려 줄 필요가 없습니다.

## 프로퍼티

| 프로퍼티 | 기본값 | 설명 |
|---|---|---|
| `items` | `()` | 왼쪽에서 오른쪽 순서의 `OptionItem`들. 제자리에서 바꾸지 않고 통째로 교체합니다. |
| `target` | `None` | 누구의 옵션인지: 클릭한 명령이 출발하는 위젯이자, 그 `checks`와 `enables`가 응답하는 위젯. |
| `room` | `0` | 쓸 수 있는 열 수. 이를 넘어갈 항목은 마지막 것부터 빠집니다. |
| `used_width` | 계산된 값 | 보이는 항목이 차지하는 너비. `width`를 여기에 바인딩합니다. |

`OptionItem(command, label, lit=None, tooltip=None)`:

| 필드 | 설명 |
|---|---|
| `command` | 클릭하면 실행되는 명령. 클래스 또는 인스턴스. |
| `label` | 괄호 사이의 텍스트를 주는 호출 가능한 객체. `""`이면 그 항목을 당분간 뺍니다. |
| `lit` | 명령의 `checks`를 대신하는 호출 가능한 객체: 스위치가 아니라 값에 따라 밝게 표시할 때. |
| `tooltip` | 항목이 무엇인지 알려 주는 호출 가능한 객체. 그 명령에 바인딩된 키가 뒤에 덧붙습니다. |

`option_label(word, (unicode, nerd), glyphs)`는 터미널의 글리프 단계가 그릴 수 있는 기호를 고르고, 없으면 단어를
고릅니다. `::item` 파트는 `:checked`(켜짐)와 `:disabled`(그 명령을 실행할 수 없음) 상태를 받습니다.

## 참고 항목

- [라이브러리 레퍼런스의 `OptionStrip`](../../../reference/navml/widgets/option_strip/option_strip.md#optionstrip)
- [Window](window.md): 대개 그 테두리 위에 놓입니다
- `checks`와 `enables`는 [이벤트, 명령, 키](../05-events-commands-keys.md)를 보십시오
