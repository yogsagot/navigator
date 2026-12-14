<!-- source: 0c7682ce2495 -->
# OptionStrip

Lango parinkčių eilutė, kiekviena – trumpa žymė laužtiniuose skliaustuose, paryškinta, kol įjungta, ir perjungiama
spustelėjimu, kaip redaktoriaus ir peržiūros programos parinktys apatiniame jų rėmelyje: `═[↩]═[¶]═`. Kiekvienas
punktas yra komanda: ar jis paryškintas, nusprendžia komandos `checks` atsakymas, ar jis papilkintas – jos `enables`,
todėl juosta ir meniu niekada negali nesutapti.

![Langas su parinkčių juosta apatiniame rėmelyje, Wrap paryškinta, Hidden – ne](../../en/widgets/shots/option-strip.svg)

## Žymėjime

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

Punktai yra `OptionItem`, kurių žymės yra iškviečiamieji objektai, todėl jie nurodomi ranka rašytoje pusėje, po
konstruktoriaus: `self.options.items = (OptionItem(ToggleWrap, lambda: "Wrap"), ...)`.

## Python kalba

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

Juosta piešia tik savo punktus, nieko tarp jų, todėl ant rėmelio pro ją matyti paties rėmelio linija. Ji perima
spalvas to, kame yra; bibliotekos stilių lape nėra taisyklės, kuri atskirtų paryškintą punktą nuo kitų, todėl
nurodykite ją ten, kur juosta yra:

```nss
Notes OptionStrip::item:checked   { reverse: true }
Notes OptionStrip::item:disabled  { dim: true }
```

Ctrl+W (lango klavišas) ir spustelėjimas ant `[Wrap]` vykdo tą pačią komandą, o juosta paryškinama pagal tą patį
atsakymą; nieko nereikia jai pranešti.

## Savybės

| Savybė | Numatytoji reikšmė | Kas tai yra |
|---|---|---|
| `items` | `()` | `OptionItem` iš kairės į dešinę. Pakeičiami nauju rinkiniu, niekada nekeičiami vietoje. |
| `target` | `None` | Kieno tai parinktys: valdiklis, nuo kurio prasideda spustelėjimo komanda ir kurio `checks` ir `enables` atsako. |
| `room` | `0` | Kiek yra stulpelių; punktai, kurie netilptų, praleidžiami, pradedant nuo paskutinio. |
| `used_width` | apskaičiuojama | Kiek užima rodomi punktai, kad su tuo būtų galima susieti `width`. |

`OptionItem(command, label, lit=None, tooltip=None)`:

| Laukas | Kas tai yra |
|---|---|
| `command` | Komanda, kurią vykdo spustelėjimas, klasė arba egzempliorius. |
| `label` | Iškviečiamasis objektas, grąžinantis tekstą tarp skliaustų; `""` kol kas punktą praleidžia. |
| `lit` | Iškviečiamasis objektas, nusveriantis komandos `checks`: paryškinimas pagal reikšmę, o ne jungiklį. |
| `tooltip` | Iškviečiamasis objektas, grąžinantis, kas yra punktas; po juo pridedamas jo komandai priskirtas klavišas. |

`option_label(word, (unicode, nerd), glyphs)` parenka simbolį, kurį gali nupiešti terminalo glifų lygis, o kitaip –
žodį. Dalis `::item` priima būsenas `:checked` (įjungta) ir `:disabled` (jos komanda negali būti vykdoma).

## Taip pat žr.

- [`OptionStrip` bibliotekos žinyne](../../../reference/navml/widgets/option_strip/option_strip.md#optionstrip)
- [Window](window.md), ant kurio rėmelio ji paprastai būna
- [Įvykiai, komandos ir klavišai](../05-events-commands-keys.md) apie `checks` ir `enables`
