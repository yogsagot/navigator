<!-- source: 1c0cf3dcafd1 -->
# Desktop

Շերտը, որի վրա ապրում են պատուհանները՝ Turbo Vision-ի `TDeskTop`-ը, առանց նրա ֆոնի։ Այն պահում է պատուհանների հերթականությունը (վերևինն ունի ստեղնաշարը), համարակալում է դրանք 1-ից 9 և կատարում պատուհանների հրամանները՝ մեծացնել, հաջորդը, փակել, կողք կողքի դասավորել, կասկադով դասավորել, ցանկը։ Աշխատասեղանն ինքը ոչինչ չի նկարում, այնպես որ պատուհանների միջև երևում է այն, ինչ նրա ետևում է․ այստեղ դա DOS Navigator-ի աշխատասեղանի նախշն է։

![Երկու իրար վրա եկող պատուհան աշխատասեղանի վրա, երկրորդը վերևում է և ակտիվ է](../../en/widgets/shots/desktop.svg)

## Նշագրման մեջ

Աշխատասեղանի զավակներ հայտարարված պատուհանները հենց սկզբից նրա վրա են՝ համարակալված ըստ հերթականության, վերջինը վերևում է։ Նրանց ուղղանկյունները վիճակ են, որը փոխում է օգտատերը, ուստի դրանք տրվում են `=`-ով և երբեք չեն կապվում։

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

Աշխատասեղանը տեղադրեք այնտեղ, ուր կարող են գնալ պատուհանները, սովորաբար լցնելով մենյուի գոտու և ստեղների գոտու միջև ընկած շերտը․ նրա չափը կապում է այն, ով այն տեղադրում է, և երբ այն փոքրանում է, յուրաքանչյուր պատուհան հետ է քաշվում նրա վրա։

## Python-ում

`open()`-ը պատուհանն ավելացնում է վերևում, համարակալում և նրան տալիս ստեղնաշարը․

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

Այնուհետև, երբ հավելվածն աշխատում է․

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

## Հատկություններ և մեթոդներ

| Անուն | Ինչ է այն |
|---|---|
| `active_window` | Վերևի պատուհանը, որն ունի ստեղնաշարը․ դատարկ աշխատասեղանի վրա՝ `None`։ Ռեակտիվ է։ |
| `open_windows` | Պատուհանները՝ բացվելու հերթականությամբ, tuple, որը փոխարինվում է, երբ որևէ մեկը բացվում կամ փակվում է։ Ռեակտիվ է․ կապեք դրան՝ դրանց ցանկը ցույց տալու համար։ |
| `open(window)` | Պատուհանը դնում է վերևում, համարակալում և նրան տալիս ստեղնաշարը։ |
| `activate(window)` | Բարձրացնում է պատուհանը և նրան վերադարձնում այն կառավարման տարրը, որը վերջինն էր ունեցել նրա ստեղնաշարը։ |
| `close_window(window)` | Հանում է պատուհանը․ ակտիվանում է հաջորդը, և համարները փակում են բացը։ |
| `windows()` | Պատուհանները՝ ներքևից վերև։ |
| `window_numbered(n)` | *n* համարով պատուհանը, եթե այդպիսին կա։ |
| `next_window()`, `previous_window()` | Ակտիվացնում է հաջորդ կամ նախորդ պատուհանը։ |
| `tile()`, `cascade()`, `close_all()` | DOS Navigator-ի *Պատուհան > Կողք կողքի*, *Կասկադ* և *Փակել բոլորը*։ |

## Իրադարձություններ և ստեղներ

| Իրադարձություն | Երբ |
|---|---|
| `OpenedEvent` | Պատուհան է բացվել, երբ հավելվածն աշխատում է։ |
| `EmptiedEvent` | Վերջին պատուհանը փակվել է։ |

| Ստեղն | Ինչ է անում |
|---|---|
| Ctrl+F5 | Փոխում է ակտիվ պատուհանի չափը կամ տեղը |
| Alt+Z | Մեծացնում է ակտիվ պատուհանը |
| F9, Shift+F9 | Հաջորդ կամ նախորդ պատուհանը |
| Ctrl+F4 | Փակում է ակտիվ պատուհանը |
| Alt+0, Win+0 | Պատուհանների ցանկը |
| Win+1 .. Win+9, Alt+Shift+F1 .. F9 | Այդ համարով պատուհանը |

Ստեղները աշխատասեղանին հասնում են ակտիվ պատուհանի սեփական զավակներից հետո, այնպես որ պատուհանը կարող է որևէ մեկը վերցնել իր համար։

## Տե՛ս նաև

- [`Desktop` գրադարանի տեղեկատուում](../../../reference/navml/widgets/desktop/desktop.md#desktop)
- [Window](window.md), [WindowList](window-list.md), [WindowStrip](window-strip.md), [WindowManagerDialog](window-manager-dialog.md)
- [Պատուհաններ և մենյուներ](../10-windows-and-menus.md)
