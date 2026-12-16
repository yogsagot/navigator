<!-- source: 7ab097e11283 -->
# Window

[Desktop](desktop.md) үстүндөгү, колдонуучу сүйрөй, өлчөмүн өзгөртө, чоңойто жана жаба ала турган рамкадагы терезе: Turbo Vision'дун `TWindow` классы. Терезелер бири-бирин жабат; эң үстүңкүсү активдүү жана клавиатура анда.

![Ичинде тизмеси бар «Bookmarks» аталыштагы терезе](../../en/widgets/shots/window.svg)

## Белгилөөдө

```nml
from navml.commands import CloseWindow
from navml.widgets.dialog.list_viewer import ListViewer
from navml.widgets.window import Window

#: A list of bookmarks, in a window of its own.
BookmarkWindow(Window):
    title: "Bookmarks"
    help_topic: "bookmarks.md"
    x = 10
    y = 3
    width = 40
    height = 12
    min_width: 24
    first_focus: list

    keys:
        escape: CloseWindow

    ListViewer:
        id: list
        framed: False
        anchors:
            fill: 1
```

Тик бурчтук — абал: сүйрөө, өлчөмүн өзгөртүү жана чоңойтуу `x`, `y`, `width` жана `height` касиеттерине маани ыйгарат, ошондуктан аларга баштапкы маанини байланыштыруу менен эмес, `=` менен бериңиз.

## Python'до

<!-- shot: 50x12 -->
```python
from navml.widgets.dialog.list_viewer import ListViewer
from navml.widgets.window import Window


def example() -> Window:
    window = Window(title="Bookmarks", x=5, y=1, width=40, height=10, min_width=24)
    places = ListViewer(parent=window, framed=False)
    places.pin_edges(left=1, right=1, top=1, bottom=1)   # markup's `anchors: fill: 1`
    places.items = ["/home/user", "/etc", "/var/log", "/srv/backup", "/tmp"]
    window.first_focus = places
    return window
```

Терезе иш тактада ачылганда көрсөтүлөт; иш такта ага номер берет, аны эң үстүнө коёт жана ага клавиатураны берет:

```python
from navml.widgets import Desktop, Window

desktop = Desktop()
notes = desktop.open(Window(title="Notes", x=2, y=1, width=30, height=10))
notes.move_to(4, 2)       # kept on the desktop
notes.resize_to(36, 12)   # kept above min_width and min_height
notes.toggle_zoom()       # fill the desktop, or go back
notes.close()             # off the desktop; the next one is activated
```

## Касиеттер

| Касиет | Демейки | Эмне |
|---|---|---|
| `title` | `""` | Үстүңкү четтин ортосунда көрсөтүлөт. |
| `number` | `0` | Анын Win+1 .. Win+9 ичиндеги жана терезелер тилкесиндеги орду; аны иш такта берет. |
| `closable` | `True` | `[■]` белгиси тартылып, аны жабабы. |
| `zoomable` | `True` | `[↑]` белгиси тартылабы жана аталышты кош чыкылдатуу чоңойтобу. |
| `resizable` | `True` | Төмөнкү оң бурч өлчөмдү өзгөртүүчү тутка болобу. |
| `tileable` | `True` | *Терезе > Катар* жана *Тепкич* аны жайгаштырабы. |
| `min_width`, `min_height` | `16`, `6` | Өлчөмүн өзгөртүү аны эң аз канчага кичирейте алат. |
| `zoomed` | `False` | Бүт иш тактаны толтуруп турабы; `toggle_zoom()` менен которулат, эч качан байланыштырылбайт. |
| `first_focus` | `None` | Терезе активдүү болгон сайын клавиатура бара турган башкаруу элементи. |
| `local_menu` | `None` | Оң баскыч менен чыкылдатуу же Shift+F10 анын үстүндө ача турган меню; [ContextMenu](context-menu.md) караңыз. |
| `help_topic` | `""` | Терезе активдүү турганда F1 эмнени көрсөтөт. |

Жогото турган нерсеси бар терезе `must_ask()` ичинен `True` кайтарат жана `ask_to_close()` ичинде сурайт; жабуу белгиси, Ctrl+F4, *Баарын жабуу* жана программадан чыгуу ушулар аркылуу өтөт.

## Баскычтар

Иш тактанын баскычтары активдүү терезеге таасир этет:

| Баскыч | Эмне кылат |
|---|---|
| Ctrl+F5 | Өлчөм жана жылдыруу: жебелер жылдырат, Shift+жебелер өлчөмүн өзгөртөт, Enter сактайт, Esc жокко чыгарат |
| Alt+Z | Чоңойтот же мурунку абалына кайтарат |
| F9, Shift+F9 | Кийинки же мурунку терезе |
| Ctrl+F4 | Жабат |
| Alt+0 | Терезелердин тизмеси ([WindowManagerDialog](window-manager-dialog.md)) |
| Alt+Shift+F1 .. F9 | Ошол номердеги терезе |

Аталышты сүйрөө аны жылдырат, тутканы сүйрөө өлчөмүн өзгөртөт, `[■]` белгисин чыкылдатуу аны жабат.

## Ошондой эле караңыз

- [`Window` китепкананын маалымдамасында](../../../reference/navml/widgets/window/window.md#window)
- [Desktop](desktop.md), [WindowStrip](window-strip.md), [WindowManagerDialog](window-manager-dialog.md)
- [Терезелер жана менюлар](../10-windows-and-menus.md)
