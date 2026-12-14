<!-- source: 1c0cf3dcafd1 -->
# Desktop

ფენა, რომელზეც ფანჯრები ცხოვრობს: Turbo Vision-ის `TDeskTop`, მისი ფონის გარეშე. ის ინახავს ფანჯრების რიგს
(ზედა ფანჯარას აქვს კლავიატურა), 1-დან 9-მდე ნომრავს მათ და ასრულებს ფანჯრების ბრძანებებს: გადიდება, შემდეგი,
დახურვა, გვერდიგვერდ, კასკადი, სია. სამუშაო მაგიდა თავად არაფერს ხატავს, ამიტომ ფანჯრებს შორის ჩანს ის, რაც მის
უკანაა; აქ ეს DOS Navigator-ის სამუშაო მაგიდის ნახატია.

![ორი ერთმანეთზე გადაფარებული ფანჯარა სამუშაო მაგიდაზე, მეორე ზემოთაა და აქტიურია](../../en/widgets/shots/desktop.svg)

## მარკირებაში

სამუშაო მაგიდის შვილებად გამოცხადებული ფანჯრები მასზე თავიდანვე არიან, რიგის მიხედვით დანომრილი; ბოლო ზემოთაა.
მათი მართკუთხედები მდგომარეობაა, რომელსაც მომხმარებელი ცვლის, ამიტომ ისინი `=`-ით ეძლევა და არასოდეს მიიბმება.

```nml
from navml.widgets.desktop import Desktop
from navml.widgets.dialog.list_viewer import ListViewer
from navml.widgets.window import Window

#: Two windows to start with.
Workspace(Desktop):
    Window:
        id: folders
        title: "Folders"
        x = 2
        y = 1
        width = 26
        height = 9

        ListViewer:
            items: ["bin", "docs", "src", "tests"]
            framed: False
            anchors:
                fill: 1

    Window:
        id: notes
        title: "Notes"
        x = 18
        y = 4
        width = 34
        height = 10

        ListViewer:
            items: ["Release on Friday", "Answer the mail", "Back up /srv"]
            framed: False
            anchors:
                fill: 1
```

სამუშაო მაგიდა იქ მოათავსეთ, სადაც ფანჯრები შეიძლება იყოს, ჩვეულებრივ მენიუს ზოლსა და ღილაკების ზოლს შორის
არსებული ზოლის შესავსებად; მის ზომას ის მიაბამს, ვინც მას ათავსებს, და როცა ის მცირდება, ყოველი ფანჯარა მასზე
უკან ბრუნდება.

## Python-ში

`open()` ფანჯარას ზემოთ ამატებს, ნომერს ანიჭებს და კლავიატურას აძლევს:

<!-- shot: 56x16 -->
```python
from navml.widgets.desktop import Desktop
from navml.widgets.dialog.list_viewer import ListViewer
from navml.widgets.window import Window


def example() -> Desktop:
    desktop = Desktop(width=56, height=16)
    for title, x, y, items in (("Folders", 2, 1, ["bin", "docs", "src", "tests"]),
                               ("Notes", 18, 4, ["Release on Friday", "Answer the mail", "Back up /srv"])):
        window = Window(title=title, x=x, y=y, width=34 if title == "Notes" else 26, height=10)
        lines = ListViewer(parent=window, items=items, framed=False)
        lines.pin_edges(left=1, top=1, right=1, bottom=1)
        desktop.open(window)
    return desktop
```

შემდეგ, როცა აპლიკაცია გაშვებულია:

```python
from navml.widgets.desktop import Desktop
from navml.widgets.window import Window

desktop = Desktop()
notes = desktop.open(Window(title="Notes", x=2, y=1, width=30, height=10))
log = desktop.open(Window(title="Log", x=10, y=4, width=30, height=10))
desktop.active_window          # log: the last opened is on top
desktop.activate(notes)        # bring it forward, with the control that had its keyboard
desktop.window_numbered(1)     # notes: Win+1, or Alt+Shift+F1
desktop.tile()                 # Window > Tile; also cascade() and close_all()
```

## თვისებები და მეთოდები

| სახელი | რა არის |
|---|---|
| `active_window` | ზედა ფანჯარა, რომელსაც კლავიატურა აქვს; ცარიელ სამუშაო მაგიდაზე `None`. რეაქტიულია. |
| `open_windows` | ფანჯრები გახსნის რიგით, tuple, რომელიც იცვლება, როცა რომელიმე იხსნება ან იხურება. რეაქტიულია: მიაბით მას, რომ ჩამოთვალოთ ისინი. |
| `open(window)` | ფანჯრის ზემოთ დადება, დანომვრა და კლავიატურის მიცემა. |
| `activate(window)` | ფანჯრის აწევა და მისთვის იმ მართვის ელემენტის დაბრუნება, რომელსაც ბოლოს ჰქონდა მისი კლავიატურა. |
| `close_window(window)` | ფანჯრის მოხსნა; შემდეგი აქტიურდება და ნომრები იკუმშება. |
| `windows()` | ფანჯრები, ქვემოდან ზემოთ. |
| `window_numbered(n)` | ფანჯარა ნომრით *n*, თუ ასეთი არსებობს. |
| `next_window()`, `previous_window()` | შემდეგი ან წინა ფანჯრის გააქტიურება. |
| `tile()`, `cascade()`, `close_all()` | DOS Navigator-ის *ფანჯარა > გვერდიგვერდ*, *კასკადი* და *ყველას დახურვა*. |

## მოვლენები და ღილაკები

| მოვლენა | როდის |
|---|---|
| `OpenedEvent` | ფანჯარა გაიხსნა აპლიკაციის მუშაობისას. |
| `EmptiedEvent` | ბოლო ფანჯარა დაიხურა. |

| ღილაკი | რას აკეთებს |
|---|---|
| Ctrl+F5 | აქტიური ფანჯრის ზომის შეცვლა ან გადაადგილება |
| Alt+Z | აქტიური ფანჯრის გადიდება |
| F9, Shift+F9 | შემდეგი ან წინა ფანჯარა |
| Ctrl+F4 | აქტიური ფანჯრის დახურვა |
| Alt+0, Win+0 | ფანჯრების სია |
| Win+1 .. Win+9, Alt+Shift+F1 .. F9 | ამ ნომრის ფანჯარა |

ღილაკები სამუშაო მაგიდამდე აქტიური ფანჯრის საკუთარი შვილების შემდეგ აღწევს, ასე რომ ფანჯარას შეუძლია რომელიმე
თავისთვის აიღოს.

## იხილეთ აგრეთვე

- [`Desktop` ბიბლიოთეკის ცნობარში](../../../reference/navml/widgets/desktop/desktop.md#desktop)
- [Window](window.md), [WindowList](window-list.md), [WindowStrip](window-strip.md),
  [WindowManagerDialog](window-manager-dialog.md)
- [ფანჯრები და მენიუები](../10-windows-and-menus.md)
