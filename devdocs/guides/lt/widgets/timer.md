<!-- source: 2693d2f09389 -->
# Timer

Nematomas valdiklis, kas `interval` milisekundžių keliantis `TimerEvent`, kurį tai, kame jis yra, apdoroja kaip
`on_timer`. Jis nieko nepiešia ir neužima vietos: įdėkite jį į medį, ir jis tiksės, kol bus prijungtas.

![Dialogo langas, sakantis, kad užsidarys po 10 sekundžių; jo tekstą atnaujina laikmatis](../../en/widgets/shots/timer.svg)

## Žymėjime

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText
from navml.widgets.timer import Timer

#: Says it is closing, and counts down to it.
ClosingSoon(Dialog):
    modal_width: 36
    modal_height: 8
    title: "Update"
    buttons: "ok"

    #: Seconds before it goes.
    property left: 10

    StaticText:
        y: 2
        anchors:
            left: 2
            right: 2
        align: "center"
        text: "Closing in %d seconds" % root.left

    Timer:
        interval: 1000
        on_timer: root.left = max(0, root.left - 1)
```

Laikmatis keičia savybę, o su ja susietas tekstas seka paskui. Eilutė `on_timer:` žymėjime yra sakinys, vykdomas
kiekvieno tiksėjimo metu; norėdami vietoj to nurodyti metodą, suteikite laikmačiui `id` ir ranka rašytoje pusėje
parašykite `on_<id>_timer`.

## Python kalba

<!-- shot: 42x10 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText
from navml.widgets.timer import Timer


class ClosingSoon(Dialog):
    def __init__(self, seconds: int = 10, **kwargs):
        super().__init__(title="Update", buttons="ok", modal_width=36, modal_height=8, **kwargs)
        self.left = seconds
        self.line = StaticText(parent=self, x=2, y=2, width=32, align="center")
        self.timer = Timer(parent=self)
        self.show()

    def show(self) -> None:
        self.line.text = f"Closing in {self.left} seconds"

    async def on_timer(self, event) -> bool:
        self.left = max(0, self.left - 1)
        self.show()
        return True


def example() -> ClosingSoon:
    return ClosingSoon()
```

`TimerEvent` keliauja iš laikmačio į išorę kaip bet kuris siunčiamas įvykis, todėl jį gauna artimiausias valdiklis su
`on_timer`; grąžinkite `True`, kad pasakytumėte, jog jis apdorotas. Tiksėjimas pristatomas per įvykių eilę, todėl
apdorojimo funkcija vykdoma pakete kaip klavišo, o tai, ką ji pakeičia, nupiešiama kitame kadre.

## Savybės

| Savybė | Numatytoji reikšmė | Kas tai yra |
|---|---|---|
| `interval` | `1000` | Milisekundės tarp įvykių. `0` ar mažiau jį sustabdo; pakeitimas pradeda skaičiavimą iš naujo. |

| Įvykis | Apdorojimo funkcija | Ką neša |
|---|---|---|
| `TimerEvent` | `on_timer` | Nieko. |

Jis skaičiuoja tik būdamas prijungtas: nuo to, kai prisijungia prie gyvo medžio, arba, jei medis prijungtas anksčiau,
nuo programos paleidimo, iki tol, kol pašalinamas. Įdėjus jį atgal skaičiavimas pradedamas iš naujo. Jo laikrodis yra
programos `call_every`; kartojimui, kuriam nereikia valdiklio, naudokite jį tiesiogiai.

## Taip pat žr.

- [`Timer` bibliotekos žinyne](../../../reference/navml/widgets/timer/timer.md#timer)
- [Spinner](spinner.md), kuris sukasi pagal tą patį laikrodį
- [Įvykiai, komandos ir klavišai](../05-events-commands-keys.md) apie tai, kaip keliauja siunčiamas įvykis
