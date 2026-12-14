<!-- source: 2d50aa797923 -->
# DateButton

日付の行の横にある `▐↓▌` と、それがドロップダウンする `Calendar` です。選択用のカーソルを持つ Turbo Vision の `TCalendarView` です。ボタンは `date_format` に従って行を読み、その日 (なければ今日) で開き、選んだ日を同じ書式で行に書き戻します。[DateField](date-field.md) は、キャプション、行、このボタンを 1 つにまとめたものです。

![カレンダーをドロップダウンした日付の行。2026 年 3 月](../../en/widgets/shots/date-button.svg)

## マークアップで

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

`link` は、ボタンが読み取って書き込む行を指定します。行の中で Alt+Down を押すと、ボタンをクリックしたときと同じくカレンダーがドロップダウンします。

## Python で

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

`button.open()` はコードからカレンダーをドロップダウンします。`Calendar` を返し、行が日付を受け付けられない場合は `None` を返します。

## カレンダー

カレンダーは 1 か月を表示します: 最上行の 2 つの矢印の間に月と年、曜日名、6 週間、そしてその下にカーソル位置の日を `date_format` で書いたもの (選択すると書き込まれる内容) です。週は月曜日から始まります (`first_weekday`、またはすべてのカレンダーに対して `CalendarView.default_first_weekday`)。月または年をクリックすると、その一覧がドロップダウンします。`CalendarView` は枠のない同じ格子で、独立したウィンドウに使います。

| `CalendarView` のプロパティ | 既定値 | 内容 |
|---|---|---|
| `day` | `2000-01-01` | カーソル位置の日。表示される月はその日の月です。 |
| `first_weekday` | `0` | 最初の列の曜日: 0 が月曜日、6 が日曜日。 |
| `date_format` | `""` | 週の下の行で日をどう書くか。空ならその行はありません。 |
| `system` | `"gregorian"` | 格子の暦。`navml.calendars.SYSTEMS` のキーです。 |
| `label` | `""` | 週の下の行で日を書くのに使う暦。 |
| `compact` | `False` | その月にある週だけを表示し、日付の行をそのすぐ下に置きます。 |

## プロパティ

| プロパティ | 既定値 | 説明 |
|---|---|---|
| `link` | `None` | ボタンが読み取って書き込む行。 |
| `date_format` | `"%d-%m-%Y"` | 行での日付の書き方。`strftime` の指定子で書きます。 |

## キー

行の中で:

| キー | 動作 |
|---|---|
| Alt+Down | カレンダーをドロップダウンします |
| Up, Down | キャレットの位置の単位で日付を増減します |

カレンダーの中で:

| キー | 動作 |
|---|---|
| Left, Right, Up, Down | 1 日、1 週間 |
| PgUp, PgDn | 1 か月 |
| Ctrl+PgUp, Ctrl+PgDn | 1 年 |
| Home, End | 月の最初の日と最後の日 |
| T | 今日 |
| M, Y | 月または年の一覧をドロップダウンします |
| Tab, Shift+Tab | 日、月、年の間を移動します |
| Enter, Space | 日を選択します: 行に入ります |
| Esc | 行をそのままにして閉じます |

日をクリックするとその日を選び、矢印のクリックまたはホイールで月を送ります。

## 関連項目

- [ライブラリリファレンスの `DateButton`](../../../reference/navml/widgets/dialog/date_button/date_button.md#datebutton)
- [DateField](date-field.md)、[TimeButton](time-button.md)、[MaskedLine](masked-line.md)、[HistoryList](history-list.md)
- [ダイアログとコントロール](../09-dialogs-and-controls.md)
