<!-- source: 579f523063ca -->
# GridLayout

Lapset yhtä suurissa soluissa, kiinteä määrä sarakkeita leveä, täytettynä rivi kerrallaan. Se ei itse piirrä mitään:
se vain sijoittaa lapsensa, joten tässä se näytetään pitämässä painikkeista koottua näppäimistöä valintaikkunassa.

![Valintaikkuna, jossa on yhdeksän painiketta kolme kertaa kolme -ruudukossa](../../en/widgets/shots/grid-layout.svg)

## Merkintäkielellä

Lapsille ei anneta `x`:ää, `y`:tä eikä kokoa: asettelu antaa kullekin solun. Itse asettelu sijoitetaan kuten mikä
tahansa muu valintaikkunan lapsi.

```nml
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.layout.grid_layout import GridLayout

#: A keypad.
KeypadDialog(Dialog):
    modal_width: 34
    modal_height: 14
    title: "Keypad"
    buttons: "ok"

    GridLayout:
        id: keys
        x: 2
        y: 2
        width: 30
        height: 8
        columns: 3
        spacing: 1

        Button:
            text: "~7~"
        Button:
            text: "~8~"
        Button:
            text: "~9~"
        Button:
            text: "~4~"
        Button:
            text: "~5~"
        Button:
            text: "~6~"
        Button:
            text: "~1~"
        Button:
            text: "~2~"
        Button:
            text: "~3~"
```

## Pythonilla

<!-- shot: 40x16 -->
```python
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.layout.grid_layout import GridLayout


def example() -> Dialog:
    dialog = Dialog(title="Keypad", buttons="ok", modal_width=34, modal_height=14)
    keys = GridLayout(parent=dialog, x=2, y=2, width=30, height=8, columns=3, spacing=1)
    for digit in "789456123":
        Button(f"~{digit}~", parent=keys)
    return dialog
```

Myöhemmin lisätty lapsi (`keys.add(...)`) tai piilotettu lapsi (`button.visible = False`) järjestää muut uudelleen:
piilotettu lapsi ei saa solua.

## Ominaisuudet

| Ominaisuus | Oletus | Mikä se on |
|---|---|---|
| `columns` | `1` | Montako solua riville tulee. Rivejä on niin monta kuin näkyvät lapset tarvitsevat. |
| `spacing` | `0` | Tyhjät solut kahden sarakkeen ja kahden rivin välissä. |

Jokainen sarake on yhtä leveä kuin muut ja jokainen rivi yhtä korkea; jaosta yli jäävät solut menevät viimeisille
sarakkeille ja riveille. Solujen yhdistämistä ja sarakekohtaisia kokoja ei ole, ja lasten `basis`- ja `grow`-vihjeet
jätetään huomiotta.

## Katso myös

- [`GridLayout` kirjastoviitteessä](../../../reference/navml/widgets/layout/grid_layout/grid_layout.md#gridlayout)
- [HorizontalLayout](horizontal-layout.md), [VerticalLayout](vertical-layout.md), [DockLayout](dock-layout.md),
  [StackLayout](stack-layout.md)
- [Valintaikkunat ja ohjausobjektit](../09-dialogs-and-controls.md#asettelut)
