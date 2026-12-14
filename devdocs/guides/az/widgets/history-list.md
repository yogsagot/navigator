<!-- source: 712ab3f62a2c -->
# HistoryList

Əvvəllər yazılmış sətirlərin siyahısı; onu daxiletmə sətrinin üzərinə yanındakı `▐↓▌` düyməsi açır: Turbo Vision-un
`THistory` və `THistoryWindow`-u. Siz düyməni, `History`-ni yerləşdirirsiniz; siyahı, `HistoryList`, onun açdığı
şeydir. Eyni `history_id`-ni adlandıran hər düymə bir siyahını paylaşır; bu siyahı seanslar arasında verilənlər
bazasında saxlanır.

![Tarixçəsi sətrin üzərinə açılmış "Find" dialoqu, kursor ikinci elementdə](../../en/widgets/shots/history-list.svg)

## Nişanlamada

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.history import History
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label

#: Ask what to look for, offering what was looked for before.
FindDialog(Dialog):
    modal_width: 44
    modal_height: 12
    title: "Find"

    Label:
        x: 2
        y: 2
        width: 20
        text: "~T~ext to find"
        link: text

    InputLine:
        id: text
        x: 3
        y: 3
        anchors:
            right: 6

    History:
        link: text
        history_id: "find"
        y: 3
        width: 3
        anchors:
            right: 3
```

Düymə öz sətrindən dərhal sonra gəlir və sətri `link` ilə adlandırır. [Field](field.md) başlıq, sətir və bu düymənin
bir yerdə olmasıdır: sahədə `history_id: "find"` kifayətdir.

## Python-da

<!-- shot: 48x14 -->
```python
from navml.history import HISTORY
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.history import History
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label


def example() -> Dialog:
    for earlier in ("TODO", "def render", "class Widget", "import asyncio"):
        HISTORY.add("find", earlier)          # newest first: "import asyncio" on top
    dialog = Dialog(title="Find", modal_width=44, modal_height=12)
    text = InputLine(parent=dialog, x=3, y=3, width=35, value="on_key")
    Label(parent=dialog, x=2, y=2, width=20, text="~T~ext to find", link=text)
    History(parent=dialog, x=38, y=3, width=3, link=text, history_id="find")
    return dialog
```

`HISTORY` hər düymənin istifadə etdiyi anbardır: `add(id, text)` sətri ən yuxarıya qoyur (siyahı iyirmisini saxlayır,
ən yenisi birinci), `entries(id)` birini geri oxuyur, `remove` və `clear` unudur. Şəkildəki siyahını `History.open()`
açıb, sətirdə Down-un etdiyi kimi. O, əvvəlcə sətrin öz `on_key`-ini yazıb, ona görə də siyahı ikinci elementdə,
əvvəlki elementdə açılır.

Yazılanı yadda saxlamaq üçün başqa heç nə etmək lazım deyil: dialoqu qəbul etmək tarixçəsi olan hər sətri yazır,
onu ləğv etmək isə heç nə yazmır. Bunu özünüz etmək üçün `button.record()`-u çağırın.

### Əvəzində sabit siyahı

`choices` verilmiş düymə tarixçə əvəzinə onları açır: proqramın verdiyi siyahı, məsələn, faylın verilə biləcəyi
istifadəçilər. O, heç nə yazmır, sətrin artıq saxladığı elementdə açılır və yazmaq onda axtarış edir.

```python
from navml.widgets.dialog.history import History
from navml.widgets.dialog.input_line import InputLine

owner = InputLine(x=3, y=3, width=20, value="root")
users = History(x=23, y=3, width=3, link=owner, choices=["root", "daemon", "www-data", "nobody"])
```

## Xassələr

`History`, düymə:

| Xassə | Standart | Nədir |
|---|---|---|
| `link` | `None` | Mətnini yadda saxladığı və əvəz etdiyi [InputLine](input-line.md). |
| `history_id` | `""` | Hansı siyahı; eyni id-ni adlandıran hər düymə onu paylaşır. |
| `choices` | `[]` | Boş olmadıqda tarixçə əvəzinə açılan sabit siyahı. |

`store` onun oxuduğu `HistoryStore`-dur; proqram başqasını vermirsə, `HISTORY`. Onun açdığı `HistoryList`
sətirdən hər tərəfdə bir sütun enli və səkkiz sətir hündürlüyündə [ListViewer](list-viewer.md)-dır, dialoqa
sığdırılır.

## Hadisələr və düymələr

| Düymə | Nə edir |
|---|---|
| Sətirdə Down və ya `▐↓▌` üzərində klik | Sətri yazır və siyahını açır |
| Enter, cüt klik | Elementi bütövlükdə seçilmiş halda sətrə qoyur, beləliklə yazmaq onu əvəz edir |
| Esc | Siyahını bağlayır; sətir olduğu kimi qalır |
| Del | Kursorun altındakı elementi unudur (yalnız tarixçədə) |
| Yazmaq | `choices` siyahısında axtarır: belə başlayan ilk element |

## Həmçinin baxın

- [`History` və `HistoryList` kitabxana arayışında](../../../reference/navml/widgets/dialog/history/history.md#history)
- [Field](field.md), [InputLine](input-line.md), [ListViewer](list-viewer.md)
- [Verilənlər bazası](../12-database.md)
