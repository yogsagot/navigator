<!-- source: f217fd9d443a -->
# WindowStrip

[Desktop](desktop.md)-ის ფანჯრები ერთ ხაზზე, ნომრების მიხედვით, ზედა მონიშნულია; ერთ-ერთზე დაწკაპუნება მას წინ
წამოწევს, მაუსის ბორბალი კი მათზე გადადის. Navigator მას თავისი მენიუს ზოლის მარჯვენა ბოლოში ათავსებს. ის არაფერს
ხატავს, სანამ ორზე ნაკლები ფანჯარაა, რადგან ერთი არასოდეს იმალება მხედველობიდან.

![მენიუს ზოლი, რომლის მარჯვენა ბოლოშიც ფანჯრების ზოლია, სამი ფანჯრის ზემოთ](../../en/widgets/shots/window-strip.svg)

## მარკირებაში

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

ზოლი მენიუს ზოლის შემდეგ მოდის, რომ მის ზემოდან დაიხატოს.

## Python-ში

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

## თვისებები

| თვისება | ნაგულისხმევი | რა არის |
|---|---|---|
| `desktop` | `None` | სამუშაო მაგიდა, რომლის ფანჯრებიც ჩამოითვლება. |
| `labels` | `False` | ატარებს თუ არა ჩიპი (chip) ნომრის შემდეგ ფანჯრის `short_name()`-ს. |
| `align` | `"left"` | თავისი სიგანის რომელ ბოლოს ეკვრის ჩიპები: `"left"` ან `"right"`. |

სიგანისთვის ზედმეტად გრძელი სახელები თანაბრად იჭრება, ნომრებამდე; რაც მაინც ვერ ეტევა, ბოლოში ითვლება როგორც `+3`.
ჩიპის მინიშნება (tooltip) მისი ფანჯრის სრული სახელი და ღილაკია, რომელიც მას წინ წამოწევს.

მისი ნაწილები სტილების ცხრილისთვის: `WindowStrip::chip` და `WindowStrip::number`, თითოეული `:selected`-ით ზედა
ფანჯრისთვის.

## მოვლენები და ღილაკები

ის ღილაკებს არ იღებს. ჩიპზე დაწკაპუნება იმ ფანჯარას ააქტიურებს; ზოლის ზემოთ მაუსის ბორბალი შემდეგ ან წინა ნომერს
წამოწევს წინ, ბოლოდან პირველზე წრიულად.

## იხილეთ აგრეთვე

- [`WindowStrip` ბიბლიოთეკის ცნობარში](../../../reference/navml/widgets/window_strip/window_strip.md#windowstrip)
- [Desktop](desktop.md), [Window](window.md), [WindowList](window-list.md)
- [ფანჯრები და მენიუები](../10-windows-and-menus.md)
