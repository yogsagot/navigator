<!-- source: 1c0cf3dcafd1 -->
# Desktop

Слой, на якім жывуць вокны: `TDeskTop` з Turbo Vision, без яго фону. Ён трымае парадак вокнаў (верхняе мае клавіятуру), нумаруе іх ад 1 да 9 і выконвае каманды вокнаў: разгарнуць, наступнае, закрыць, пліткай, каскадам, спіс. Працоўны стол сам нічога не малюе, таму паміж вокнамі відаць тое, што за ім; тут гэта ўзор працоўнага стала DOS Navigator.

![Два вокны, якія перакрываюцца, на працоўным стале; другое зверху і актыўнае](../../en/widgets/shots/desktop.svg)

## У разметцы

Вокны, абвешчаныя даччынымі віджэтамі працоўнага стала, ёсць на ім з самага пачатку і пранумараваны па парадку; апошняе — зверху. Іх прамавугольнікі — гэта стан, які змяняе карыстальнік, таму яны задаюцца праз `=` і ніколі не прывязваюцца.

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

Размясціце працоўны стол там, дзе могуць быць вокны, звычайна запаўняючы паласу паміж радком меню і радком клавіш; яго памер прывязвае той, хто яго размяшчае, і калі ён памяншаецца, кожнае акно вяртаецца на яго.

## У Python

`open()` дадае акно зверху, нумаруе яго і аддае яму клавіятуру:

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

Потым, пры запушчанай праграме:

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

## Уласцівасці і метады

| Імя | Што гэта |
|---|---|
| `active_window` | Верхняе акно, якое мае клавіятуру; `None` на пустым працоўным стале. Рэактыўная. |
| `open_windows` | Вокны ў парадку, у якім яны з'явіліся, — картэж, які замяняецца, калі акно адкрываецца або закрываецца. Рэактыўная: прывяжыцеся да яе, каб пералічыць іх. |
| `open(window)` | Кладзе акно зверху, нумаруе яго і аддае яму клавіятуру. |
| `activate(window)` | Падымае акно і вяртае яму элемент кіравання, які апошнім меў яго клавіятуру. |
| `close_window(window)` | Здымае акно; актывуецца наступнае, а нумары зрушваюцца без прабелаў. |
| `windows()` | Вокны, знізу ўверх. |
| `window_numbered(n)` | Акно з нумарам *n*, калі такое ёсць. |
| `next_window()`, `previous_window()` | Актывуе наступнае або папярэдняе акно. |
| `tile()`, `cascade()`, `close_all()` | *Акно > Пліткай*, *Каскадам* і *Закрыць усе* з DOS Navigator. |

## Падзеі і клавішы

| Падзея | Калі |
|---|---|
| `OpenedEvent` | Акно было адкрыта, пакуль праграма працуе. |
| `EmptiedEvent` | Было закрыта апошняе акно. |

| Клавіша | Што яна робіць |
|---|---|
| Ctrl+F5 | Змяніць памер або перамясціць актыўнае акно |
| Alt+Z | Разгарнуць актыўнае акно |
| F9, Shift+F9 | Наступнае або папярэдняе акно |
| Ctrl+F4 | Закрыць актыўнае акно |
| Alt+0, Win+0 | Спіс вокнаў |
| Win+1 .. Win+9, Alt+Shift+F1 .. F9 | Акно з гэтым нумарам |

Клавішы трапляюць на працоўны стол пасля ўласных даччыных віджэтаў актыўнага акна, так што акно можа ўзяць любую з іх сабе.

## Глядзіце таксама

- [`Desktop` у даведніку па бібліятэцы](../../../reference/navml/widgets/desktop/desktop.md#desktop)
- [Window](window.md), [WindowList](window-list.md), [WindowStrip](window-strip.md),
  [WindowManagerDialog](window-manager-dialog.md)
- [Вокны і меню](../10-windows-and-menus.md)
