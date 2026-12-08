<!-- source: 315cf2589486 -->
# 스타일시트

색은 코드에 절대 쓰지 않습니다. 위젯은 `self.style`이나 `self.part_style(...)`로 그리고, 그것이 무엇인지는 `.nss` 스타일시트가 정합니다. 이 언어는 모양이 CSS와 같습니다. 선택자, 중괄호, 명시도에 따른 캐스케이드가 있습니다.

## 시트 하나

```nss
/* Variables first; a theme redefines them. */
$surface: blue;
$accent: light_cyan;

Panel { fg: $accent; bg: $surface }
Panel:focused { bold: true }
Panel::row:selected { fg: black; bg: cyan }
Panel:active::row:selected { bg: light_cyan }
Dialog Button.default { fg: white }
#clock { fg: yellow; bg: black }
MenuBar, KeyBar { fg: black; bg: cyan }
```

선언은 [`Style`](../../reference/navkit/style.md#style)의 필드(`fg`, `bg`, `bold`, `dim`, `italic`, `underline`, `reverse`, `strike`)이거나 위젯이 선언하는 프로퍼티(아래 참조)입니다. 값은 리터럴입니다.

| 종류 | 표기 |
|---|---|
| 이름 있는 색 | `black` ... `light_gray`, `dark_gray` ... `white` (VGA의 열여섯 가지 이름) |
| 팔레트 인덱스 | `0`부터 `255`까지 |
| 트루 컬러 | `#0088ff`, `rgb(0, 136, 255)` |
| 터미널 자체의 색 | `default` (`fg`와 `bg`에서) |
| 플래그 | `true`, `false` |
| 변수 | `$name` |

알 수 없는 프로퍼티, 읽을 수 없는 값, 정의되지 않은 변수는 해당 줄을 알려 주는 오류가 됩니다.

## 선택자

| 선택자 | 일치하는 대상 |
|---|---|
| `Panel` | 클래스나 기반 클래스의 이름이 `Panel`인 위젯 |
| `.default` | `classes`에 그 클래스가 있는 위젯 |
| `:focused` | 그 이름의 속성이 참인 위젯 (`focused`, `focus_within`, `hovered`, `inert`, 또는 직접 정의한 아무 반응형 속성) |
| `:not(.hidden)` | 복합 선택자의 부정 |
| `#clock` | `name`이 `clock`인 위젯 |
| `Panel::row` | 위젯이 그리는 *파트*이며, 위젯이 아님 |
| `Dialog Button`, `Dialog > Button` | 자손, 자식 |

명시도는 CSS와 같습니다. 이름, 그다음 클래스와 상태, 그다음 타입 순입니다. 동점이면 나중에 로드된 규칙이 이깁니다. `!important`는 없습니다.

`#name`은 마크업의 `id`가 아니라 반응형 [`Widget.name`](../../reference/navkit/widget.md#widgetname)과 일치합니다. 규칙이 지목하는 위젯은 마크업에 `name: "clock"`이 있어야 합니다.

## 캐스케이드

위젯의 [`style`](../../reference/navkit/widget.md#widgetstyle)은 계산된 값이며, 다음 순서로 계산됩니다.

1. 부모의 스타일(모든 `Style` 필드가 상속됩니다),
2. 일치하는 규칙들,
3. 위젯 자신의 [`inline_style`](../../reference/navkit/widget.md#widgetinline_style).

시트가 아무 말도 하지 않는 위젯은 컨테이너와 같은 모습입니다. `style`에는 대입할 수 없습니다. 위젯 하나의 스타일을 바꾸려면 인라인 스타일을 쓰거나 클래스를 붙입니다.

```python
widget.merge_style("bg: red")        # overlays one property, keeps the rest
widget.inline_style = "fg: white; bold: true"  # replaces the inline style
widget.add_class("warning")          # matches .warning rules
widget.remove_class("warning")
```

반응형 속성만 스타일을 다시 적용합니다. 일반 속성을 읽는 `:state`는 한 번 일치하고 다시는 일치하지 않습니다.

## 파트

위젯이 그리지만 그 자체로 위젯은 아닌 것(목록의 행, 테두리의 제목)이 파트입니다. 위젯은 자신의 파트를 선언하고, 그릴 때 그 상태를 넘겨줍니다.

<!-- test -->
```python
from navkit.application import Application
from navkit.reactive import reactive
from navkit.style import BLUE, CYAN, WHITE, YELLOW
from navkit.stylesheet import parse
from navkit.widget import Widget


class Names(Widget):
    parts = ("row",)
    items: tuple[str, ...] = reactive(())
    cursor: int = reactive(0)

    def render(self, surface):
        surface.fill(0, 0, self.width, self.height, " ", self.style)
        for y, name in enumerate(self.items[: self.height]):
            style = self.part_style("row", selected=y == self.cursor, classes=[name.rsplit(".", 1)[-1]])
            surface.draw_text(0, y, name.ljust(self.width), style, self.width)


sheet = parse("""
Names { fg: white; bg: blue }
Names::row.py { fg: yellow }
Names::row:selected { bg: cyan }
""")
names = Names(width=20, height=5)
Application(names, stylesheet=sheet)  # attaching it to an application gives it the sheet
names.items = ("setup.py", "README.md")

assert names.style.fg == WHITE and names.style.bg == BLUE
assert names.part_style("row", selected=True, classes=["py"]).bg == CYAN
assert names.part_style("row", classes=["py"]).fg == YELLOW
```

- `part_style(part, *, classes=(), **states)`는 파트의 클래스와 상태를 받습니다. 참인 상태만 셈에 들어갑니다.
- 파트는 위젯 자신의 스타일을 상속합니다. 위젯 자신의 상태나 클래스로 파트를 좁힐 수 있습니다: `Panel:active::row`, `EditWindow.modified::title`.
- 위젯이 `parts`에 나열하지 않은 파트 이름은 처음 그릴 때 예외를 발생시킵니다.
- 파트는 셀마다가 아니라 행이나 프레임마다 한 번 결정하십시오.

## 스타일 프로퍼티

색이 아닌 설정(테두리, 문자 집합)은 그것을 읽는 위젯에 선언된 [`StyleProperty`](../../reference/navkit/stylesheet.md#styleproperty)입니다. 기본값이 타입을 정하고, `values`는 키워드를 정해진 어휘로 제한합니다. 이것들은 상속되지 않습니다.

<!-- test -->
```python
from navkit.application import Application
from navkit.stylesheet import StyleProperty, parse
from navkit.widget import Widget


class Meter(Widget):
    meter_marks = StyleProperty("blocks", values=("blocks", "hashes"))

    def render(self, surface):
        mark = "#" if self.meter_marks == "hashes" else "█"
        surface.draw_text(0, 0, mark * 5, self.style)


meter = Meter(name="cpu")
Application(meter, stylesheet=parse("#cpu { meter_marks: hashes }"))
assert meter.meter_marks == "hashes"

other = Meter()
other.merge_style("meter_marks: blocks")
assert other.meter_marks == "blocks"
```

스타일 프로퍼티를 읽으면 캐스케이드의 답이 나오고, 대입하면 예외가 발생합니다. 임포트된 어떤 위젯도 선언하지 않은 프로퍼티를 지목하는 시트는 거부되므로, **시트는 그것이 스타일을 지정하는 위젯들을 임포트한 뒤에 파싱합니다**. `Widget.border`(`single`, `double`, ...)와 `Widget.caret`(커서의 모양)은 모든 위젯에 선언되어 있습니다.

## 마크업에서

컴포넌트의 `style:` 블록은 그 컴포넌트의 인라인 스타일이며, 변수를 포함해 시트와 같은 값 문법을 씁니다.

```nml
from navkit.widget import Widget

StatusLine(Widget):
    name: "status"
    style:
        fg: black
        bg: $accent
```

## 시트와 테마 로드하기

[`parse(text)`](../../reference/navkit/stylesheet.md#parse)는 시트 하나를 읽고, [`read(*paths)`](../../reference/navkit/stylesheet.md#read)와 [`load(pairs)`](../../reference/navkit/stylesheet.md#load)는 여러 시트를 순서대로 병합합니다. 모든 시트의 변수가 먼저 병합되며 나중 것이 이기므로, 테마는 규칙 다음에 로드되는 변수 정의의 시트입니다.

```python
from navkit.stylesheet import read

app.stylesheet = read("app.nss", "themes/dark.nss")  # reactive: the next frame repaints in the new colours
```

위젯은 [`stylesheet`](../../reference/navkit/widget.md#widgetstylesheet)에 자신의 시트를 가져올 수 있으며, 그러면 애플리케이션의 시트 대신 그 시트가 위젯과 그 하위 트리를 다스립니다.

Navigator의 규칙은 `navigator/styles/navigator.nss`(그리고 `attributes.nss`)에 있고, `navigator/styles/themes/`의 각 테마가 변수를 정의합니다. `navigator/lib/appearance/scheme.py`의 `load_scheme(theme)`가 위젯들을 임포트하고 시트들을 순서대로 읽습니다.

```python
from navigator.lib.appearance.scheme import load_scheme

app.stylesheet = load_scheme("nord")
```

`--theme NAME`은 시작할 때 테마 하나를 고르고, `--list-themes`는 테마 이름들을 보여 줍니다. 사용자가 *옵션 > 색*에서 만든 팔레트와 저장한 테마는 `navigator.ini` 옆에 있습니다.
