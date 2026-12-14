<!-- source: 9c2100ae9b4a -->
# Tooltip

Ruutu, jossa widgetin `tooltip` näytetään: navkit nostaa sellaisen osoittimen viereen, kun hiiri on levännyt
widgetin päällä, jolla on vihje, ja poistaa sen seuraavasta syötteestä. Shift+F11 näyttää sen kohdan työkaluvihjeen,
jossa näppäimistö on, päätteelle, joka ei ilmoita levossa olevasta osoittimesta, ja sille, joka ei tartu hiireen.
Sinä annat tekstin; sovellus tekee ruudun.

![Valintaikkuna, jonka toinen valintaruutu on kohdistettuna ja sen työkaluvihje näkyy sen alla](../../en/widgets/shots/tooltip.svg)

## Merkintäkielellä

`tooltip` on jokaisen widgetin ominaisuus, joten se on yksi rivi siellä, missä widget esitellään:

```nml
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog

#: Copy's options, each explained by a tooltip.
CopyOptions(Dialog):
    modal_width: 40
    modal_height: 9
    title: "Copy"
    buttons: "ok"

    CheckBoxes:
        x: 3
        y: 2
        width: 34
        height: 2
        items: ["~K~eep dates", "Copy ~a~ccess rights"]
        tooltips: ["The copy gets the original's times", "Owner, group and mode as the original's"]
        tooltip: "How the copies are made"
```

Ryhmä ottaa yhden työkaluvihjeen kohtaa kohden (`tooltips`); kohta, jolla ei ole omaa, näyttää ryhmän oman
`tooltip`-arvon. Widget, jolla ei ole työkaluvihjettä, näyttää sen, mitä lähin vihjeellinen esivanhempi sanoo.

## Pythonilla

<!-- shot: 60x11 -->
```python
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog


def example() -> Dialog:
    dialog = Dialog(title="Copy", buttons="ok", modal_width=40, modal_height=9)
    options = CheckBoxes(parent=dialog, x=3, y=2, width=34, height=2,
                         items=["~K~eep dates", "Copy ~a~ccess rights"])
    options.tooltips = ["The copy gets the original's times", "Owner, group and mode as the original's"]
    options.tooltip = "How the copies are made"
    return dialog
```

Kuvassa Shift+F11 on painettu toisen valintaruudun kohdalla: `app.show_focus_tooltip()` tekee saman koodista.
Widget, joka piirtää useita asioita, vastaa paikan mukaan korvaamalla `tooltip_at(x, y)`-metodin ja kertoo
metodilla `tooltip_anchor()`, missä niistä näppäimistö on:

```python
from navkit.widget import Widget


class Ruler(Widget):
    def tooltip_at(self, x: int, y: int) -> str:
        return f"Column {x + 1}"

    def tooltip_anchor(self) -> tuple[int, int]:
        return (0, 0)
```

## Näppäimet työkaluvihjeessä

Tavallinen merkkijono näytetään sellaisenaan, tildeineen kaikkineen, joten polkua ei koskaan tarvitse escapoida.
Erota näppäin työkaluvihjeen `key`-värillä rakentamalla teksti funktiolla `with_keys`, joka tekee siitä
`Markup`-olion:

```python
from navkit.tooltip import lines, plain, with_keys

text = with_keys("Close the window", "Ctrl-F4")
assert plain(text) == "Close the window (Ctrl-F4)"
both = lines(text, "Nothing to close")      # a line each
assert plain(both) == "Close the window (Ctrl-F4)\nNothing to close"
```

## Ominaisuudet

| Missä tahansa widgetissä | Mikä se on |
|---|---|
| `tooltip` | Mitä sen päällä lepäävä hiiri näyttää; `""`, jos ei mitään. |
| `tooltip_passes` | Antaako se esivanhempiensa vastata, kun sillä ei ole omaa. Luettelon vierityspalkissa `False`. |
| `tooltip_at(x, y)` | Työkaluvihje sen omien koordinaattien pisteessä: `tooltip`, ellei korvattu. |
| `tooltip_anchor()` | Missä näppäimistö siinä on, Shift+F11:tä varten: tekstikohdistin, muuten kulma. |

| Sovelluksessa | Mikä se on |
|---|---|
| `tooltip_delay` | Millisekunnit, jotka osoittimen on levättävä ennen kuin ruutu näkyy. |
| `show_focus_tooltip()` | Näyttää näppäimistön kohdan työkaluvihjeen heti; `False`, jos sellaista ei ole. |

`Tooltip`-widgetillä itsellään on `text` (rivi kutakin `\n`-merkkiä kohden) ja `anchor`, osoittimen solu. Se
sijoittaa itsensä solun verran ankkurin alapuolelle ja oikealle, tai sen vasemmalle tai yläpuolelle, jos se muuten
ylittäisi reunan, ja rivittää näyttöä leveämmät rivit. Sen `::key`-osa värittää `Markup`-tekstissä nimetyt näppäimet.

## Katso myös

- [`Tooltip` kirjastoviitteessä](../../../reference/navkit/tooltip.md#tooltip)
- [Toast](toast.md), ruutu, joka katoaa itsestään
- [Widget](widget.md), jossa `tooltip` esitellään
