<!-- source: 1c0cf3dcafd1 -->
# Desktop

Tabaka ambalo madirisha huishi juu yake: `TDeskTop` ya Turbo Vision, bila mandharinyuma yake. Huhifadhi mpangilio wa madirisha (la juu kabisa ndilo lenye kibodi), huyapa nambari 1 hadi 9, na huendesha amri za madirisha: kuza, linalofuata, funga, panga vigae, mteremko, orodha. Eneo-kazi halichori chochote lenyewe, kwa hiyo chochote kilicho nyuma yake huonekana kati ya madirisha; hapa ni mchoro wa eneo-kazi wa DOS Navigator.

![Madirisha mawili yanayopishana kwenye eneo-kazi, la pili liko juu na ndilo amilifu](../../en/widgets/shots/desktop.svg)

## Katika markup

Madirisha yaliyotangazwa kama watoto wa eneo-kazi huwa juu yake tangu mwanzo, yakipewa nambari kwa mpangilio; la mwisho liko juu. Mistatili yao ni hali ambayo mtumiaji hubadilisha, kwa hiyo hupewa kwa `=`, kamwe haifungwi (bind).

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

Weka eneo-kazi mahali ambapo madirisha yanaweza kwenda, kwa kawaida likijaza ukanda kati ya upau wa menyu na upau wa vitufe; ukubwa wake hufungwa na yule anayeliweka, na kila dirisha hurudishwa juu yake linapopungua.

## Katika Python

`open()` huongeza dirisha juu, hulipa nambari na hulipa kibodi:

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

Kisha, programu ikiwa inaendeshwa:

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

## Sifa na mbinu

| Jina | Ni nini |
|---|---|
| `active_window` | Dirisha la juu kabisa, lenye kibodi; `None` kwenye eneo-kazi tupu. Tendaji (reactive). |
| `open_windows` | Madirisha kwa mpangilio yalivyokuja, tuple inayobadilishwa moja linapofunguliwa au kufungwa. Tendaji: ifunge (bind) ili kuyaorodhesha. |
| `open(window)` | Weka dirisha juu, lipe nambari na lipe kibodi. |
| `activate(window)` | Inua dirisha na lirudishie kidhibiti kilichokuwa na kibodi yake mara ya mwisho. |
| `close_window(window)` | Ondoa dirisha; linalofuata huamilishwa na nambari hufunga pengo. |
| `windows()` | Madirisha, kutoka chini hadi juu. |
| `window_numbered(n)` | Dirisha lenye nambari *n*, kama lipo. |
| `next_window()`, `previous_window()` | Amilisha dirisha linalofuata au lililotangulia. |
| `tile()`, `cascade()`, `close_all()` | *Dirisha > Vigae*, *Mporomoko* na *Funga yote* za DOS Navigator. |

## Matukio na vitufe

| Tukio | Lini |
|---|---|
| `OpenedEvent` | Dirisha lilifunguliwa wakati programu inaendeshwa. |
| `EmptiedEvent` | Dirisha la mwisho lilifungwa. |

| Kitufe | Hufanya nini |
|---|---|
| Ctrl+F5 | Badilisha ukubwa au hamisha dirisha amilifu |
| Alt+Z | Kuza dirisha amilifu |
| F9, Shift+F9 | Dirisha linalofuata au lililotangulia |
| Ctrl+F4 | Funga dirisha amilifu |
| Alt+0, Win+0 | Orodha ya madirisha |
| Win+1 .. Win+9, Alt+Shift+F1 .. F9 | Dirisha lenye nambari hiyo |

Vitufe hufika kwenye eneo-kazi baada ya watoto wa dirisha amilifu wenyewe, kwa hiyo dirisha linaweza kuchukua kimoja kwa ajili yake.

## Tazama pia

- [`Desktop` katika marejeo ya maktaba](../../../reference/navml/widgets/desktop/desktop.md#desktop)
- [Window](window.md), [WindowList](window-list.md), [WindowStrip](window-strip.md), [WindowManagerDialog](window-manager-dialog.md)
- [Madirisha na menyu](../10-windows-and-menus.md)
