<!-- source: 2211cbe34092 -->
# Komponentit

Komponentti on yksi widget-luokka, joka on kirjoitettu merkintäkielellä, Pythonilla tai molemmilla. Tämä sivu kertoo,
miten puoliskot sopivat yhteen, mihin tiedostot sijoitetaan ja miten ne käännetään.

## Tiedostot

`navml/widgets/dialog/label/` sisältää komponentin, jolla on molemmat puoliskot:

```text
label/
    __init__.py      re-exports Label
    label.nml        the markup half: declarations and children
    label.py         the hand-written half: painting, methods, handlers
    label_nml.py     generated from label.nml -- never edit
    label.pyi        generated type stub -- never edit
```

`from navml.widgets.dialog.label import Label` antaa yhdistetyn luokan. Tuotaessa generoidusta luokasta tulee käsin
kirjoitetun luokan kantaluokka, joten `label.py` näkee jokaisen ominaisuuden ja lapsen, jonka merkintä esittelee.

Kolme muotoa ovat komponentin tuojalle keskenään vaihdettavissa:

| Muoto | Esimerkki | Milloin |
|---|---|---|
| vain merkintä | [`Field`](../../reference/navml/widgets/dialog/field/field.md#field) | se vain esittelee ja sijoittaa lapsia |
| vain Python | [`CheckBoxes`](../../reference/navml/widgets/dialog/check_boxes/check_boxes.md#checkboxes) | se ei esittele mitään, minkä merkintä sanoisi paremmin |
| molemmat | [`Label`](../../reference/navml/widgets/dialog/label/label.md#label), [`Dialog`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialog) | sillä on lapsia *ja* se piirtää, tai se tarvitsee metodeja |

## Kaksi puoliskoa

Merkintäpuoli:

```nml
from navml.widgets.dialog.control import Control

#: A caption that belongs to the control beside it.
Label(Control):
    #: The caption, with one ``~A~`` run marking the letter that reaches it.
    property text: ""

    #: ``left``, ``center`` or ``right``.
    property align: "left"
```

Käsin kirjoitettu puolisko nimeää saman luokan ja saman kantaluokan kuin merkintä, ei koskaan generoitua luokkaa:

```python
# label.py
from navkit.screen import Surface
from navml.widgets.dialog.control import Control


class Label(Control):
    """A caption that belongs to the control beside it."""

    def render(self, surface: Surface) -> None:
        surface.draw_text(0, 0, self.text, self.style, self.width)
```

- Käsin kirjoitettu `__init__` kutsuu ensin `super().__init__(**kwargs)`; jokainen lapsi, jolla on `id`, on olemassa
  sen jälkeen.
- Komponentin esitellyt ominaisuudet saapuvat avainsana-argumentteina: `Label(text="~N~ame", link=entry)`.
  Tuntematon avainsana aiheuttaa poikkeuksen.
- [`Component.built()`](../../reference/navml/component.md#componentbuilt) suoritetaan, kun koko puu, johdetun
  dokumentin lapset mukaan lukien, on olemassa. Korvaa se työlle, joka tarvitsee jokaisen lapsen mutta ei sovellusta.
- Ominaisuus, jota merkinnän lausekkeet lukevat, on esiteltävä merkinnässä (`property`), ei vain Pythonissa.

## Hakemistot ja `__init__.py`

Jokainen komponentti saa moduulinsa mukaan nimetyn hakemiston, ja tiedostot toistavat tämän nimen. Hakemiston
`__init__.py` vie luokan uudelleen:

```python
"""The ``Label`` component."""

from navml.widgets.dialog.label.label import Label

__all__ = ["Label"]
```

Komponenttipaketti rekisteröi itsensä kerran omassa `__init__.py`-tiedostossaan, jotta sen merkintä löytyy tuotaessa:

```python
import navml

navml.register(__name__)
```

Komponentit on ryhmitelty (`navml/widgets/dialog/`, `navml/widgets/menu/`, `navigator/widgets/manager/`). Ryhmän
`__init__.py` sisältää docstringin eikä mitään muuta: yhden komponentin tuominen ei saa tuoda sen naapureita, koska
dokumentin kääntäminen tuo sen käyttämät komponentit.

## Kääntäminen

Generoi koodi uudelleen jokaisen `.nml`-tiedoston muokkaamisen jälkeen. Nimeä jokainen paketti, jossa on merkintää:

```sh
./venv/bin/python -m navml build navkit navml navigator
./venv/bin/python -m navml build --check navkit navml navigator
```

`--check` ei kirjoita mitään ja päättyy tilakoodiin 1, kun generoitu tiedosto ei enää vastaa merkintäänsä.
`.pyi`-tynkä kopioi myös käsin kirjoitetun puoliskon metodit ja import-rivit, joten komponentin `.py`-tiedoston (tai
jonkin sen mixin-luokan) muokkaaminen voi myös vanhentaa sen: käännä uudelleen silloinkin.

- Generoitu tiedosto alkaa rivillä `# navml: generated`, ja se korvataan vain, jos se alkaa sillä.
- Älä koskaan muokkaa tiedostoja `*_nml.py` tai `.pyi` käsin; seuraava käännös korvaa ne.
- Pelkkä `python -m navml build` kääntää vain asennetun `navml`-paketin.

Sama käännös on funktio, [`navml.build.build()`](../../reference/navml/build.md#build). Tämä kääntää komponentin
kertakäyttöisessä paketissa ja käyttää sitä:

<!-- test -->
```python
import importlib
import sys
import textwrap
from pathlib import Path

from navml.build import build

package = Path("greeting")
component = package / "greeter"
component.mkdir(parents=True)
(package / "__init__.py").write_text("import navml\nnavml.register(__name__)\n")
(component / "__init__.py").write_text("from greeting.greeter.greeter import Greeter\n")
(component / "greeter.nml").write_text(textwrap.dedent("""\
    from navml.widgets.dialog.static_text import StaticText

    Greeter:
        property who: "world"

        StaticText:
            id: line
            width: parent.width
            text: "Hello, " + root.who
"""))
(component / "greeter.py").write_text(textwrap.dedent("""\
    from navkit.widget import Widget


    class Greeter(Widget):
        def shout(self) -> str:
            return self.line.text.upper()
"""))

report = build([package])
assert sorted(p.name for p in report.written) == ["greeter.pyi", "greeter_nml.py"]

sys.path.insert(0, ".")
try:
    from greeting.greeter import Greeter

    greeter = Greeter(who="Ada", width=20)
    assert greeter.line.text == "Hello, Ada"
    greeter.who = "Grace"
    assert greeter.shout() == "HELLO, GRACE"
finally:
    sys.path.remove(".")
    for name in [m for m in sys.modules if m.startswith("greeting")]:
        del sys.modules[name]
    importlib.invalidate_caches()
```

## Periyttäminen komponentista

Dokumentti periytyy toisesta komponentista kuten mikä tahansa luokka. Sen omat lapset rakennetaan kantaluokan lasten
jälkeen, ja sen ominaisuusrivit asettavat sitä, mitä kantaluokka esittelee:

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.field import Field

#: F7: make a directory.
MkdirDialog(Dialog):
    modal_width: 52
    modal_height: 8
    title: "Make directory"

    Field:
        id: entry
        y: 2
        anchors:
            left: 2
            right: 2
        label_text: "~D~irectory name"
        label_width: 21
        history_id: "mkdir"
```

```python
# mkdir_dialog.py
from typing import Any

from navml.widgets.dialog.dialog import Dialog


class MkdirDialog(Dialog):
    def accept(self) -> Any:
        return self.entry.value.strip() or None
```

`modal_width: 52` sijoittaa arvon ominaisuuteen, josta kantaluokka sitoo geometriansa. Jos kirjoittaisit sen sijaan
`width: 52`, se sijoittaisi arvon kantaluokan sidonnan päälle ja aiheuttaisi poikkeuksen.

## Pelkät Python-komponentit

Komponentti, jolla ei ole merkintää, on tavallinen luokka komponenttihakemistossa, ja sillä on sama `__init__.py`. Se
ottaa avainsana-argumentteja samoin kuin mikä tahansa `Widget`:

```python
from navkit.reactive import reactive
from navkit.screen import Surface
from navkit.widget import Widget


class Meter(Widget):
    """A bar as wide as *value* out of *total*."""

    value: int = reactive(0)
    total: int = reactive(100)

    def __init__(self, **kwargs) -> None:
        super().__init__(**kwargs)
        self.height = 1

    def render(self, surface: Surface) -> None:
        filled = self.width * self.value // max(1, self.total)
        surface.draw_text(0, 0, "#" * filled, self.style, self.width)
```

## Suuren luokan jakaminen mixin-luokkiin

Käsin kirjoitettu puolisko, joka on liian suuri yhteen tiedostoon, jaetaan ominaisuuksittain
[`Mixin`](../../reference/navkit/widget.md#mixin)-moduuleihin komponenttihakemistossa. Kukin sisältää vain metodeja;
tila, `keys` ja `checks` jäävät luokkaan.

```text
manager/manager/
    manager.nml
    manager.py         class Manager(Copying, Views, Window)
    copying.py         class Copying(_Base)
    views.py           class Views(_Base)
```

```python
# copying.py
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from navigator.widgets.manager.manager import Manager as _Base
else:
    from navkit.widget import Mixin as _Base


class Copying(_Base):
    async def on_copy(self, event) -> bool:
        self.spawn(self.copy_files())
        return True

    async def copy_files(self) -> None:
        ...
```

```python
# manager.py
from navml.widgets.window import Window

from navigator.widgets.manager.manager.copying import Copying
from navigator.widgets.manager.manager.views import Views


class Manager(Copying, Views, Window):
    ...
```

- Mixin-luokat tulevat kantaluokkien luettelossa ensin; merkinnän kantaluokka tulee viimeisenä.
- Mixin-luokka ei saa esitellä `keys`-, `checks`- tai `enables`-määritystä eikä mitään `reactive`/`computed`-arvoa;
  se hylätään tuotaessa.
- Jokainen `on_*`-metodi on `async def`, mixin-luokassa kuten kaikkialla.
- Apufunktiot, joita useat mixin-luokat jakavat, kuuluvat sisarmoduuliin (`helpers.py`), eivät luokan
  `.py`-tiedostoon, mikä olisi syklinen import.
- Jaettu pelkkä Python-luokka (ei `.nml`-tiedostoa) saa generoidun tiedoston `<stem>_surface.pyi`, jonka sen
  mixin-luokat tuovat nimellä `_Base` ehdon `TYPE_CHECKING` alla; `navml build` kirjoittaa sen.
