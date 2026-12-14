<!-- source: 1c0cf3dcafd1 -->
# Desktop

Slānis, uz kura dzīvo logi: Turbo Vision `TDeskTop` bez tā fona. Tā glabā logu secību (augšējam ir tastatūra), numurē tos no 1 līdz 9 un izpilda logu komandas: palielināšanu, nākamo, aizvēršanu, izklāšanu blakus, kaskādi, sarakstu. Darbvirsma pati neko nezīmē, tāpēc starp logiem redzams tas, kas ir aiz tās; šeit tas ir DOS Navigator darbvirsmas raksts.

![Divi pārklājoši logi uz darbvirsmas, otrais virspusē un aktīvs](../../en/widgets/shots/desktop.svg)

## Iezīmēšanā

Logi, kas deklarēti kā darbvirsmas bērni, ir uz tās no paša sākuma, numurēti pēc kārtas; pēdējais ir virspusē. To taisnstūri ir stāvoklis, ko maina lietotājs, tāpēc tos norāda ar `=`, nekad ar piesaisti.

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

Novietojiet darbvirsmu tur, kur logi drīkst atrasties, parasti aizpildot joslu starp izvēlņu joslu un taustiņu joslu; tās izmēru piesaista tas, kas to novieto, un, kad tā saraujas, katrs logs tiek pievilkts atpakaļ uz tās.

## Python kodā

`open()` pievieno logu virspusē, piešķir tam numuru un dod tam tastatūru:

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

Pēc tam, kad lietotne darbojas:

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

## Īpašības un metodes

| Nosaukums | Kas tas ir |
|---|---|
| `active_window` | Augšējais logs, kuram ir tastatūra; uz tukšas darbvirsmas `None`. Reaktīvs. |
| `open_windows` | Logi to atvēršanas secībā, kortežs, ko aizstāj, kad kāds logs tiek atvērts vai aizvērts. Reaktīvs: piesaistiet tam, lai tos uzskaitītu. |
| `open(window)` | Novieto logu virspusē, piešķir tam numuru un dod tam tastatūru. |
| `activate(window)` | Paceļ logu un atdod tam vadīklu, kurai pēdējai bija tā tastatūra. |
| `close_window(window)` | Noņem logu; tiek aktivizēts nākamais, un numuri saslēdzas. |
| `windows()` | Logi no apakšas uz augšu. |
| `window_numbered(n)` | Logs ar numuru *n*, ja tāds ir. |
| `next_window()`, `previous_window()` | Aktivizē nākamo vai iepriekšējo logu. |
| `tile()`, `cascade()`, `close_all()` | DOS Navigator *Logs > Blakus*, *Kaskāde* un *Aizvērt visus*. |

## Notikumi un taustiņi

| Notikums | Kad |
|---|---|
| `OpenedEvent` | Logs tika atvērts, kamēr lietotne darbojas. |
| `EmptiedEvent` | Tika aizvērts pēdējais logs. |

| Taustiņš | Ko tas dara |
|---|---|
| Ctrl+F5 | Maina aktīvā loga izmēru vai vietu |
| Alt+Z | Palielina aktīvo logu |
| F9, Shift+F9 | Nākamais vai iepriekšējais logs |
| Ctrl+F4 | Aizver aktīvo logu |
| Alt+0, Win+0 | Logu saraksts |
| Win+1 .. Win+9, Alt+Shift+F1 .. F9 | Logs ar šo numuru |

Taustiņi nonāk līdz darbvirsmai pēc aktīvā loga bērniem, tāpēc logs kādu var paņemt sev.

## Skatīt arī

- [`Desktop` bibliotēkas rokasgrāmatā](../../../reference/navml/widgets/desktop/desktop.md#desktop)
- [Window](window.md), [WindowList](window-list.md), [WindowStrip](window-strip.md),
  [WindowManagerDialog](window-manager-dialog.md)
- [Logi un izvēlnes](../10-windows-and-menus.md)
