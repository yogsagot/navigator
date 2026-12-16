<!-- source: f217fd9d443a -->
# WindowStrip

[Desktop](desktop.md)-ийн цонхнууд нэг мөрөнд, дугаараараа, хамгийн дээд нь тэмдэглэгдсэн; аль нэг дээр дарахад тэр цонх урагш гарч, хулганы дугуй тэдгээрээр дамжин алхана. Navigator үүнийг цэсний мөрийнхөө баруун төгсгөлд тавьдаг. Цонх хоёроос цөөн байхад юу ч зурдаггүй, учир нь ганц цонх хэзээ ч нүднээс далд болдоггүй.

![Гурван цонхны дээрх цэсний мөр, баруун төгсгөлдөө цонхны зурвастай](../../en/widgets/shots/window-strip.svg)

## Тэмдэглэгээнд

```nml
from navml.widgets.desktop import Desktop
from navml.widgets.menu.menu_bar import MenuBar
from navml.widgets.window_strip import WindowStrip

#: A menu bar over a desktop, the windows listed at the bar's right end.
Screen:
    Desktop:
        id: desktop
        y: 1
        anchors:
            left: 0
            right: 0
            bottom: 0

    MenuBar:
        id: menu
        y: 0
        height: 1
        anchors:
            left: 0
            right: 0

    WindowStrip:
        desktop: desktop
        labels: True
        align: "right"
        y: 0
        height: 1
        anchors:
            left: 10
            right: 1
```

Зурвас цэсний мөрийн дараа ирдэг тул түүний дээгүүр зурагдана.

## Python-д

<!-- shot: 60x12 -->
```python
from navkit.widget import Widget
from navml.widgets import Desktop, Window
from navml.widgets.menu.menu_bar import MenuBar
from navml.widgets.window_strip import WindowStrip


def example() -> Widget:
    screen = Widget()
    desktop = Desktop(parent=screen)
    desktop.pin_rect(0, 1, 60, 11)
    for k, title in enumerate(("Notes", "Log", "Bookmarks")):
        desktop.open(Window(title=title, x=2 + 6 * k, y=1 + 2 * k, width=30, height=6))
    bar = MenuBar(parent=screen)
    bar.pin_rect(0, 0, 60, 1)
    bar.add_submenu("~F~ile")
    # Bound, not assigned: a plain parent lays an assigned rectangle out to its own size.
    strip = WindowStrip(parent=screen)
    strip.pin_rect(10, 0, 49, 1)
    strip.desktop = desktop
    strip.labels = True
    strip.align = "right"
    return screen
```

## Шинж чанарууд

| Шинж чанар | Анхдагч утга | Юу вэ |
|---|---|---|
| `desktop` | `None` | Цонхнууд нь жагсаагдах ажлын талбар. |
| `labels` | `False` | Чип дугаарынхаа дараа цонхны `short_name()`-ийг агуулах эсэх. |
| `align` | `"left"` | Чипүүд өргөнийхөө аль төгсгөлд наалдах: `"left"` эсвэл `"right"`. |

Өргөнд багтахааргүй урт нэрс жигд тайрагдаж, зөвхөн дугаар үлдэх хүртэл богиносно; тэгсэн ч багтахгүй үлдсэнийг төгсгөлд `+3` гэж тоолно. Чипийн зөвлөмж нь цонхныхоо бүтэн нэр ба түүнийг урагш гаргах товч.

Загварын хүснэгтэд зориулсан хэсгүүд нь: `WindowStrip::chip` ба `WindowStrip::number`, хамгийн дээд цонхонд тус бүр `:selected`-тэй.

## Үйл явдал ба товчнууд

Ямар ч товч авдаггүй. Чип дээр дарахад тухайн цонх идэвхжинэ; зурвас дээр хулганы дугуйг эргүүлэхэд дараагийн эсвэл өмнөх дугаартай цонх урагш гарч, сүүлийнхээс эхнийх рүү эргэнэ.

## Мөн үзнэ үү

- [Сангийн лавлах дахь `WindowStrip`](../../../reference/navml/widgets/window_strip/window_strip.md#windowstrip)
- [Desktop](desktop.md), [Window](window.md), [WindowList](window-list.md)
- [Цонх ба цэс](../10-windows-and-menus.md)
