<!-- source: ca0c83f4b971 -->
# StaticText

줄바꿈되며 키보드를 받지 않는 텍스트 블록으로, Turbo Vision의 `TStaticText`입니다. 대화 상자 자체의 문장이 여기에 들어갑니다. 컨트롤에 속하며 그 컨트롤에 포커스를 주는 캡션이라면 대신 [Label](label.md)을 씁니다.

![대화 상자 안의 정적 텍스트: 줄바꿈된 문단과 가운데 정렬된 줄](../../en/widgets/shots/static-text.svg)

## 마크업에서

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText

#: Say what the program is.
AboutDialog(Dialog):
    modal_width: 46
    modal_height: 12
    title: "About"
    buttons: "ok"

    StaticText:
        x: 2
        y: 2
        height: 3
        anchors:
            right: 2
        wrap: True
        text: "A two-panel file manager for POSIX terminals, in the manner of DOS Navigator."

    StaticText:
        x: 2
        y: 6
        anchors:
            right: 2
        align: "center"
        links: True
        text: "https://github.com/yogsagot/navigator"
```

`StaticText`는 따로 말하지 않으면 높이가 한 행입니다. 줄바꿈할 텍스트에는 `height`를 주십시오.

## Python에서

<!-- shot: 52x14 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText


def example() -> Dialog:
    dialog = Dialog(title="About", buttons="ok", modal_width=46, modal_height=12)
    StaticText(parent=dialog, x=2, y=2, width=42, height=3, wrap=True,
               text="A two-panel file manager for POSIX terminals, in the manner of DOS Navigator.")
    StaticText(parent=dialog, x=2, y=6, width=42, align="center", links=True,
               text="https://github.com/yogsagot/navigator")
    return dialog
```

표시하는 내용은 `text`에 대입해서 바꾸며, 그러면 다시 그려집니다.

## 프로퍼티

| 프로퍼티 | 기본값 | 설명 |
|---|---|---|
| `text` | `""` | 텍스트. 줄바꿈 문자와, 바로 가기 색으로 그려지는 `~A~` 부분 하나를 담을 수 있습니다. |
| `align` | `"left"` | `left`, `center`, `right`. 줄마다 따로 적용됩니다. |
| `wrap` | `False` | 위젯보다 긴 줄을 다음 줄로 넘깁니다. 끄면 줄이 잘립니다. |
| `links` | `False` | 텍스트 안의 `http://`나 `https://` 주소를 터미널이 열 수 있는 하이퍼링크로 씁니다. |

## 참고 항목

- [라이브러리 레퍼런스의 `StaticText`](../../../reference/navml/widgets/dialog/static_text/static_text.md#statictext)
- [Label](label.md), [Button](button.md)
- [대화 상자와 컨트롤](../09-dialogs-and-controls.md)
