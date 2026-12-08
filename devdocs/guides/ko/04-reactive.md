<!-- source: 6222934c4d1d -->
# 반응형 값

반응형 속성은 일반 속성처럼 보이지만 누가 자신을 읽었는지 기억합니다. 값을 바꾸면 그로부터 파생된 모든 것이 낡은
것이 되고, 그 값을 그린 위젯은 다시 그려집니다. 이 모든 것은
[`navkit.reactive`](../../reference/navkit/reactive.md)에 있습니다.

| 선언 | 무엇인가 |
|---|---|
| [`reactive(default)`](../../reference/navkit/reactive.md#reactive) | 원천: 직접 대입하는 값 |
| [`computed`](../../reference/navkit/reactive.md#computed) | 다른 값에서 파생된 값으로, 그 값들이 바뀐 뒤 읽힐 때 다시 계산됩니다 |
| [`bind(expression)`](../../reference/navkit/reactive.md#bind) | 식을 따라가는 *인스턴스 하나*의 반응형 속성 |
| [`effect(obj, function)`](../../reference/navkit/reactive.md#effect) | 입력이 바뀐 뒤 다시 실행되는 부수 효과 |

## `reactive`와 `computed`

<!-- test -->
```python
from navkit.reactive import computed, reactive


class Selection:
    names: tuple[str, ...] = reactive(())
    cursor: int = reactive(0)

    @computed
    def current(self) -> str | None:
        return self.names[self.cursor] if self.names else None


selection = Selection()
selection.names = ("a.txt", "b.txt")
selection.cursor = 1
assert selection.current == "b.txt"  # recomputed on read, once
```

`__dict__`가 있는 객체라면 어떤 것이든 반응형 속성을 가질 수 있습니다. [`Widget`](../../reference/navkit/widget.md#widget)에서는
어떤 반응형 속성이 바뀌든 다시 그리기를 요청합니다. 변경 가능한 기본값은 `factory=`로 주십시오:
`entries: list = reactive(factory=list)`.

**대입은 타입 어노테이션에 맞는지 검사됩니다.** `count: int = reactive(0)`은 `str`을
[`ReactiveTypeError`](../../reference/navkit/reactive.md#reactivetypeerror)(`TypeError`의 일종)로 거부합니다.
검사를 건너뛰려면 `Any`로 어노테이션하거나 아예 어노테이션하지 마십시오.

## 컬렉션은 교체해야 합니다

변경은 속성에 *다른* 값이 대입될 때 감지됩니다. 리스트를 제자리에서 수정하고 다시 대입해도 아무것도 바뀌지 않습니다.

```python
panel.entries.append(entry)               # nobody is told
panel.entries = panel.entries             # still nobody: the same object

panel.entries = [*panel.entries, entry]   # a new list: noticed
widget.classes = widget.classes | {"hot"} # frozensets the same way (or add_class())
```

## 계산된 값은 쓰기를 할 수 없습니다

계산된 값(computed)은 순수합니다. 언제든, 심지어 그리는 도중에도 다시 실행될 수 있습니다. 계산된 값 안에서 반응형
속성에 대입하면 [`ReactiveError`](../../reference/navkit/reactive.md#reactiveerror)가 발생합니다. 그런 일에는
이펙트를 쓰십시오.

```python
class Panel(Widget):
    @computed
    def total(self):
        self.status = "counting"  # ReactiveError: Panel.total is computed and may not assign Panel.status
        return sum(entry.size for entry in self.entries)
```

## 바인딩

`obj.attr = bind(lambda obj: ...)`는 인스턴스 하나의 속성이 식을 따라가게 합니다. 식은 그 속성을 가진 객체를
받습니다. 식은 지연 실행되며, 읽은 것 중 무언가가 바뀌었을 때만 다시 실행됩니다. 마크업의 프로퍼티 식이 컴파일되는
결과가 바로 이것입니다.

<!-- test -->
```python
from navkit.reactive import ReactiveError, bind, is_bound, reactive, unbind
from navkit.widget import Widget

parent = Widget(width=80, height=25)
child = parent.add(Widget())
child.width = bind(lambda w: w.parent.width // 2)
assert child.width == 40
parent.width = 100
assert child.width == 50

try:
    child.width = 10  # assigning over a live binding raises
except ReactiveError:
    pass

unbind(child, Widget.width)  # keeps the last value; now assignable again
child.width = 10
assert not is_bound(child, Widget.width)
```

- **살아 있는 바인딩 위에 값을 대입하면 예외가 발생합니다.** 먼저 `unbind()`하거나, 다른 `bind()`를 대입해
  교체하십시오.
- [`unbind()`](../../reference/navkit/reactive.md#unbind), [`is_bound()`](../../reference/navkit/reactive.md#is_bound),
  [`peek()`](../../reference/navkit/reactive.md#peek)는 속성을 문자열이 아니라 클래스 속성(`Widget.width`)으로
  지정합니다.
- 반응형이 아닌 속성에 `bind()`하면 그냥 저장될 뿐 아무것도 따라가지 않습니다. 그 repr인
  `<unassigned binding ...>`을 보면 알 수 있습니다.
- 패널의 `path`처럼 위젯이 스스로 탐색하는 위젯 프로퍼티는 바인딩할 수 없습니다. 사용자가 이동할 때 대입되기
  때문입니다. 대신 시작 값을 주십시오.

## 이펙트

이펙트는 처음에 곧바로 한 번 실행되고(그렇게 해서 무엇을 읽는지 알게 됩니다), 그 값 중 하나가 바뀐 뒤 다시
실행됩니다. 이펙트는 **이벤트 배치가 끝난 뒤, 그리기 전에** 실행되며, 핸들러 도중에는 절대 실행되지 않습니다.
이펙트는 대입하거나, 스레드를 통해 디스크를 읽거나, 그 밖의 무엇이든 할 수 있습니다.

<!-- test -->
```python
from navkit.application import Application
from navkit.events import KeyEvent
from navkit.reactive import effect, reactive
from navkit.widget import Widget
from navigator.testing import FakeTerminal, run_app


class Viewer(Widget):
    path: str = reactive("")
    title: str = reactive("")

    def mounted(self):
        # In mounted(), not __init__: remove() disposes a widget's effects.
        effect(self, Viewer._retitle)

    def _retitle(self):
        self.title = f"View: {self.path or 'nothing'}"

    async def on_key(self, event):
        self.path = "/etc/hosts"
        return True


viewer = Viewer()
run_app(Application(viewer, terminal=FakeTerminal()), [KeyEvent("enter")])
assert viewer.title == "View: /etc/hosts"
```

제거되었다가 다시 들어갈 수 있는 위젯이라면 **이펙트는 `mounted()`에 두십시오.**
[`remove()`](../../reference/navkit/widget.md#widgetremove)는 하위 트리 전체의 이펙트를 해제하고, 다시 들어간
위젯은 다시 마운트됩니다. `effect()`는 핸들을 반환하며, 그 `dispose()`로 이펙트를 더 일찍 멈출 수 있습니다.

이펙트 안에서 값에 의존하지 않고 읽으려면 [`peek(obj, Class.attr)`](../../reference/navkit/reactive.md#peek)를
쓰십시오. 보통 이펙트가 곧 대입하려는 속성을 읽을 때입니다.

## 애플리케이션 없이 테스트하기

실행 중인 루프가 없으면 큐에 쌓인 이펙트를 아무도 실행하지 않습니다. 모델을 직접 바꾸는 테스트는 단언하기 전에
[`settle()`](../../reference/navigator/testing.md#settle)을 호출합니다.

<!-- test -->
```python
from navkit.reactive import effect, reactive
from navigator.testing import settle


class Model:
    query: str = reactive("")


model = Model()
searches = []
effect(model, lambda m: searches.append(m.query))
model.query = "*.py"
assert searches == [""]  # queued, not run
settle()
assert searches == ["", "*.py"]
```
