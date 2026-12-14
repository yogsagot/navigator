<!-- source: 0c7682ce2495 -->
# OptionStrip

Rivi ikkunan valintoja, kukin lyhyt teksti hakasulkeissa, korostettuna, kun se on päällä, ja vaihdettavissa
napsautuksella, kuten muokkaimen ja katselimen valinnat niiden alakehyksessä: `═[↩]═[¶]═`. Jokainen kohta on
komento: se, onko kohta korostettu, on komennon `checks`-vastaus, ja se, onko se himmennetty, sen `enables`-vastaus,
joten rivi ja valikot eivät voi koskaan olla eri mieltä.

![Ikkuna, jonka alakehyksessä on valintarivi, Wrap korostettuna ja Hidden ei](../../en/widgets/shots/option-strip.svg)

## Merkintäkielellä

```nml
from navml.widgets.option_strip import OptionStrip
from navml.widgets.window import Window

#: A window with its options on the bottom frame, right-aligned.
NotesWindow(Window):
    title: "Notes"

    OptionStrip:
        id: options
        target: root
        room: max(0, parent.width - 6)
        width: self.used_width
        height: 1
        anchors:
            right: 3
            bottom: 0
```

Kohdat ovat `OptionItem`-olioita, joiden tekstit ovat kutsuttavia, joten ne annetaan käsin kirjoitetusta puoliskosta
konstruktorin jälkeen: `self.options.items = (OptionItem(ToggleWrap, lambda: "Wrap"), ...)`.

## Pythonilla

<!-- shot: 40x9 -->
```python
from navkit.commands import Command
from navkit.reactive import bind, reactive
from navml.widgets.option_strip import OptionItem, OptionStrip
from navml.widgets.window import Window


class ToggleWrap(Command):
    title = "Wrap lines"


class ToggleHidden(Command):
    title = "Show hidden characters"


class Notes(Window):
    keys = {"ctrl+w": ToggleWrap}

    wrap: bool = reactive(True)
    hidden: bool = reactive(False)

    def checks(self, command):
        if isinstance(command, ToggleWrap):
            return self.wrap
        if isinstance(command, ToggleHidden):
            return self.hidden
        return super().checks(command)

    async def on_toggle_wrap(self, command) -> bool:
        self.wrap = not self.wrap
        return True

    async def on_toggle_hidden(self, command) -> bool:
        self.hidden = not self.hidden
        return True


def example() -> Notes:
    notes = Notes(title="Notes", x=2, y=1, width=36, height=7)
    strip = OptionStrip(parent=notes)
    strip.target = notes
    strip.items = (
        OptionItem(ToggleWrap, lambda: "Wrap", tooltip=lambda: "Wrap long lines"),
        OptionItem(ToggleHidden, lambda: "Hidden", tooltip=lambda: "Show tabs and line ends"),
    )
    strip.room = bind(lambda s: max(0, s.parent.width - 6))
    strip.width = bind(lambda s: s.used_width)
    strip.height = 1
    strip.x = bind(lambda s: s.parent.width - s.width - 3)
    strip.y = bind(lambda s: s.parent.height - 1)
    return notes
```

Rivi piirtää vain kohtansa, ei mitään niiden väliin, joten kehyksessä kehyksen oma viiva näkyy läpi. Se ottaa
värinsä siitä, missä se on; kirjaston tyylitiedostossa ei ole sääntöä, joka erottaisi korostetun kohdan muista, joten
anna sille sellainen siellä, missä se on:

```nss
Notes OptionStrip::item:checked   { reverse: true }
Notes OptionStrip::item:disabled  { dim: true }
```

Ctrl+W (ikkunan näppäin) ja napsautus `[Wrap]`-kohtaan suorittavat saman komennon, ja rivi korostuu saman vastauksen
mukaan; mitään ei tarvitse kertoa sille.

## Ominaisuudet

| Ominaisuus | Oletus | Mikä se on |
|---|---|---|
| `items` | `()` | `OptionItem`-kohdat vasemmalta oikealle. Korvataan, ei koskaan muuteta paikallaan. |
| `target` | `None` | Kenen valintoja ne ovat: widget, josta napsautuksen komento lähtee ja jonka `checks` ja `enables` vastaavat. |
| `room` | `0` | Käytettävissä olevat sarakkeet; kohdat, jotka menisivät sen yli, jätetään pois, viimeinen ensin. |
| `used_width` | laskettu | Mitä näytetyt kohdat vievät, `width`-ominaisuuden sidottavaksi. |

`OptionItem(command, label, lit=None, tooltip=None)`:

| Kenttä | Mikä se on |
|---|---|
| `command` | Komento, jonka napsautus suorittaa, luokka tai instanssi. |
| `label` | Kutsuttava, joka antaa hakasulkeiden välisen tekstin; `""` jättää kohdan toistaiseksi pois. |
| `lit` | Kutsuttava, joka ohittaa komennon `checks`-vastauksen: korostus arvon eikä kytkimen mukaan. |
| `tooltip` | Kutsuttava, joka kertoo, mikä kohta on; sen komentoon sidottu näppäin lisätään perään. |

`option_label(word, (unicode, nerd), glyphs)` valitsee symbolin, jonka päätteen merkkitaso pystyy piirtämään, muuten
sanan. `::item`-osa ottaa tilat `:checked` (päällä) ja `:disabled` (sen komentoa ei voi suorittaa).

## Katso myös

- [`OptionStrip` kirjastoviitteessä](../../../reference/navml/widgets/option_strip/option_strip.md#optionstrip)
- [Window](window.md), jonka kehyksessä se yleensä on
- [Tapahtumat, komennot ja näppäimet](../05-events-commands-keys.md): `checks` ja `enables`
