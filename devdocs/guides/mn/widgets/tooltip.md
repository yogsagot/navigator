<!-- source: 9c2100ae9b4a -->
# Tooltip

Виджетийн `tooltip` харагддаг хайрцаг: хулгана зөвлөмжтэй виджет дээр тогтоход navkit хулганы заагчийн хажууд нэгийг гаргаж, дараагийн оролтоор авч хаяна. Shift+F11 нь гар байгаа газрын зөвлөмжийг харуулна: заагчийн тогтсоныг мэдээлдэггүй терминалд болон хулгана руу гараа сунгадаггүй хэрэглэгчид зориулсан. Та текстийг өгнө; хайрцгийг програм хийнэ.

![Хоёр дахь сонгох нүд нь фокустай харилцах цонх, доор нь түүний зөвлөмж харагдаж байна](../../en/widgets/shots/tooltip.svg)

## Тэмдэглэгээнд

`tooltip` бол виджет бүрийн шинж чанар тул виджетийг хаана ч зарласан нэг мөр болно:

```nml
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog

#: Copy's options, each explained by a tooltip.
CopyOptions(Dialog):
    modal_width: 40
    modal_height: 9
    title: "Copy"
    buttons: "ok"

    CheckBoxes:
        x: 3
        y: 2
        width: 34
        height: 2
        items: ["~K~eep dates", "Copy ~a~ccess rights"]
        tooltips: ["The copy gets the original's times", "Owner, group and mode as the original's"]
        tooltip: "How the copies are made"
```

Кластер элемент бүрт нэг зөвлөмж авна (`tooltips`); зөвлөмжгүй элемент кластерын өөрийн `tooltip`-ийг харуулна. Зөвлөмжгүй виджет зөвлөмжтэй хамгийн ойрын өвөг нь юу хэлж байгааг харуулна.

## Python-д

<!-- shot: 60x11 -->
```python
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog


def example() -> Dialog:
    dialog = Dialog(title="Copy", buttons="ok", modal_width=40, modal_height=9)
    options = CheckBoxes(parent=dialog, x=3, y=2, width=34, height=2,
                         items=["~K~eep dates", "Copy ~a~ccess rights"])
    options.tooltips = ["The copy gets the original's times", "Owner, group and mode as the original's"]
    options.tooltip = "How the copies are made"
    return dialog
```

Зураг нь хоёр дахь сонгох нүд дээр Shift+F11 дарсан байдал: `app.show_focus_tooltip()` кодоос мөн адил үйлдэл хийнэ. Хэд хэдэн зүйл зурдаг виджет `tooltip_at(x, y)`-ийг дахин тодорхойлж байрлалаар хариулах бөгөөд тэдгээрийн дунд гар хаана байгааг `tooltip_anchor()`-оор хэлнэ:

```python
from navkit.widget import Widget


class Ruler(Widget):
    def tooltip_at(self, x: int, y: int) -> str:
        return f"Column {x + 1}"

    def tooltip_anchor(self) -> tuple[int, int]:
        return (0, 0)
```

## Зөвлөмж доторх товчнууд

Энгийн мөр (string) тилд тэмдэгтүүдтэйгээ хамт байгаагаараа харагдана, тиймээс замыг хэзээ ч escape хийх шаардлагагүй. Зөвлөмжийн `key` өнгөөр товчийг ялгаж харуулахын тулд текстийг `with_keys`-ээр бүтээнэ, энэ нь түүнийг `Markup` болгоно:

```python
from navkit.tooltip import lines, plain, with_keys

text = with_keys("Close the window", "Ctrl-F4")
assert plain(text) == "Close the window (Ctrl-F4)"
both = lines(text, "Nothing to close")      # a line each
assert plain(both) == "Close the window (Ctrl-F4)\nNothing to close"
```

## Шинж чанарууд

| Аль ч виджет дээр | Юу вэ |
|---|---|
| `tooltip` | Хулгана түүн дээр тогтоход харагдах зүйл; байхгүй бол `""`. |
| `tooltip_passes` | Өөрийн зөвлөмжгүй үед өвгүүддээ хариулахыг зөвшөөрөх эсэх. Жагсаалтын гүйлгэх мөр дээр `False`. |
| `tooltip_at(x, y)` | Өөрийн координат дахь цэг дээрх зөвлөмж: дахин тодорхойлоогүй бол `tooltip`. |
| `tooltip_anchor()` | Shift+F11-д зориулж, гар түүний аль хэсэгт байгаа: курсор, эс бөгөөс булан. |

| Програм дээр | Юу вэ |
|---|---|
| `tooltip_delay` | Хайрцаг гарахаас өмнө хулганы заагч тогтох миллисекунд. |
| `show_focus_tooltip()` | Гарын зөвлөмжийг одоо харуулна; байхгүй бол `False`. |

`Tooltip` виджет өөрөө `text` (`\n` тутамд нэг мөр) ба хулганы заагчийн нүд болох `anchor`-той. Тэр зангуу нүднээс нэг нүд доош, баруун тийш, эсвэл ирмэгээс давах бол зүүн тийш эсвэл дээш байрлаж, дэлгэцээс өргөн мөрүүдийг шилжүүлнэ. Түүний `::key` хэсэг `Markup`-д нэрлэсэн товчнуудыг будна.

## Мөн үзнэ үү

- [Сангийн лавлах дахь `Tooltip`](../../../reference/navkit/tooltip.md#tooltip)
- [Toast](toast.md), өөрөө алга болдог хайрцаг
- [Widget](widget.md), `tooltip` зарлагдсан газар
