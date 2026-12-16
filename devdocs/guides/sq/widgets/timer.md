<!-- source: 2693d2f09389 -->
# Timer

Një widget i padukshëm që ngre një `TimerEvent` çdo `interval` milisekonda, që ta trajtojë si `on_timer` ai ku ndodhet. Nuk vizaton asgjë dhe nuk zë vend: vendoseni në një pemë dhe ai tik-takon ndërsa është i montuar.

![Një kuti dialogu që thotë se mbyllet pas 10 sekondash, me tekstin e mbajtur të përditësuar nga një kohëmatës](../../en/widgets/shots/timer.svg)

## Në shënjim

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

Kohëmatësi ndryshon një veti, dhe teksti i lidhur me të e ndjek. Një rresht `on_timer:` në shënjim është një urdhër që ekzekutohet në çdo tik; për të emërtuar një metodë në vend të tij, jepini kohëmatësit një `id` dhe shkruani `on_<id>_timer` në gjysmën e shkruar me dorë.

## Në Python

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

Një `TimerEvent` shkon nga kohëmatësi drejt jashtë si çdo ngjarje e lëshuar, kështu që e merr widget-i më i afërt me `on_timer`; ktheni `True` për të thënë se është trajtuar. Një tik dorëzohet përmes radhës së ngjarjeve, kështu që trajtuesi ekzekutohet në një paketë si ai i një tasti, dhe ajo që ndryshon vizatohet në kuadrin e radhës.

## Vetitë

| Vetia | Parazgjedhja | Çfarë është |
|---|---|---|
| `interval` | `1000` | Milisekondat mes ngjarjeve. `0` ose më pak e ndalon; një ndryshim e nis numërimin nga e para. |

| Ngjarja | Trajtuesi | Çfarë mbart |
|---|---|---|
| `TimerEvent` | `on_timer` | Asgjë. |

Numëron vetëm ndërsa është i montuar: nga çasti kur hyn në një pemë të gjallë, ose nga nisja e aplikacionit për një pemë të montuar më parë, derisa të hiqet. Vendosja e tij sërish nis një numërim të ri. Ora e tij është `call_every` i aplikacionit; përdoreni atë drejtpërdrejt për një përsëritje që nuk ka nevojë për widget.

## Shihni edhe

- [`Timer` në referencën e bibliotekës](../../../reference/navml/widgets/timer/timer.md#timer)
- [Spinner](spinner.md), që rrotullohet me të njëjtën orë
- [Ngjarjet, komandat dhe tastet](../05-events-commands-keys.md), për mënyrën si udhëton një ngjarje e lëshuar
