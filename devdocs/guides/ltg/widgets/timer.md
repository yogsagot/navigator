<!-- source: 2693d2f09389 -->
# Timer

Naradzams lūgreiks, kurs kotras `interval` milisekundis izraisa `TimerEvent`, kab tys, kurā jis atsarūn, tū apstruoduotu kai `on_timer`. Jis nikuo nazeimej i naaizjem vītys: līcit jū kūkā, i jis tikšķ, kamer ir pīmontāts.

![Dialogs, kurs soka, ka aizasataiseis piec 10 sekundem, kura tekstu atjaunoj taimers](../../en/widgets/shots/timer.svg)

## Īzeimēšonā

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

Taimers maina eipašeibu, i teksts, kas ir pi juos pīsaisteits, sekoj. Rinda `on_timer:` īzeimēšonā ir izteikums, kū izpilda kotrā tikšķī; kab nūsauktu metodi, dūdit taimeram `id` i rokstit `on_<id>_timer` ar rūku raksteitajā pusē.

## Python kodā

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

`TimerEvent` īt nu taimera iz uoru taipat kai kotrs izsyuteits nūtykums, tuopēc jū daboj tyvuokais lūgreiks ar `on_timer`; atgrīzit `True`, kab pasaceitu, ka tys apstruoduots. Tikšķs teik nūgaduots caur nūtykumu rindu, tuopēc apstruoduotuojs iztak paketē taipat kai tausteņa, i tū, kū jis maina, zeimej nuokamajā kadrā.

## Eipašeibys

| Eipašeiba | Nūklusiejums | Kas tys ir |
|---|---|---|
| `interval` | `1000` | Milisekundis storp nūtykumim. `0` voi mozuok jū aptur; maiņa suoc skaiteišonu nu jauna. |

| Nūtykums | Apstruoduotuojs | Kū nas |
|---|---|---|
| `TimerEvent` | `on_timer` | Nikuo. |

Jis skaita tikai, kamer ir pīmontāts: nu tuo breiža, kod jis pīsavīnoj dzeivam kūkam, voi nu lītuotnis palaišonys, ja kūks pīmontāts agruok, da jū nūjem. Līkūt jū atpakaļ, skaiteišona suocās nu jauna. Juo pulksteņs ir lītuotnis `call_every`; lītojit tū tīši atkuortuojumam, kuram lūgreika navajag.

## Verīs ari

- [`Timer` bibliotekys rūkysgruomotā](../../../reference/navml/widgets/timer/timer.md#timer)
- [Spinner](spinner.md), kurs grīžās piec tuo poša pulksteņa
- [Nūtykumi, komandys i tausteni](../05-events-commands-keys.md) par tū, kai izsyuteits nūtykums ceļoj
