<!-- source: 312ba75240ee -->
# Cluster

[확인란](check-boxes.md) 열과 [라디오 단추](radio-buttons.md) 열이 공통으로 가진 부분, Turbo Vision의 `TCluster`입니다. 항목을 직접 그리는 [Control](control.md)로, 각 항목은 앞에 표시가 붙은 캡션이며, 화살표로 항목 사이를 움직이고 모든 항목의 글자에 응답합니다. 자기만의 규칙이 있는 선택이 필요하면 하위 클래스를 만드십시오. 항목의 표시가 무엇을 보여 주는지와 Space가 항목에 무엇을 하는지가 하위 클래스 사이의 차이 전부입니다.

![토핑 다섯 개 중 두 개를 고를 수 있는 대화 상자. 두 개를 고르면 나머지는 회색으로 바뀝니다](../../en/widgets/shots/cluster.svg)

## 마크업에서

Python으로 작성한 하위 클래스도 라이브러리의 클러스터처럼 마크업에 놓이며, `items`도 그것들과 같은 방식으로 번역됩니다.

```nml
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog

#: Two of five, the cluster on this page's Python half standing in as CheckBoxes.
Toppings(Dialog):
    modal_width: 34
    modal_height: 12
    title: "Pizza"
    buttons: "ok"

    CheckBoxes:
        id: picks
        x: 3
        y: 2
        width: 28
        height: 5
        items: ["~C~heese", "~H~am", "~M~ushrooms", "~O~lives", "~P~ineapple"]
        value: 0b00101
```

자신의 클래스가 독립된 모듈에 들어가면 그 자리에 임포트하십시오(`from myapp.picks import Picks`).

## Python에서

<!-- shot: 40x14 -->
```python
from navkit.reactive import reactive
from navml.widgets.dialog.cluster import Cluster
from navml.widgets.dialog.dialog import Dialog


class Picks(Cluster):
    """Check boxes that allow at most `limit` ticks: the rest grey out once that many are."""

    limit: int = reactive(2)

    def chosen(self, index: int) -> bool:
        return bool(self.value >> index & 1)

    def count(self) -> int:
        return bin(self.value).count("1")

    def item_enabled(self, index: int) -> bool:
        return super().item_enabled(index) and (self.chosen(index) or self.count() < self.limit)

    def toggle(self, index: int) -> None:
        self.value ^= 1 << index


def example() -> Dialog:
    dialog = Dialog(title="Pizza", buttons="ok", modal_width=34, modal_height=12)
    Picks(parent=dialog, x=3, y=2, width=28, height=5, limit=2, value=0b00101,
          items=["~C~heese", "~H~am", "~M~ushrooms", "~O~lives", "~P~ineapple"])
    return dialog
```

나머지는 기반 클래스가 합니다. 화살표는 회색 항목을 건너뛰고, 클릭이나 글자는 그런 항목을 고르지 않으며, 표시는 애플리케이션의 모양(`[X]`, `(•)` 또는 상자)에서 옵니다. 항목보다 높이가 낮은 클러스터는 두 번째 열로 이어집니다.

타입 선택자는 클래스 이름으로 계층 전체에 걸쳐 일치하므로, `Cluster::item:disabled`가 이미 고를 수 없는 항목을 회색으로 만듭니다. 색은 이 클래스가 직접 주어야 하며, 여기서는 대화 상자의 클러스터 색을 씁니다.

```nss
Picks                   { fg: $dialog-cluster-normal-fg; bg: $dialog-cluster-normal-bg }
Picks::item:selected    { fg: $dialog-cluster-selected-fg; bg: $dialog-cluster-selected-bg }
Picks::shortcut         { fg: $dialog-cluster-shortcut-fg }
```

대신 `CheckBoxes`의 하위 클래스를 만들면 그 모양도 함께 물려받습니다.

## 하위 클래스가 오버라이드하는 것

| 메서드 | 기반 클래스의 답 | 결정하는 것 |
|---|---|---|
| `chosen(index)` | `False` | 항목이 켜져 있는지 여부입니다. |
| `toggle(index)` | 아무것도 하지 않음 | Space, 클릭 또는 항목의 글자가 하는 일입니다. |
| `mark_index(index)` | 골랐으면 `1`, 아니면 `0` | 다섯 가지 표시 `[ ]`, `[X]`, `[?]`, `( )`, `(•)` 중 무엇을 보여 주는지입니다. |
| `mark_states(index)` | `{"checked": chosen}` | `::mark` 파트의 스타일을 정하는 상태입니다. |
| `item_enabled(index)` | `enable_mask`의 해당 비트 | 고를 수 있는지 여부입니다. |

## 프로퍼티

| 프로퍼티 | 기본값 | 설명 |
|---|---|---|
| `items` | `[]` | 캡션들입니다. 각각 `~letter~`를 가질 수 있습니다. |
| `value` | `0` | 고른 것입니다. 그 의미는 하위 클래스가 정합니다(항목마다 비트 하나, 또는 인덱스). |
| `sel` | `0` | 키보드가 있는 항목입니다. 이것을 움직이는 것은 고르는 것이 아닙니다. |
| `enable_mask` | `-1` | 항목마다 비트 하나입니다. 비트가 꺼지면 항목이 회색이 됩니다. |
| `tooltips` | `[]` | 항목마다 하나씩, `items`와 나란히 있습니다. `""`이면 클러스터의 `tooltip`을 씁니다. |
| `look` (스타일) | `auto` | 표시 모양입니다. `auto`는 애플리케이션을 따르고, 이름으로 세트를 고를 수도 있습니다. |

파트는 `::item`, `::mark`, `::shortcut`이며, `:selected`(포커스가 있을 때 키보드가 있는 항목)와 `:disabled`가 있습니다. 키는 Up/Down이 이동, Left/Right가 열 이동, Home/End, Space가 토글입니다.

## 참고 항목

- [라이브러리 레퍼런스의 `Cluster`](../../../reference/navml/widgets/dialog/cluster/cluster.md#cluster)
- 라이브러리의 두 가지인 [CheckBoxes](check-boxes.md)와 [RadioButtons](radio-buttons.md)
- 기반 클래스인 [Control](control.md)
