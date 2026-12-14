<!-- source: 7ab097e11283 -->
# Window

ჩარჩოში ჩასმული ფანჯარა [Desktop](desktop.md)-ზე, რომლის გადათრევა, ზომის შეცვლა, გადიდება და დახურვა მომხმარებელს შეუძლია: Turbo Vision-ის `TWindow`. ფანჯრები ერთმანეთს ფარავს; ზედა აქტიურია და კლავიატურა მას აქვს.

![ფანჯარა სათაურით "Bookmarks", რომელშიც სიაა](../../en/widgets/shots/window.svg)

## მარკირებაში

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

მართკუთხედი მდგომარეობაა: გადათრევა, ზომის შეცვლა და გადიდება `x`-ს, `y`-ს, `width`-სა და `height`-ს ანიჭებს მნიშვნელობებს, ამიტომ მიეცით მათ საწყისი მნიშვნელობები `=`-ით და არასოდეს მიბმით.

## Python-ში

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

ფანჯარა ჩნდება, როცა მას სამუშაო მაგიდაზე ხსნით, რომელიც მას ნომერს ანიჭებს, ყველაზე ზემოთ აყენებს და კლავიატურას აძლევს:

```python
from navml.widgets import Desktop, Window

desktop = Desktop()
notes = desktop.open(Window(title="Notes", x=2, y=1, width=30, height=10))
notes.move_to(4, 2)       # kept on the desktop
notes.resize_to(36, 12)   # kept above min_width and min_height
notes.toggle_zoom()       # fill the desktop, or go back
notes.close()             # off the desktop; the next one is activated
```

## თვისებები

| თვისება | ნაგულისხმევი | რა არის |
|---|---|---|
| `title` | `""` | ნაჩვენებია ზედა კიდეზე, ცენტრში. |
| `number` | `0` | მისი ადგილი Win+1 .. Win+9-სა და ფანჯრების ზოლში; მას სამუშაო მაგიდა ანიჭებს. |
| `closable` | `True` | იხატება თუ არა ხატულა `[■]` და ხურავს თუ არა ის ფანჯარას. |
| `zoomable` | `True` | იხატება თუ არა ხატულა `[↑]` და ადიდებს თუ არა ფანჯარას ორმაგი დაწკაპუნება სათაურზე. |
| `resizable` | `True` | არის თუ არა ქვედა მარჯვენა კუთხე ზომის შესაცვლელი სახელური. |
| `tileable` | `True` | ალაგებს თუ არა მას *ფანჯარა > გვერდიგვერდ* და *კასკადი*. |
| `min_width`, `min_height` | `16`, `6` | ყველაზე მცირე ზომა, რამდენადაც მისი შემცირება ზომის შეცვლით შეიძლება. |
| `zoomed` | `False` | ავსებს თუ არა მთელ სამუშაო მაგიდას; გადაირთვება `toggle_zoom()`-ით, არასოდეს მიიბმება. |
| `first_focus` | `None` | მართვის ელემენტი, რომელზეც კლავიატურა გადადის ყოველთვის, როცა ფანჯარა აქტიური ხდება. |
| `local_menu` | `None` | მენიუ, რომელსაც მის თავზე მარჯვენა ღილაკით დაწკაპუნება ან Shift+F10 ხსნის; იხილეთ [ContextMenu](context-menu.md). |
| `help_topic` | `""` | რას აჩვენებს F1, სანამ ფანჯარა აქტიურია. |

ფანჯარა, რომელსაც დასაკარგი რამე აქვს, `must_ask()`-დან `True`-ს აბრუნებს და `ask_to_close()`-ში კითხულობს; დახურვის ხატულა, Ctrl+F4, *ყველას დახურვა* და პროგრამიდან გასვლა მათზე გადის.

## ღილაკები

სამუშაო მაგიდის ღილაკები აქტიურ ფანჯარაზე მოქმედებს:

| ღილაკი | რას აკეთებს |
|---|---|
| Ctrl+F5 | ზომა და გადაადგილება: ისრები გადაადგილებს, Shift+ისრები ზომას ცვლის, Enter ინახავს, Esc აუქმებს |
| Alt+Z | გადიდება, ან უკან დაბრუნება |
| F9, Shift+F9 | შემდეგი ან წინა ფანჯარა |
| Ctrl+F4 | დახურვა |
| Alt+0 | ფანჯრების სია ([WindowManagerDialog](window-manager-dialog.md)) |
| Alt+Shift+F1 .. F9 | ამ ნომრის ფანჯარა |

სათაურის გადათრევა მას გადაადგილებს, სახელურის გადათრევა ზომას უცვლის, დაწკაპუნება `[■]`-ზე ხურავს.

## იხილეთ აგრეთვე

- [`Window` ბიბლიოთეკის ცნობარში](../../../reference/navml/widgets/window/window.md#window)
- [Desktop](desktop.md), [WindowStrip](window-strip.md), [WindowManagerDialog](window-manager-dialog.md)
- [ფანჯრები და მენიუები](../10-windows-and-menus.md)
