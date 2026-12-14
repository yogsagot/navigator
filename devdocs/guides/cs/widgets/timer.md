<!-- source: 2693d2f09389 -->
# Timer

Neviditelný widget, který každých `interval` milisekund vyvolá `TimerEvent`, aby jej to, v čem je umístěn, obsloužilo
jako `on_timer`. Nic nekreslí a nezabírá místo: vložte jej do stromu a tiká, dokud je připojený.

![Dialogové okno oznamující, že se zavře za 10 sekund, jehož text udržuje časovač](../../en/widgets/shots/timer.svg)

## Ve značkování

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

Časovač mění vlastnost a text na ni navázaný ji následuje. Řádek `on_timer:` ve značkování je příkaz spouštěný při
každém tiknutí; chcete-li místo toho jmenovat metodu, dejte časovači `id` a v ručně psané polovině napište
`on_<id>_timer`.

## V Pythonu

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

`TimerEvent` putuje od časovače ven jako každá vyslaná událost, takže ji dostane nejbližší widget s `on_timer`;
vraťte `True`, abyste řekli, že je obsloužena. Tiknutí se doručuje frontou událostí, takže obsluha běží v dávce jako
obsluha klávesy a to, co změní, se vykreslí v dalším snímku.

## Vlastnosti

| Vlastnost | Výchozí | Co to je |
|---|---|---|
| `interval` | `1000` | Milisekundy mezi událostmi. `0` nebo méně jej zastaví; změna začne počítat znovu. |

| Událost | Obsluha | Nese |
|---|---|---|
| `TimerEvent` | `on_timer` | Nic. |

Počítá, jen dokud je připojený: od chvíle, kdy se připojí k živému stromu, nebo od startu aplikace u stromu
připojeného dřív, dokud není odebrán. Vrácení zpět začne počítat nanovo. Jeho hodinami je `call_every` aplikace;
pro opakování, které žádný widget nepotřebuje, použijte to přímo.

## Viz také

- [`Timer` v referenční příručce knihovny](../../../reference/navml/widgets/timer/timer.md#timer)
- [Spinner](spinner.md), který se točí podle stejných hodin
- [Události, příkazy a klávesy](../05-events-commands-keys.md), jak putuje vyslaná událost
