<!-- source: c05477d6bb32 -->
# Button

Sakatu daitekeen koadroa, etiketa erdiratua eta bloke-erdiko itzala dituena: Turbo Vision-en `TButton`, DOS Navigator-ek marrazten duen bezala. `►` eta `◄` ikurrek Enter-ek sakatuko lukeen botoia markatzen dute. Sakatzean, bere `command` komandoa eskatzen du, edo klik-gertaera bat igortzen du.

![Elkarrizketa-koadro bat, eremu baten ondoan Browse botoia duena, OK eta Cancel botoien gainean](../../en/widgets/shots/button.svg)

## Markaketan

```nml
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.field import Field

#: Pick a directory to copy into.
TargetDialog(Dialog):
    modal_width: 50
    modal_height: 10
    title: "Copy"

    Field:
        id: target
        y: 2
        anchors:
            left: 2
            right: 2
        label_text: "~T~o"
        label_width: 4

    Button:
        id: browse
        x: 2
        y: 4
        width: 14
        height: 2
        text: "~B~rowse..."
        on_click: root.close("browse")
```

Botoi batek bi errenkadako altuera du (aurpegia eta itzala), eta aurpegia baino zutabe bat zabalagoa da. `on_click:` lerro bakarreko kudeatzailea da; lerrorik gabe, `id` bat duen haur baten gaineko klika Python erdira iristen da `on_<id>_click` gisa:

```python
from navkit.events import Event
from navml.widgets.dialog.dialog import Dialog


class TargetDialog(Dialog):
    async def on_browse_click(self, event: Event) -> bool:
        self.target.value = "/srv/backup/"
        return True
```

## Pythonen

<!-- shot: 56x12 -->
```python
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.field import Field


def example() -> Dialog:
    dialog = Dialog(title="Copy", modal_width=50, modal_height=10)
    target = Field(parent=dialog, x=2, y=2, width=46, label_text="~T~o", label_width=4)
    target.value = "/srv/backup/"
    Button("~B~rowse...", parent=dialog, x=2, y=4, width=14, height=2)
    return dialog
```

Klik-gertaera igorri beharrean komando bat exekutatzen duen botoiak `command=` gisa hartzen du: komando-klase bat edo instantzia bat, tekla batek edo menu-sarrera batek eskatuko lukeen bezala eskatua.

## Propietateak

| Propietatea | Lehenetsia | Zer den |
|---|---|---|
| `text` | `""` | Etiketa, hura sakatzen duen letra markatzen duen `~A~` zati bakarrarekin. |
| `default` | `False` | Enter-ek botoi hau elkarrizketa-koadroaren edozein lekutatik sakatzen duen ala ez. Bat elkarrizketa-koadro bakoitzeko. |
| `command` | `None` | Sakatzean eskatu beharreko komando-klasea edo instantzia; `None` denean, klik-gertaera igortzen da horren ordez. |
| `flat` | `False` | Itzalik gabe marraztua, aurpegiak laukizuzena betetzen duela: lerro baten ondoko errenkada bakarreko botoi txiki bat. |
| `down` | `False` | Sakatuta marrazten den ala ez: saguaren azpian edo Space-ren azpian eutsia. |

## Gertaerak eta teklak

| Gertaera | Noiz |
|---|---|
| `ClickEvent` (`on_click`) | Enter, Space, bere Alt+letra edo klik batek sakatzen duenean, eta `command` komandorik ez duenean |

| Tekla | Zer egiten duen |
|---|---|
| Enter, Space | Sakatu; Space askatzean egiten du klik |
| Alt+letra | Teklatua hartu eta sakatu, elkarrizketa-koadroaren edozein lekutatik |
| Left, Up, Right, Down | Teklatua errenkadako ondoko botoira |

Klika saguaren botoia haren gainean askatzen denean gertatzen da. Bere aholkuak hura sakatzen duten teklak izendatzen ditu.

## Ikusi hauek ere

- [`Button` liburutegiaren erreferentzian](../../../reference/navml/widgets/dialog/button/button.md#button)
- [ButtonRow](button-row.md), [Dialog](dialog.md)
- [Elkarrizketa-koadroak eta kontrolak](../09-dialogs-and-controls.md), [Gertaerak, komandoak eta teklak](../05-events-commands-keys.md)
