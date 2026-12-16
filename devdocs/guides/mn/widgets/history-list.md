<!-- source: 712ab3f62a2c -->
# HistoryList

Өмнө бичсэн мөрүүдийн жагсаалт, оруулах мөрийн хажуудах `▐↓▌` товчоор түүний дээр унжуулдаг: Turbo Vision-ий `THistory` ба `THistoryWindow`. Та товчийг буюу `History`-г байрлуулна; жагсаалт буюу `HistoryList` нь түүний нээдэг зүйл. Ижил `history_id` нэрлэсэн товч бүр нэг жагсаалтыг хуваалцдаг бөгөөд энэ нь сешнүүдийн хооронд өгөгдлийн санд хадгалагдана.

![Мөрийн дээр түүхээ унжуулсан, заагч нь хоёр дахь бичлэг дээр байгаа "Find" харилцах цонх](../../en/widgets/shots/history-list.svg)

## Тэмдэглэгээнд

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

Товч мөрийнхөө шууд дараа орж, мөрийг `link`-ээр нэрлэнэ. [Field](field.md) бол бичвэр, мөр ба энэ товч нэг дор: талбар дээр `history_id: "find"` гэхэд л хангалттай.

## Python-д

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

`HISTORY` бол бүх товчны ашигладаг сан: `add(id, text)` мөрийг дээр нь тавина (жагсаалт хорийг хадгалж, хамгийн шинэ нь эхэнд), `entries(id)` нэгийг буцааж уншина, `remove` ба `clear` мартана. Зурган дээрх жагсаалтыг `History.open()` унжуулсан бөгөөд мөрөнд Down дарахад мөн адил болно. Тэр эхлээд мөрийн өөрийн `on_key`-г бүртгэсэн тул жагсаалт хоёр дахь бичлэг буюу түүний өмнөх дээр нээгдэнэ.

Бичсэнийг санахын тулд өөр юу ч хийх шаардлагагүй: харилцах цонхыг зөвшөөрөхөд түүхтэй мөр бүр бүртгэгдэж, цуцлахад юу ч бүртгэгдэхгүй. Өөрөө хийхийн тулд `button.record()`-г дуудна уу.

### Оронд нь тогтмол жагсаалт

`choices` өгсөн товч түүхийн оронд тэдгээрийг унжуулна: програмын дамжуулдаг жагсаалт, жишээ нь файлыг өгч болох хэрэглэгчид. Энэ нь юу ч бүртгэхгүй, мөрөнд аль хэдийн байгаа бичлэг дээр нээгдэж, бичихэд түүн дотор хайна.

```python
from navml.widgets.dialog.history import History
from navml.widgets.dialog.input_line import InputLine

owner = InputLine(x=3, y=3, width=20, value="root")
users = History(x=23, y=3, width=3, link=owner, choices=["root", "daemon", "www-data", "nobody"])
```

## Шинж чанарууд

`History`, товч:

| Шинж чанар | Анхдагч утга | Юу вэ |
|---|---|---|
| `link` | `None` | Текстийг нь санаж, сольдог [InputLine](input-line.md). |
| `history_id` | `""` | Аль жагсаалт; ижил id нэрлэсэн товч бүр түүнийг хуваалцана. |
| `choices` | `[]` | Хоосон биш бол түүхийн оронд унжуулах тогтмол жагсаалт. |

`store` бол түүний уншдаг `HistoryStore`; програм өөрийг дамжуулаагүй бол `HISTORY`. Түүний унжуулдаг `HistoryList` нь мөрөөс тал бүрдээ нэг баганаар өргөн, найман мөр өндөр, харилцах цонхоор хязгаарлагдсан [ListViewer](list-viewer.md) юм.

## Үйл явдал ба товчнууд

| Товч | Юу хийдэг |
|---|---|
| Мөрөнд Down, эсвэл `▐↓▌` дээр дарах | Мөрийг бүртгэж, жагсаалтыг унжуулна |
| Enter, давхар дарах | Бичлэгийг мөрөнд бүхлээр нь сонгосон байдлаар тавина, тиймээс бичихэд түүнийг солино |
| Esc | Жагсаалтыг хаана; мөр байсан хэвээрээ үлдэнэ |
| Del | Заагчийн доорх бичлэгийг мартана (зөвхөн түүх) |
| Бичих | `choices` жагсаалтад хайна: ингэж эхэлдэг эхний бичлэг |

## Мөн үзнэ үү

- [Сангийн лавлах дахь `History` ба `HistoryList`](../../../reference/navml/widgets/dialog/history/history.md#history)
- [Field](field.md), [InputLine](input-line.md), [ListViewer](list-viewer.md)
- [Өгөгдлийн сан](../12-database.md)
