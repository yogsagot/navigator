<!-- source: 4d80a046ef86 -->
# WindowList

სია, რომლის სტრიქონები ფანჯრებია: DOS Navigator-ის `TWindowList`, სია [ფანჯრების მმართველის](window-manager-dialog.md) შიგნით. თითოეული სტრიქონი ფანჯრის ნომერი და მისი `list_name()`-ია; კურსორი იმ ფანჯარაზეა, რომელზეც მოქმედება უნდა შესრულდეს, ასე რომ, პარალელური სიის სინქრონიზებულად შენახვა საჭირო არ არის.

![სამი ფანჯრის სია დიალოგში, თითოეული თავისი ნომრით](../../en/widgets/shots/window-list.svg)

## მარკირებაში

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.window_list import WindowList

#: Pick one of the open windows.
PickWindowDialog(Dialog):
    modal_width: 40
    modal_height: 12
    title: "Go to window"

    WindowList:
        id: windows
        x: 2
        y: 2
        height: 5
        anchors:
            right: 2
        on_chosen: root.close(event.node)
```

სია Python-იდან ივსება: `dialog.windows.show(desktop.windows())`.

## Python-ში

<!-- shot: 46x14 -->
```python
from navml.widgets import Desktop, Window
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.window_list import WindowList


def example() -> Dialog:
    desktop = Desktop(width=80, height=23)
    for title in ("Notes", "Log", "Bookmarks"):
        desktop.open(Window(title=title, width=30, height=8))
    dialog = Dialog(title="Go to window", modal_width=40, modal_height=12)
    windows = WindowList(parent=dialog, x=2, y=2, width=36, height=5)
    windows.show(list(reversed(desktop.windows())))   # top first
    return dialog
```

`show(windows)` მათ ჩამოთვლის და ყოველ ახალ ფანჯარას მის `list_name()`-ს ერთხელ ეკითხება; ფანჯარა, რომლის სახელიც ცარიელია, გამოტოვებულია. `selected` არის კურსორის ქვეშ მყოფი ფანჯარა.

## თვისებები

`WindowList` არის [ListViewer](list-viewer.md); მისი `items` ფანჯრებია.

| თვისება | ნაგულისხმევი | რა არის |
|---|---|---|
| `items` | `[]` | ჩამოთვლილი ფანჯრები; ენიჭება `show()`-ით. |
| `cursor` | `0` | სტრიქონი, რომელზეც კურსორია. |
| `selected` | | კურსორის ქვეშ მყოფი ფანჯარა, ან None. |

## მოვლენები და ღილაკები

| ღილაკი | რას აკეთებს |
|---|---|
| Up, Down, PgUp, PgDn, Home, End | კურსორის გადაადგილება |
| Enter, ორმაგი დაწკაპუნება | `ChosenEvent`-ის გაგზავნა, რომლის `node` ფანჯარაა |
| 1 .. 9 | ამ ნომრის ფანჯრის პირდაპირ არჩევა |

## იხილეთ აგრეთვე

- [`WindowList` ბიბლიოთეკის ცნობარში](../../../reference/navml/widgets/window_list/window_list.md#windowlist)
- [WindowManagerDialog](window-manager-dialog.md), [ListViewer](list-viewer.md), [Window](window.md)
- [ფანჯრები და მენიუები](../10-windows-and-menus.md)
