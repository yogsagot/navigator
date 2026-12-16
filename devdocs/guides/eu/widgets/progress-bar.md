<!-- source: 78e589ee2582 -->
# ProgressBar

Lana egin ahala betetzen den barra: `value` `total` balioaren gainean, DOS Navigator-en aurrerapen-barraren karaktereekin marraztua, `█` egindako zatiarentzat eta `▒` gainerakoarentzat. Kokatzen duenak esaten duen bezain luzea da; alboko ehunekoa edo zenbaketa zuk idatzi behar duzu.

![Fitxategiak kopiatzen ari den elkarrizketa-koadroa: barra bost zatitik bitan beteta eta azpian % 40](../../en/widgets/shots/progress-bar.svg)

## Markaketan

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText
from navml.widgets.progress_bar import ProgressBar

#: How far a copy has got.
CopyProgress(Dialog):
    modal_width: 40
    modal_height: 8
    title: "Copying"
    buttons: "none"

    #: Bytes copied so far, and how many there are.
    property done: 0
    property size: 0

    StaticText:
        y: 2
        anchors:
            left: 2
            right: 2
        text: "readme.txt"

    ProgressBar:
        id: bar
        y: 4
        anchors:
            left: 2
            right: 2
        value: root.done
        total: root.size

    StaticText:
        y: 5
        anchors:
            left: 2
            right: 2
        align: "center"
        text: "%d%%" % bar.percent
```

Lotu `value` eta `total` lana zenbatzen duenari; barra berriro margotzen da bietako bat aldatzen den bakoitzean.

## Pythonen

<!-- shot: 46x12 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText
from navml.widgets.progress_bar import ProgressBar


def example() -> Dialog:
    dialog = Dialog(title="Copying", buttons="none", modal_width=40, modal_height=8)
    StaticText(parent=dialog, x=2, y=2, width=36, text="readme.txt")
    bar = ProgressBar(parent=dialog, x=2, y=4, width=36)
    bar.total = 2_000_000                     # its own values are assigned, not passed
    bar.value = 800_000                       # from the worker's progress, as it goes
    StaticText(parent=dialog, x=2, y=5, width=36, align="center", text=f"{bar.percent}%")
    return dialog
```

Hari batean egindako lanak eremu arruntetara jakinarazten du; kopiatu horiek `value` propietatera begiztan (tenporizadore batekin edo bidalitako gertaera batekin), inoiz ez haritik bertatik.

## Propietateak

| Propietatea | Lehenetsia | Zer den |
|---|---|---|
| `value` | `0` | Lana zenbateraino iritsi den. |
| `total` | `0` | Zenbateraino doan. `0` edo gutxiago barruan ezer ez duen lana da, eginda bezala erakusten dena. |
| `fraction` | kalkulatua | Zenbat egin den, 0tik 1era. |
| `percent` | kalkulatua | Ehuneko osoa, beherantz biribildua: 100 amaitutakoan bakarrik. |

| Estilo-propietatea | Lehenetsia | Zer den |
|---|---|---|
| `chars` | `dos` | Karaktereak: `dos` (`█▒`) edo `ascii` (`#.`). |
| `::done` zatia | widgetaren estiloa | Egindako zatia, estilo-orri batek gainerakotik bereiz koloreztatu dezan. |

Haren altuera lehenetsia errenkada bat da. Bere `tooltip` propietaterik ez badu, sagua haren gainean geldi uzteak zehazki erakusten du zenbat egin den, zenbatetik eta zenbat gelditzen den.

## Ikusi hauek ere

- [`ProgressBar` liburutegiaren erreferentzian](../../../reference/navml/widgets/progress_bar/progress_bar.md#progressbar)
- [Spinner](spinner.md), amaiera noiz izango den ezin esan daitekeen lanerako
- [Gertaera-begizta](../02-event-loop.md), hari batetik jakinarazteko
