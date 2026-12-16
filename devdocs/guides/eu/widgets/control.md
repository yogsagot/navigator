<!-- source: bb334b16b18d -->
# Control

Elkarrizketa-koadro batek teklatua jar diezaiokeen guztiaren oinarria: Turbo Vision-en ikuspegi fokugarria. `Control`
bat [Widget](widget.md) bat da: fokua hartzen du desgaituta ez badago, bere `~X~` letrari erantzuten dio, eta
deklaratutako propietateak eraikitzailearen gako-hitzezko argumentu gisa hartzen ditu. Egin azpiklase bat liburutegiak
ez duen kontrol baterako.

![Kopurua urratsez aldatzeko kontrol bat, Control-en gainean eraikia, eta OK botoia dituen elkarrizketa-koadroa](../../en/widgets/shots/control.svg)

## Markaketan

Kontrol baten markaketa-erdiak zer daukan deklaratzen du; nola margotzen den eta teklek zer egiten duten eskuz
idatzitako erdiari dagokio (`stepper.py`, `stepper.nml` fitxategiaren ondoan):

```nml
from navml.widgets.dialog.control import Control

#: A number changed with the arrows, between two bounds.
Stepper(Control):
    class default_height: 1

    #: The caption, with its ~letter~.
    property text: ""
    property value: 1
    property minimum: 0
    property maximum: 99
```

Elkarrizketa-koadro batean jarrita, beste edozein kontrol bezalakoa da: `Stepper:` `text: "~Q~uantity"` eta `value: 3`
balioekin, eta elkarrizketa-koadroaren Tab ordenak, bere letrak eta `disabled` propietateak berehala funtzionatzen dute.

## Pythonen

<!-- shot: 40x10 -->
```python
from navkit.events import KeyEvent
from navkit.reactive import reactive
from navkit.screen import Surface
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.control import Control
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import draw_caption


class Stepper(Control):
    """A number changed with the arrows, between two bounds."""

    text: str = reactive("")
    value: int = reactive(1)
    minimum: int = reactive(0)
    maximum: int = reactive(99)

    parts = ("shortcut", "value")
    default_height = 1

    def render(self, surface: Surface) -> None:
        surface.fill(0, 0, self.width, self.height, " ", self.style)
        used = draw_caption(surface, 0, 0, self.text, self.style, self.part_style("shortcut"))
        surface.draw_text(used + 1, 0, f" ◄ {self.value:>2} ► ", self.part_style("value"))

    async def on_key(self, event: KeyEvent) -> bool:
        if self.inert:
            return False
        if event.key in ("left", "-"):
            self.value = max(self.minimum, self.value - 1)
        elif event.key in ("right", "plus"):
            self.value = min(self.maximum, self.value + 1)
        else:
            return False
        return True


def example() -> Dialog:
    dialog = Dialog(title="Order", buttons="none", modal_width=34, modal_height=8)
    Stepper(parent=dialog, x=3, y=2, width=24, text="~Q~uantity", value=3, maximum=10)
    Button("~O~K", parent=dialog, x=11, y=4, width=10, height=2, default=True)
    return dialog
```

`take_declared` da `Stepper(value=3)` funtzionarazten duena: klaseak deklaratzen duen balio erreaktibo bakoitza
gako-hitzezko argumentu bat da. Elkarrizketa-koadroaren lehen kontrolak hartzen du teklatua; horregatik ageri da
irudian urrats-kontrola fokuarekin.

Estilo-orri batek bere klase-izenaren, zatien eta egoeren bidez ematen dio estiloa (gaiaren aldagaiek
elkarrizketa-koadroaren itxuran mantentzen dute):

```nss
Stepper                  { fg: $dialog-label-normal-fg; bg: $dialog-label-normal-bg }
Stepper::shortcut        { fg: $dialog-label-shortcut-fg }
Stepper::value           { fg: $dialog-input-normal-fg; bg: $dialog-input-normal-bg }
Stepper:focused::value   { fg: $dialog-input-selected-fg; bg: $dialog-input-selected-bg }
```

## Widget klaseari gehitzen diona

| Izena | Zer den |
|---|---|
| `accepts_focus` | Klase-atributua: gaituta egonez gero teklatua hartuko lukeen. `False` [Label](label.md) batentzat. |
| `disabled` | Tab ordenatik ateratzen du eta grisez jartzen du; `inert` egia da bera edo arbaso bat desgaituta dagoen bitartean. |
| `can_focus` | `accepts_focus and not inert` balioari lotua: irakurri, ez esleitu. |
| `key` | Zer editatzen duen, izenez, kontrolak horren bidez hasieratu eta biltzen dituen orri batentzat. |
| `shortcut` | Kalkulatua: bere `text` testuaren `~letter~` letra, minuskulaz, edo `""`. |
| `shortcut_match(letter)` | Letra orain heltzen zaion. |
| `activate(letter)` | Letrak zer egiten duen: fokua ematea, azpiklase batek besterik esaten ez badu (botoi bat sakatu egiten da). |
| `on_mouse_click` | Ezkerreko sakatze batean fokua ematen du, eta ez du ezer bereganatzen: deitu lehenik gainidazketa batetik. |

`parse_shortcut("~O~K")` deiak `("OK", 0, "o")` ematen du; `shortcut_runs` eta `draw_caption` funtzioek etiketa bat
bere letra nabarmenduarekin margotzen dute dei bakar batean.

## Ikusi hauek ere

- [`Control` liburutegiaren erreferentzian](../../../reference/navml/widgets/dialog/control/control.md#control)
- [Cluster](cluster.md), kontrol-laukien eta aukera-botoien atzean dagoen kontrola
- [Widget](widget.md), eta [Elkarrizketa-koadroak](../09-dialogs-and-controls.md)
