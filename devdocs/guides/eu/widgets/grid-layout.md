<!-- source: 579f523063ca -->
# GridLayout

Haurrak gelaxka berdinetan, zutabe-kopuru finko batekoa zabaleran, errenkadaz errenkada beteta. Berak ez du ezer
margotzen: haurrak kokatu baino ez ditu egiten; horregatik ageri da hemen elkarrizketa-koadro batean botoi-teklatu bat
daukala.

![Bederatzi botoi hiru aldiz hiruko sare batean dituen elkarrizketa-koadroa](../../en/widgets/shots/grid-layout.svg)

## Markaketan

Haurrek ez dute `x`, `y` edo tamainarik hartzen: antolamenduak gelaxka bat ematen dio bakoitzari. Antolamendua bera
elkarrizketa-koadroaren beste edozein haur bezala kokatzen da.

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

## Pythonen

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

Geroago gehitutako haur batek (`keys.add(...)`) edo ezkutatutako batek (`button.visible = False`) gainerakoak
berrantolatzen ditu: haur ezkutatu batek ez du gelaxkarik hartzen.

## Propietateak

| Propietatea | Lehenetsia | Zer den |
|---|---|---|
| `columns` | `1` | Errenkada bateko gelaxka-kopurua. Haur ikusgaiek behar adina errenkada daude. |
| `spacing` | `0` | Bi zutaberen eta bi errenkadaren arteko gelaxka hutsak. |

Zutabe guztiak berdin zabalak dira eta errenkada guztiak berdin altuak; zatiketak soberan uzten dituen gelaxkak azken
zutabe eta errenkadei dagozkie. Ez dago gelaxka-hedapenik ezta zutabe bakoitzeko tamainarik ere, eta haurren `basis`
eta `grow` estilo-aholkuei ez zaie jaramonik egiten.

## Ikusi hauek ere

- [`GridLayout` liburutegiaren erreferentzian](../../../reference/navml/widgets/layout/grid_layout/grid_layout.md#gridlayout)
- [HorizontalLayout](horizontal-layout.md), [VerticalLayout](vertical-layout.md), [DockLayout](dock-layout.md),
  [StackLayout](stack-layout.md)
- [Elkarrizketa-koadroak eta kontrolak](../09-dialogs-and-controls.md#antolamenduak)
