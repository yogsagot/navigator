<!-- source: 420e7b47ef62 -->
# StackLayout

Jokainen lapsi koko alueen päällä, yksi toisen päällä. Lasten järjestys on niiden pinoamisjärjestys: ensimmäinen
piirretään ensin. Asettelu ei itse piirrä mitään. Näytä yksi kerros kerrallaan sitomalla muiden `visible`; tässä
valintapainikkeet valitsevat, minkä luettelon pino näyttää.

![Valintaikkuna, jossa on kaksi valintapainiketta luettelon yläpuolella: pino näyttää luettelon, jonka ensimmäinen painike valitsee](../../en/widgets/shots/stack-layout.svg)

## Merkintäkielellä

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.list_viewer import ListViewer
from navml.widgets.dialog.radio_buttons import RadioButtons
from navml.widgets.layout.stack_layout import StackLayout

#: One list or the other, in the same place.
ViewDialog(Dialog):
    modal_width: 40
    modal_height: 14
    title: "View"
    buttons: "ok"

    RadioButtons:
        id: view
        x: 2
        y: 2
        width: 36
        height: 1
        items: ["~F~olders", "F~i~les"]

    StackLayout:
        x: 2
        y: 4
        width: 36
        height: 5

        ListViewer:
            items: ["bin", "docs", "src"]
            visible: view.value == 0

        ListViewer:
            items: ["LICENSE", "Makefile", "README.md"]
            visible: view.value == 1
```

## Pythonilla

`bind` on se, miksi merkintäkielen rivi kuten `visible: view.value == 0` käännetään:

<!-- shot: 46x16 -->
```python
from navkit.reactive import bind
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.list_viewer import ListViewer
from navml.widgets.dialog.radio_buttons import RadioButtons
from navml.widgets.layout.stack_layout import StackLayout


def example() -> Dialog:
    dialog = Dialog(title="View", buttons="ok", modal_width=40, modal_height=14)
    view = RadioButtons(parent=dialog, x=2, y=2, width=36, height=1, items=["~F~olders", "F~i~les"])
    stack = StackLayout(parent=dialog, x=2, y=4, width=36, height=5)
    folders = ListViewer(parent=stack, items=["bin", "docs", "src"])
    files = ListViewer(parent=stack, items=["LICENSE", "Makefile", "README.md"])
    folders.visible = bind(lambda w: view.value == 0)
    files.visible = bind(lambda w: view.value == 1)
    return dialog
```

Piilotettu kerros on pois piirrosta ja sarkainjärjestyksestä, joten näppäimistö tavoittaa aina vain näytetyn kerroksen.

## Ominaisuudet

Asettelulla ei ole omia ominaisuuksia, ja sen lasten `basis`- ja `grow`-vihjeet ohitetaan: kerroksella ei ole
osuutta pyydettävänä. Jokainen näkyvä lapsi saa asettelun koko suorakulmion.

## Katso myös

- [`StackLayout` kirjastoviitteessä](../../../reference/navml/widgets/layout/stack_layout/stack_layout.md#stacklayout)
- [TabView](tab-view.md), joka näyttää yhden sivun kerrallaan välilehtien takana
- [DockLayout](dock-layout.md), [GridLayout](grid-layout.md), [HorizontalLayout](horizontal-layout.md)
- [Reaktiiviset arvot](../04-reactive.md)
