<!-- source: ca0c83f4b971 -->
# StaticText

Egokitzen den eta inoiz teklatua hartzen ez duen testu-bloke bat: Turbo Vision-en `TStaticText`. Elkarrizketa-koadroaren beraren hitzak horretan jartzen dira. Kontrol bati dagokion eta hari fokua ematen dion etiketa bat [Label](label.md) bat da horren ordez.

![Testu estatikoa elkarrizketa-koadro batean: lerro anitzetan egokitutako paragrafo bat eta lerro erdiratu bat](../../en/widgets/shots/static-text.svg)

## Markaketan

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText

#: Say what the program is.
AboutDialog(Dialog):
    modal_width: 46
    modal_height: 12
    title: "About"
    buttons: "ok"

    StaticText:
        x: 2
        y: 2
        height: 3
        anchors:
            right: 2
        wrap: True
        text: "A two-panel file manager for POSIX terminals, in the manner of DOS Navigator."

    StaticText:
        x: 2
        y: 6
        anchors:
            right: 2
        align: "center"
        links: True
        text: "https://github.com/yogsagot/navigator"
```

`StaticText` errenkada bateko altuera du, bestelakorik esaten ez badu: eman `height` bat lerro anitzetan egokitzen den testuarentzat.

## Pythonen

<!-- shot: 52x14 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText


def example() -> Dialog:
    dialog = Dialog(title="About", buttons="ok", modal_width=46, modal_height=12)
    StaticText(parent=dialog, x=2, y=2, width=42, height=3, wrap=True,
               text="A two-panel file manager for POSIX terminals, in the manner of DOS Navigator.")
    StaticText(parent=dialog, x=2, y=6, width=42, align="center", links=True,
               text="https://github.com/yogsagot/navigator")
    return dialog
```

Aldatu esaten duena `text` esleituz; berriro margotzen da.

## Propietateak

| Propietatea | Lehenetsia | Zer den |
|---|---|---|
| `text` | `""` | Testua. Lerro-jauziak eta `~A~` zati bat izan ditzake, lasterbidearen kolorean margotua. |
| `align` | `"left"` | `left`, `center` edo `right`, lerro bakoitzerako bereiz. |
| `wrap` | `False` | Widgeta baino luzeagoa den lerroa hurrengo lerrora eramaten du; desaktibatuta, lerroa moztu egiten da. |
| `links` | `False` | Testuko `http://` edo `https://` helbide bat terminalak ireki dezakeen hiperesteka gisa idazten du. |

## Ikusi hauek ere

- [`StaticText` liburutegiaren erreferentzian](../../../reference/navml/widgets/dialog/static_text/static_text.md#statictext)
- [Label](label.md), [Button](button.md)
- [Elkarrizketa-koadroak eta kontrolak](../09-dialogs-and-controls.md)
