<!-- source: 3fe14bd186e9 -->
# TabView

Табуудын мөрийн ард байрлах хуудсууд, нэг удаад нэг хуудас харагдана: хэд хэдэн бүлэг тохиргоо агуулдаг харилцах
цонх. Хүүхэд бүр нь хуудас бөгөөд түүний таб нь хуудасны `title`-ээр нэрлэгдэнэ. `TabPage` бол үүнээс өөр юу ч биш
хуудас: удирдлагын элементүүд нь харилцах цонхны id-г хадгалдаг, гарчигтай сав.

![Гурван табтай харилцах цонх, General хуудас нь харагдаж байна](../../en/widgets/shots/tab-view.svg)

## Тэмдэглэгээнд

```nml
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.field import Field
from navml.widgets.dialog.tab_page import TabPage
from navml.widgets.dialog.tab_view import TabView

#: Options, a page to a group.
OptionsDialog(Dialog):
    modal_width: 50
    modal_height: 13
    title: "Options"

    TabView:
        id: tabs
        y: 1
        height: 8
        anchors:
            left: 0
            right: 0
        tooltips: ["How it starts", "What it shows", "Where files go"]

        TabPage:
            id: general
            title: "General"

            CheckBoxes:
                id: startup
                x: 2
                y: 2
                height: 2
                anchors:
                    right: 2
                items: ["~R~estore the desktop", "~S~how the clock"]

        TabPage:
            id: display
            title: "Display"

        TabPage:
            id: paths
            title: "Paths"

            Field:
                id: temp
                x: 2
                y: 2
                anchors:
                    right: 2
                label_text: "~T~emporary"
                label_width: 11
```

Хуудасны эхний мөр нь табуудын суурь шугам: харилцах цонхны эхний мөр нь хүрээ байдаг шиг удирдлагын элементүүдээ
`y: 1` буюу түүнээс доош байрлуулна уу. Аль хуудсан дээр байгаагаас үл хамааран id бүр харилцах цонхных
(`dialog.temp.value`).

## Python-д

<!-- shot: 56x16 -->
```python
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.tab_page import TabPage
from navml.widgets.dialog.tab_view import TabView


def example() -> Dialog:
    dialog = Dialog(title="Options", modal_width=50, modal_height=13)
    tabs = TabView(parent=dialog, x=0, y=1, width=50, height=8)
    general = TabPage(parent=tabs, title="General")
    CheckBoxes(parent=general, x=2, y=2, width=44, height=2,
               items=["~R~estore the desktop", "~S~how the clock"], value=0b10)
    TabPage(parent=tabs, title="Display")
    TabPage(parent=tabs, title="Paths")
    return dialog
```

Ямар ч виджет хуудас байж болно: `title` шинж чанартай өөрийн компонент `TabPage`-тэй адил ажиллана. Хуудсыг
`current`-д утга оноох замаар биш, `tabs.select(index)`-ээр солино уу: `select` нь бусдыг нууж, гарыг мөн
шилжүүлдэг.

## Шинж чанарууд

| Шинж чанар | Анхдагч утга | Юу вэ |
|---|---|---|
| `current` | `0` | Харагдаж буй хуудасны индекс. `select()`-ээр өөрчилнө. |
| `side` | `"top"` | `top`: хуудасны дээр хайрцагтай табууд; `left`: хажууд нь табуудын багана; `simple`: шугамын дээр энгийн бичвэрүүд. |
| `tooltips` | `[]` | Таб бүрийн зөвлөмж, хуудсуудтай ижил дарааллаар. |
| `joins_frame` | `False` | Зурвасын үзүүрүүд эцгийнхээ хүрээн дээр байрлаж, түүнтэй T хэлбэрийн уулзвараар нийлэх эсэх. |
| `TabPage.title` | `""` | Хуудасны таб дээрх бичвэр. |

Загварын шинж чанарууд: табууд ба суурь шугамд `border` (`single`); хэсгүүд нь `::tab`, `::selected`, `::arrow` ба
`::current`.

| Метод | Юу хийдэг |
|---|---|
| `select(index)` | Зөвхөн *index* хуудсыг харуулж, гарыг түүнд өгөх |
| `pages` | Хуудсууд, табын дарааллаар |
| `page_of(widget)` | Виджетийн байгаа хуудас |

## Товчнууд

| Товч | Юу хийдэг |
|---|---|
| Ctrl+PgDn, Ctrl+PgUp | Хуудасны хаанаас ч дараагийн эсвэл өмнөх хуудас (мөн Ctrl+Tab, Ctrl+Shift+Tab) |
| PgDn, PgUp | Мөн адил, гарыг барьж буй удирдлагын элемент тэдгээрийг авахгүй бол |
| Left, Right, Home, End | Гар зурвас дээр байхад: өөр таб |
| Tab | Зурваснаас хуудас руу, гар хамгийн сүүлд байсан газар руу |

Зурвас нь харилцах цонхны Tab дараалалд товчнуудын дараа, хамгийн сүүлд ирнэ. Таб дээр дарахад тэр сонгогдоно;
багтахгүй табууд `←` ба `→`-ийн хооронд гүйлгэгдэнэ.

## Мөн үзнэ үү

- [Сангийн лавлах дахь `TabView`](../../../reference/navml/widgets/dialog/tab_view/tab_view.md#tabview)
- [Сангийн лавлах дахь `TabPage`](../../../reference/navml/widgets/dialog/tab_page/tab_page.md#tabpage)
- [TabStrip](tab-strip.md), [Dialog](dialog.md), [StackLayout](stack-layout.md)
