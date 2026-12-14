<!-- source: 3ba862d1356b -->
# HexLine

다른 줄의 텍스트를 16진수 쌍의 바이트로 보여 주고 16진수로 편집하는 것입니다. DOS Navigator의 `THexLine`으로, 뷰어의 *찾기* 상자에서 *찾을 문자열* 아래에 놓입니다. `link`가 가리키는 [InputLine](input-line.md)의 텍스트를 보여 주고 편집하며, 어느 쪽에 입력해도 둘 다 바뀝니다.

![텍스트 줄과 그 아래에 같은 텍스트를 16진수 바이트로 보여 주는 대화 상자](../../en/widgets/shots/hex-line.svg)

## 마크업에서

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.hex_line import HexLine
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label

#: Search for text or bytes.
SearchDialog(Dialog):
    modal_width: 48
    modal_height: 11
    title: "Find"

    Label:
        x: 2
        y: 2
        width: 6
        text: "~T~ext"
        link: text

    InputLine:
        id: text
        x: 9
        y: 2
        anchors:
            right: 2

    Label:
        x: 2
        y: 4
        width: 6
        text: "~H~ex"
        link: bytes

    HexLine:
        id: bytes
        x: 9
        y: 4
        height: 1
        anchors:
            right: 2
        link: text
```

## Python에서

<!-- shot: 54x13 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.hex_line import HexLine
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label


def example() -> Dialog:
    dialog = Dialog(title="Find", modal_width=48, modal_height=11)
    text = InputLine(parent=dialog, x=9, y=2, width=37, value="Navigator")
    hexes = HexLine(parent=dialog, x=9, y=4, width=37, height=1, link=text)
    Label(parent=dialog, x=2, y=2, width=6, text="~T~ext", link=text)
    Label(parent=dialog, x=2, y=4, width=6, text="~H~ex", link=hexes)
    return dialog
```

`data`가 바이트를 가집니다. 바이트는 `encoding`으로 나타낸 텍스트이지만, 16진수 편집으로 그 인코딩의 텍스트가 아닌 바이트(UTF-8에서 `FF`)를 만들 수 있습니다. `data`는 그것을 그대로 가지고, 텍스트 줄은 디코딩되지 않는 부분을 `U+FFFD`로 보여 줍니다. 원하는 것이 바이트라면 텍스트가 아니라 `data`를 읽으십시오.

## 프로퍼티

| 프로퍼티 | 기본값 | 설명 |
|---|---|---|
| `link` | `None` | 이 줄이 텍스트를 보여 주는 `InputLine`입니다. 마크업에서는 같은 문서의 `id`입니다. |
| `encoding` | `"utf-8"` | 텍스트를 바이트로 나타내는 인코딩입니다. |
| `data` | `b""` | 바이트로, 편집할 때마다 통째로 바뀝니다. |
| `cursor` | `0` | 커서가 있는 바이트입니다. |
| `low` | `False` | 커서가 바이트의 하위 니블에 있는지 여부입니다. |

## 키

| 키 | 동작 |
|---|---|
| `0`-`9`, `A`-`F` | 상위 니블, 다음에 하위 니블을 설정하고 다음으로 넘어갑니다. 끝을 넘으면 먼저 `00` 바이트를 추가합니다 |
| Left, Right | 니블 하나만큼 움직입니다 |
| Backspace | 앞의 바이트를 지웁니다(하위 니블에 있으면 커서 아래 바이트) |
| Delete | 커서 아래 바이트를 지웁니다 |
| Up | Shift+Tab처럼 이전 컨트롤로 갑니다 |

그 밖의 인쇄 가능한 키는 무시됩니다. Tab, Enter, Esc는 대화 상자의 것입니다. 두 커서는 서로를 따라가며, 줄은 미러링된 화면에서도 왼쪽에서 오른쪽으로 유지됩니다.

## 참고 항목

- [라이브러리 레퍼런스의 `HexLine`](../../../reference/navml/widgets/dialog/hex_line/hex_line.md#hexline)
- [InputLine](input-line.md), [MaskedLine](masked-line.md)
- [대화 상자와 컨트롤](../09-dialogs-and-controls.md)
