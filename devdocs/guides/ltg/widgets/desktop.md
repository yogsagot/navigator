<!-- source: 1c0cf3dcafd1 -->
# Desktop

Slānis, iz kura dzeivoj lūgi: Turbo Vision `TDeskTop`, bez juo fona. Jis glabuoj lūgu seceibu (viersejam ir tastatura), numerej jūs nu 1 da 9 i izpylda lūgu komandys: palelynuošona, nuokamais, aiztaiseišona, izkluošona blokūs, kaskade, saroksts. Dorbavērsma pati nikuo nazeimej, tuo ka vyss, kas ir aiz juos, radzams storp lūgim; ite tys ir DOS Navigator dorbavērsmys raksts.

![Divi puorsaklojūši lūgi iz dorbavērsmys, ūtrais viersā i aktivs](../../en/widgets/shots/desktop.svg)

## Īzeimēšonā

Lūgi, deklarāti kai dorbavērsmys bārni, ir iz juos nu paša suokuma, numerāti piec kuorteibys; pādejais ir viersā. Jūs taisnstyuri ir stuovūklis, kū maina lītuotuojs, tuo ka jūs dūd ar `=`, nikod napīsaistūt.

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

Nūlicit dorbavērsmu tur, kur lūgi dreikst īt, parostai aizpyldūt jūslu storp izvieļnis joslu i taustenu joslu; juos lelumu pīsaista tys, kurs jū nūlik, i kotrs lūgs, kod jei sarūk, teik atvylkts atpakaļ iz juos.

## Python kodā

`open()` pīlik lūgu viersā, dūd jam numeru i tastaturu:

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

Piečuok, kod lītuotne dorbojās:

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

## Eipašeibys i metodys

| Vuords | Kas tys ir |
|---|---|
| `active_window` | Viersejais lūgs, kuram ir tastatura; `None` tukšā dorbavērsmā. Reaktivs. |
| `open_windows` | Lūgi tymā seceibā, kurā jī atguoja, kortežs, kū aizvītoj, kod kaids lūgs atsaver voi aizsaver. Reaktivs: pīsaistit jam, kab jūs uzskaiteitu. |
| `open(window)` | Nūlikt lūgu viersā, dūt jam numeru i tastaturu. |
| `activate(window)` | Pacelt lūgu i atdūt jam vadeiklu, kurai pādejai beja juo tastatura. |
| `close_window(window)` | Nūjimt lūgu; nuokamais teik aktivizāts, i numeri sabīdās. |
| `windows()` | Lūgi, nu zamuokuo da viersejuo. |
| `window_numbered(n)` | Lūgs ar numeru *n*, ka taids ir. |
| `next_window()`, `previous_window()` | Aktivizēt nuokamū voi īprīkšejū lūgu. |
| `tile()`, `cascade()`, `close_all()` | DOS Navigator *Lūgs > Blokus*, *Kaskade* i *Aiztaiseit vysus*. |

## Nūtykumi i tausteni

| Nūtykums | Kod |
|---|---|
| `OpenedEvent` | Lūgs attaiseits, kod lītuotne dorbojās. |
| `EmptiedEvent` | Aiztaiseits pādejais lūgs. |

| Tausteņs | Kū dora |
|---|---|
| Ctrl+F5 | Maina aktivuo lūga lelumu voi jū puorvītoj |
| Alt+Z | Palelynoj aktivū lūgu |
| F9, Shift+F9 | Nuokamais voi īprīkšejais lūgs |
| Ctrl+F4 | Aiztaisa aktivū lūgu |
| Alt+0, Win+0 | Lūgu saroksts |
| Win+1 .. Win+9, Alt+Shift+F1 .. F9 | Lūgs ar itū numeru |

Tausteni nūīt da dorbavērsmys piec aktivuo lūga pošu bārnu, tuo ka lūgs var kaidu pajimt sev.

## Verīs ari

- [`Desktop` bibliotekys rūkysgruomotā](../../../reference/navml/widgets/desktop/desktop.md#desktop)
- [Window](window.md), [WindowList](window-list.md), [WindowStrip](window-strip.md), [WindowManagerDialog](window-manager-dialog.md)
- [Lūgi i izvieļnis](../10-windows-and-menus.md)
