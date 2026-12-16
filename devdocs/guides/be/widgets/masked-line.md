<!-- source: 10fdcd9cbfc8 -->
# MaskedLine

Радок, лічбы якога маюць фіксаваныя месцы: дата, час, рэжым доступу файла. Раздзяляльнікі — частка радка, і па-над імі нельга пісаць; уводзіцца толькі лічба і толькі на месца для лічбы. Пад ім — [InputLine](input-line.md), так што ён стаіць там, дзе стаяў бы радок уводу.

![Два радкі з маскай у дыялогу: дата і васьмярковы рэжым доступу файла](../../en/widgets/shots/masked-line.svg)

## У разметцы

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

`mask` — гэта форма: `9` — месца для лічбы, `A` — месца для `a` або `p` з `am`/`pm` 12-гадзіннага часу, а ўсё астатняе малюецца як ёсць і прапускаецца. `mask_for("%d-%m-%Y")` (у тым жа модулі) выводзіць маску з фармату `strftime`.

## У Python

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

`value` — увесь тэкст, разам з раздзяляльнікамі. Пусты радок застаецца пустым, пакуль не ўведзена лічба; пасля гэтага незапоўненае месца — прабел, таму праверце `value`, перш чым чытаць яго як дату.

## Уласцівасці

| Уласцівасць | Па змаўчанні | Што гэта |
|---|---|---|
| `mask` | `""` | Форма: `9` — месца лічбы, `A` — месца `am`/`pm`, усё астатняе — літарал. |
| `base` | `10` | Якія лічбы прымае месца, ад `0` да `base - 1`; восем для рэжыму доступу файла. |
| `page_keys` | `True` | Ці мяняюць PgUp і PgDn месца на дзесяць; калі выключана, яны перадаюцца вонкі. |
| `value` | `""` | Тэкст, як у [InputLine](input-line.md). |

## Клавішы

| Клавіша | Што яна робіць |
|---|---|
| Лічба | Перапісвае месца пад тэкставым курсорам; курсор пераходзіць да наступнага |
| `a`, `p` | Задае месца `am`/`pm`, дзе б ні быў тэкставы курсор |
| Left, Right, Home, End | Перамяшчаюць паміж месцамі |
| Up, Down | Мяняюць лік пад тэкставым курсорам на вагу месца, з пераносам і пераходам па крузе |
| PgUp, PgDn | Мяняюць на ўдзесяцера больш |
| Delete, Backspace | Ачышчаюць месца пад тэкставым курсорам; Backspace пасля гэтага адступае назад |
| Alt+Down | Разгортвае выбар сваёй кнопкі ў [DateField](date-field.md) або [TimeField](time-field.md) |

Кожная іншая клавіша адхіляецца, у тым ліку літары і ўстаўкі, акрамя клавіш самога дыялогу.

## Глядзіце таксама

- [`MaskedLine` у даведніку па бібліятэцы](../../../reference/navml/widgets/dialog/masked_line/masked_line.md#maskedline)
- [MaskedField](masked-field.md), [DateField](date-field.md), [TimeField](time-field.md), [InputLine](input-line.md)
- [Дыялогі і элементы кіравання](../09-dialogs-and-controls.md)
