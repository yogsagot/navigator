<!-- source: f217fd9d443a -->
# WindowStrip

[Desktop](desktop.md) oynalari bitta satrda, raqami boʻyicha, eng ustidagisi belgilangan holda; birini bosish uni
oldinga chiqaradi, gʻildirak esa ular boʻylab qadamlab oʻtadi. Navigator uni menyu satrining oʻng uchiga qoʻyadi.
Oynalar ikkitadan kam boʻlganda u hech narsa chizmaydi, chunki bitta oyna hech qachon koʻzdan yashirinmaydi.

![Uchta oyna ustidagi, oʻng uchida oynalar tasmasi bor menyu satri](../../en/widgets/shots/window-strip.svg)

## Belgilashda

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

Tasma satrdan keyin keladi, shuning uchun u uning ustiga chiziladi.

## Python da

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

## Xususiyatlar

| Xususiyat | Standart | Nima u |
|---|---|---|
| `desktop` | `None` | Oynalari roʻyxatlanadigan ish stoli. |
| `labels` | `False` | Chip raqamidan keyin oynaning `short_name()` ini olib yuradimi. |
| `align` | `"left"` | Chiplar kengligining qaysi uchiga yopishadi: `"left"` yoki `"right"`. |

Kenglikka sigʻmaydigan uzun nomlar teng qisqartiriladi, faqat raqamlar qolguncha; baribir sigʻmaydigan narsa oxirida
`+3` kabi sanaladi. Chipning maslahati uning oynasining toʻliq nomi va uni oldinga chiqaradigan tugma.

Uslublar jadvali uchun uning qismlari: `WindowStrip::chip` va `WindowStrip::number`, har biri eng ustki oyna uchun
`:selected` bilan.

## Hodisalar va tugmalar

U hech qanday tugmani olmaydi. Chipni bosish oʻsha oynani faollashtiradi; tasma ustidagi gʻildirak keyingi yoki
oldingi raqamni oldinga chiqaradi, oxirgisidan birinchisiga aylanib.

## Shuningdek qarang

- [`WindowStrip` kutubxona maʼlumotnomasida](../../../reference/navml/widgets/window_strip/window_strip.md#windowstrip)
- [Desktop](desktop.md), [Window](window.md), [WindowList](window-list.md)
- [Oynalar va menyular](../10-windows-and-menus.md)
