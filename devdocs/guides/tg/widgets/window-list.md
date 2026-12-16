<!-- source: 4d80a046ef86 -->
# WindowList

Рӯйхате, ки сатрҳояш тирезаҳо мебошанд: `TWindowList`-и DOS Navigator, рӯйхати дохили
[Мудири тирезаҳо](window-manager-dialog.md). Ҳар сатр рақами тиреза ва `list_name()`-и он аст; курсор дар тирезаест,
ки бо он амал карда мешавад, бинобар ин ягон рӯйхати мувозӣ ҳамқадам нигоҳ дошта намешавад.

![Рӯйхати се тиреза дар равзанаи гуфтугӯ, ҳар кадом бо рақамаш](../../en/widgets/shots/window-list.svg)

## Дар нишонагузорӣ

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

Рӯйхат аз Python пур карда мешавад: `dialog.windows.show(desktop.windows())`.

## Дар Python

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

`show(windows)` онҳоро номбар мекунад ва аз ҳар тирезаи нав як бор `list_name()`-ашро мепурсад; тирезае, ки номаш холӣ
аст, партофта мешавад. `selected` тирезаи зери курсор аст.

## Хосиятҳо

`WindowList` як [ListViewer](list-viewer.md) аст; `items`-и он тирезаҳо мебошанд.

| Хосият | Пешфарз | Чист |
|---|---|---|
| `items` | `[]` | Тирезаҳои номбаршуда; тавассути `show()` таъин карда мешаванд. |
| `cursor` | `0` | Сатре, ки курсор дар он аст. |
| `selected` | | Тирезаи зери курсор ё None. |

## Ҳодисаҳо ва тугмаҳо

| Тугма | Чӣ мекунад |
|---|---|
| Up, Down, PgUp, PgDn, Home, End | Курсорро ҳаракат медиҳад |
| Enter, ду бор зер кардан | `ChosenEvent`-ро мефиристад, ки `node`-и он тиреза аст |
| 1 .. 9 | Тирезаи ҳамон рақамро бевосита интихоб мекунад |

## Инчунин нигаред

- [`WindowList` дар маълумотномаи китобхона](../../../reference/navml/widgets/window_list/window_list.md#windowlist)
- [WindowManagerDialog](window-manager-dialog.md), [ListViewer](list-viewer.md), [Window](window.md)
- [Тирезаҳо ва менюҳо](../10-windows-and-menus.md)
