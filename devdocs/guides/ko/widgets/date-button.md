<!-- source: 2d50aa797923 -->
# DateButton

날짜 줄 옆의 `▐↓▌`와 그것이 펼치는 `Calendar`입니다. 고르는 커서를 가진 Turbo Vision의 `TCalendarView`입니다. 단추는 `date_format`에 따라 줄을 읽고, 그 날짜(없으면 오늘)로 열리며, 고른 날짜를 같은 표기로 다시 씁니다. [DateField](date-field.md)는 캡션, 줄, 이 단추를 하나로 묶은 것입니다.

![달력이 펼쳐진 날짜 줄, 2026년 3월](../../en/widgets/shots/date-button.svg)

## 마크업에서

```nml
from navml.widgets.dialog.date_button import DateButton
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.masked_line import MaskedLine, mask_for

#: A date line and its calendar, laid out by hand.
StartDialog(Dialog):
    modal_width: 40
    modal_height: 8
    title: "Start"

    Label:
        x: 2
        y: 2
        width: 10
        text: "~S~tarts on"
        link: day

    MaskedLine:
        id: day
        x: 13
        y: 2
        width: 12
        mask: mask_for("%d-%m-%Y")

    DateButton:
        id: picker
        x: 25
        y: 2
        width: 3
        height: 1
        link: day
        date_format: "%d-%m-%Y"
```

`link`는 단추가 읽고 채우는 줄을 가리킵니다. 줄에서 Alt+Down을 누르면 단추를 클릭할 때처럼 달력이 펼쳐집니다.

## Python에서

<!-- shot: 44x22 -->
```python
from navml.widgets.dialog.date_button import DateButton
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.masked_line import MaskedLine, mask_for


def example() -> Dialog:
    dialog = Dialog(title="Start", modal_width=40, modal_height=8)
    day = MaskedLine(parent=dialog, x=13, y=2, width=12, mask=mask_for("%d-%m-%Y"), value="15-03-2026")
    Label(parent=dialog, x=2, y=2, width=10, text="~S~tarts on", link=day)
    DateButton(parent=dialog, x=25, y=2, width=3, height=1, link=day, date_format="%d-%m-%Y")
    return dialog
```

`button.open()`은 코드에서 달력을 펼칩니다. `Calendar`를 돌려주며, 줄이 날짜를 받을 수 없으면 `None`을 돌려줍니다.

## Calendar

달력은 한 달을 보여 줍니다. 맨 윗줄에는 두 화살표 사이에 월과 연도가, 그 아래에 요일 이름과 여섯 주가 있고, 그 밑에 커서 아래 날짜를 `date_format`으로 쓴 줄이 있습니다. 고르면 써지는 바로 그 값입니다. 주는 월요일에 시작합니다(`first_weekday`, 또는 모든 달력에 대해 `CalendarView.default_first_weekday`). 월이나 연도를 클릭하면 그 목록이 펼쳐집니다. `CalendarView`는 테두리 없는 같은 격자로, 독립된 창에 쓰입니다.

| `CalendarView` 프로퍼티 | 기본값 | 설명 |
|---|---|---|
| `day` | `2000-01-01` | 커서 아래 날짜입니다. 보여 주는 달은 그 날짜의 달입니다. |
| `first_weekday` | `0` | 첫 열의 요일입니다. 0은 월요일, 6은 일요일입니다. |
| `date_format` | `""` | 주 아래 줄이 날짜를 쓰는 방식입니다. 비어 있으면 그 줄이 없습니다. |
| `system` | `"gregorian"` | 격자가 쓰는 달력으로, `navml.calendars.SYSTEMS`의 키입니다. |
| `label` | `""` | 주 아래 줄이 날짜를 쓰는 데 쓰는 달력입니다. |
| `compact` | `False` | 그 달에 있는 주만 보여 주고, 날짜를 쓴 줄을 바로 그 밑에 둡니다. |

## 프로퍼티

| 프로퍼티 | 기본값 | 설명 |
|---|---|---|
| `link` | `None` | 단추가 읽고 채우는 줄입니다. |
| `date_format` | `"%d-%m-%Y"` | 줄이 날짜를 쓰는 방식으로, `strftime`의 지시자로 씁니다. |

## 키

줄 안에서:

| 키 | 동작 |
|---|---|
| Alt+Down | 달력을 펼칩니다 |
| Up, Down | 캐럿 아래 자리만큼 날짜를 바꿉니다 |

달력 안에서:

| 키 | 동작 |
|---|---|
| Left, Right, Up, Down | 하루, 한 주 |
| PgUp, PgDn | 한 달 |
| Ctrl+PgUp, Ctrl+PgDn | 한 해 |
| Home, End | 그 달의 첫날과 마지막 날 |
| T | 오늘 |
| M, Y | 월 또는 연도 목록을 펼칩니다 |
| Tab, Shift+Tab | 날짜, 월, 연도 사이를 오갑니다 |
| Enter, Space | 날짜를 고릅니다. 날짜가 줄에 들어갑니다 |
| Esc | 줄을 그대로 두고 닫습니다 |

날짜를 클릭하면 그 날짜를 고르고, 화살표를 클릭하거나 휠을 돌리면 달이 바뀝니다.

## 참고 항목

- [라이브러리 레퍼런스의 `DateButton`](../../../reference/navml/widgets/dialog/date_button/date_button.md#datebutton)
- [DateField](date-field.md), [TimeButton](time-button.md), [MaskedLine](masked-line.md), [HistoryList](history-list.md)
- [대화 상자와 컨트롤](../09-dialogs-and-controls.md)
