<!-- source: 2693d2f09389 -->
# Timer

Un giny invisible que llança un `TimerEvent` cada `interval` mil·lisegons, perquè allò on és el gestioni com a
`on_timer`. No pinta res ni ocupa espai: poseu-lo en un arbre i fa tic-tac mentre està muntat.

![Un quadre de diàleg que diu que es tanca en 10 segons, amb el text mantingut al dia per un temporitzador](../../en/widgets/shots/timer.svg)

## En marcatge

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

El temporitzador canvia una propietat, i el text vinculat a ella la segueix. Una línia `on_timer:` en marcatge és una
sentència que s'executa a cada tic; per anomenar un mètode en lloc d'això, doneu un `id` al temporitzador i escriviu
`on_<id>_timer` a la meitat escrita a mà.

## En Python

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

Un `TimerEvent` va cap enfora des del temporitzador com qualsevol esdeveniment emès, de manera que el rep el giny més
proper que tingui `on_timer`; retorneu `True` per dir que està gestionat. Un tic s'entrega a través de la cua
d'esdeveniments, de manera que el gestor s'executa en un lot com el d'una tecla, i el que canvia es pinta al
fotograma següent.

## Propietats

| Propietat | Per defecte | Què és |
|---|---|---|
| `interval` | `1000` | Mil·lisegons entre esdeveniments. `0` o menys l'atura; un canvi torna a començar el compte. |

| Esdeveniment | Gestor | Què porta |
|---|---|---|
| `TimerEvent` | `on_timer` | Res. |

Només compta mentre està muntat: des que entra en un arbre viu, o des que s'inicia l'aplicació per a un arbre muntat
abans, fins que se'n treu. Tornar-lo a posar comença un compte nou. El seu rellotge és el `call_every` de l'aplicació;
feu-lo servir directament per a una repetició que no necessita cap giny.

## Vegeu també

- [`Timer` a la referència de la biblioteca](../../../reference/navml/widgets/timer/timer.md#timer)
- [Spinner](spinner.md), que gira amb el mateix rellotge
- [Esdeveniments, ordres i tecles](../05-events-commands-keys.md) per veure com viatja un esdeveniment emès
