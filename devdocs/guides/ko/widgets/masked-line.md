<!-- source: 10fdcd9cbfc8 -->
# MaskedLine

숫자의 자리가 정해진 줄입니다: 날짜, 시각, 파일 모드. 구분자는 줄의 일부이며 덮어쓸 수 없습니다. 숫자만, 그것도 숫자 자리에만 들어갑니다. 바탕은 [InputLine](input-line.md)이므로 입력줄이 놓일 곳에 그대로 놓입니다.

![대화 상자 안의 마스크 줄 두 개: 날짜와 8진수 파일 모드](../../en/widgets/shots/masked-line.svg)

## 마크업에서

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.masked_line import MaskedLine

#: Set a file's date and mode.
StampDialog(Dialog):
    modal_width: 36
    modal_height: 11
    title: "Stamp"

    Label:
        x: 2
        y: 2
        width: 8
        text: "~D~ate"
        link: date

    MaskedLine:
        id: date
        x: 11
        y: 2
        width: 12
        mask: "99-99-9999"

    Label:
        x: 2
        y: 4
        width: 8
        text: "~M~ode"
        link: mode

    MaskedLine:
        id: mode
        x: 11
        y: 4
        width: 6
        mask: "9999"
        base: 8
```

`mask`는 모양입니다. `9`는 숫자 하나의 자리이고, `A`는 12시간제 시각의 `am`/`pm` 중 `a`나 `p`가 들어갈 자리이며, 그 밖의 것은 그대로 그려지고 건너뜁니다. 같은 모듈의 `mask_for("%d-%m-%Y")`는 `strftime` 형식에서 마스크를 만들어 냅니다.

## Python에서

<!-- shot: 42x13 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.masked_line import MaskedLine


def example() -> Dialog:
    dialog = Dialog(title="Stamp", modal_width=36, modal_height=11)
    date = MaskedLine(parent=dialog, x=11, y=2, width=12, mask="99-99-9999", value="31-12-1999")
    mode = MaskedLine(parent=dialog, x=11, y=4, width=6, mask="9999", base=8, value="0644")
    Label(parent=dialog, x=2, y=2, width=8, text="~D~ate", link=date)
    Label(parent=dialog, x=2, y=4, width=8, text="~M~ode", link=mode)
    return dialog
```

`value`는 구분자를 포함한 전체 텍스트입니다. 빈 줄은 숫자가 들어갈 때까지 비어 있으며, 그 뒤로는 빈 자리가 공백이 됩니다. 그러므로 날짜로 읽기 전에 `value`를 확인하십시오.

## 프로퍼티

| 프로퍼티 | 기본값 | 설명 |
|---|---|---|
| `mask` | `""` | 모양: `9`는 숫자 자리, `A`는 `am`/`pm` 자리, 그 밖은 리터럴. |
| `base` | `10` | 한 자리에 들어가는 숫자, `0`부터 `base - 1`까지. 파일 모드라면 8입니다. |
| `page_keys` | `True` | PgUp과 PgDn이 자리를 10씩 바꾸는지 여부. 끄면 바깥으로 넘어갑니다. |
| `value` | `""` | 텍스트. [InputLine](input-line.md)의 것과 같습니다. |

## 키

| 키 | 동작 |
|---|---|
| 숫자 | 캐럿 아래 자리를 덮어쓰고 캐럿이 다음 자리로 갑니다 |
| `a`, `p` | 캐럿이 어디 있든 `am`/`pm` 자리를 정합니다 |
| Left, Right, Home, End | 자리 사이를 이동합니다 |
| Up, Down | 캐럿 아래의 수를 그 자리의 값만큼 올리거나 내립니다. 자리올림과 순환을 합니다 |
| PgUp, PgDn | 그 열 배만큼 올리거나 내립니다 |
| Delete, Backspace | 캐럿 아래 자리를 비웁니다. Backspace는 그다음 한 자리 뒤로 갑니다 |
| Alt+Down | [DateField](date-field.md)나 [TimeField](time-field.md)에서 단추의 선택기를 펼칩니다 |

대화 상자 자신의 키를 빼면 그 밖의 키는 모두 거부되며, 문자와 붙여넣기도 마찬가지입니다.

## 참고 항목

- [라이브러리 레퍼런스의 `MaskedLine`](../../../reference/navml/widgets/dialog/masked_line/masked_line.md#maskedline)
- [MaskedField](masked-field.md), [DateField](date-field.md), [TimeField](time-field.md), [InputLine](input-line.md)
- [대화 상자와 컨트롤](../09-dialogs-and-controls.md)
