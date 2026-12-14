<!-- source: 4c2eabd8dc21 -->
# Toast

지나가는 한마디입니다. 무언가 일어났다는 것, 예컨대 백그라운드 복사가 끝났다는 것을 알리는 작은 테두리 상자로, 몇 초 뒤나 클릭하면 저절로 사라집니다. 키보드를 받지 않으며 응답을 기다리지도 않습니다. 응답이 필요하면 [Dialog](dialog.md)를 쓰십시오.

![화면 오른쪽 아래에 있는, Copy라는 제목으로 12 files copied를 알리는 토스트](../../en/widgets/shots/toast.svg)

## 마크업에서

토스트는 무언가 일어났을 때 만들어지므로, 선언하기보다는 핸들러에서 띄웁니다. 그래도 창이 토스트에 자기만의 자리를 줄 수는 있습니다.

```nml
from navml.widgets.toast import Toast

#: A board with a toast pinned to its bottom right, shown while there is news.
Board:
    #: The last thing that happened; "" for nothing.
    property news: ""

    Toast:
        id: note
        visible: root.news != ""
        text: root.news
        title: "News"
        seconds: 0.0
        width: self.natural_width
        height: 3
        x: max(0, parent.width - self.width - 1)
        y: max(0, parent.height - 3)
```

`seconds: 0.0`은 선언한 토스트를 계속 남겨 둡니다. 저절로 사라지는 토스트는 트리에서 제거되므로, 다음번에 마크업이 보여 줄 것이 남지 않습니다.

## Python에서

<!-- shot: 44x8 -->
```python
from navkit.reactive import bind
from navml.widgets.toast import Toast


def example() -> Toast:
    toast = Toast("12 files copied", title="Copy", seconds=0.0)  # 0: stays up, for the picture
    toast.height = bind(lambda t: 3)            # bound: the root sizes what it holds unless told
    toast.width = bind(lambda t: t.natural_width)
    toast.x = bind(lambda t: max(0, t.parent.width - t.width - 1) if t.parent else 0)
    toast.y = bind(lambda t: max(0, t.parent.height - t.height) if t.parent else 0)
    return toast
```

토스트는 그것이 위에 표시될 위젯에, 보통 루트에 추가합니다: `app.root.add(toast)`. 높이와 너비는 대입하지 않고 바인딩합니다. 그렇지 않으면 루트의 레이아웃이 토스트를 화면만큼 크게 만듭니다. 크기가 바뀌어도 모서리에 머물게 하려면 `x`와 `y`도 바인딩하십시오. 토스트는 마운트된 때부터 `seconds`를 세며, 그 시간이 지나거나 클릭되면 스스로를 제거합니다. 쌓인 토스트들의 틈을 메우는 등 그 사실을 알고 싶다면 `gone`에 호출 가능한 객체를 주십시오.

```python
from navkit.reactive import bind
from navml.widgets.toast import Toast


def show(root, text):
    toast = Toast(text, title="Done")                # five seconds, then gone
    toast.height = bind(lambda t: 3)
    toast.width = bind(lambda t: t.natural_width)
    toast.x, toast.y = 1, 1
    toast.gone = lambda t: print("gone:", t.text)
    return root.add(toast)
```

`dismiss()`는 토스트를 즉시 치웁니다.

## 프로퍼티

| 프로퍼티 | 기본값 | 설명 |
|---|---|---|
| `text` | `""` | 한 줄로 된, 알리는 내용. |
| `title` | `""` | 창의 제목처럼 위쪽 변에 놓입니다. |
| `seconds` | `5.0` (`TOAST_SECONDS`) | 떠 있는 시간. `0.0` 이하면 클릭할 때까지입니다. float이므로 `seconds=0`은 거부됩니다. |
| `natural_width` | 계산된 값 | 원하는 너비: 양옆에 공백과 테두리를 더한 텍스트, 또는 제목이 들어갈 자리. |
| `gone` | `None` | 토스트가 사라진 뒤 그 토스트를 인수로 호출됩니다. |

높이는 3행입니다. 왼쪽 클릭으로 닫힙니다. 색은 스타일시트의 `Toast` 규칙에서 오며, Navigator의 테마에서는 툴팁의 색입니다.

## 참고 항목

- [라이브러리 레퍼런스의 `Toast`](../../../reference/navml/widgets/toast/toast.md#toast)
- 저절로 나타났다 사라지는 또 하나의 상자 [Tooltip](tooltip.md)
- 응답을 기다리는 메시지에는 [Dialog](dialog.md)
