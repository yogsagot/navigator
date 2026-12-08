<!-- source: a4f4642c6a46 -->
# `.nml`-kieli

`.nml`-dokumentti esittelee yhden widget-luokan: sen ominaisuudet, sen lapset ja niiden sijoittelun sekä yksirivisiä
reaktioita tapahtumiin. Käännös muuttaa sen Pythoniksi (katso [Komponentit](08-components.md)). Syntaksi perustuu
sisennykseen kuten Kivyssä; malli on QML:n: widgetpuu, jonka ominaisuuksien arvot ovat ajan tasalla pysyviä
lausekkeita.

## Kokonainen dokumentti

```nml
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.field import Field

#: Ask for a file's new name.
RenameDialog(Dialog):
    #: The name before the rename.
    property old_name: ""

    modal_width: 52
    modal_height: 10
    title: "Rename"

    Field:
        id: entry
        y: 2
        anchors:
            left: 2
            right: 14
        label_text: "~N~ew name"
        label_width: 10

    Button:
        id: browse
        y: 2
        width: 11
        height: 2
        anchors:
            right: 2
        text: "~B~rowse"

    CheckBoxes:
        id: options
        y: 4
        height: 1
        anchors:
            left: 2
            right: 2
        items: ["~K~eep the extension"]
        visible: "." in root.old_name
```

Ylhäältä alas: Pythonin import-rivit, `#:`-dokumentaatiokommentti, juurilohko, joka nimeää luokan ja sen kantaluokan,
esitelty ominaisuus, kolme riviä, jotka asettavat kantaluokan esittelemiä ominaisuuksia, ja sitten kolme lasta, kukin
omana lohkonaan.

## Leksikaaliset säännöt

- Lohkot muodostetaan sisennyksellä, välilyönneillä. Sarkain on virhe.
- Rivi, joka päättyy merkkiin `:` eikä sen jälkeen ole mitään, avaa lohkon.
- Looginen rivi jatkuu vain niin kauan kuin jokin sulje on auki, kuten Pythonissa.
- `#` aloittaa kommentin vain, kun sitä seuraa välilyönti, rivin loppu tai `:`, joten `style:`-lohkon `#1e1e2e` on
  väri.
- Esittelyn, ominaisuusrivin tai lapsen yläpuolella suoraan olevat `#:`-rivit ovat sen dokumentaatiota. Generaattori
  kopioi ne kirjoittamaansa Python-koodiin.

```nml
from navml.widgets.dialog.static_text import StaticText

Banner:
    # An ordinary comment: dropped.
    #: The text shown.  Kept: it documents the property.
    property message: ""

    StaticText:
        x: 1
        width: max(0, parent.width - 2)
        text: parent.message
        style:
            bg: #1e1e2e
```

## Import-rivit ja juurilohko

Dokumentti nimeää tyyppinsä tavallisilla Pythonin `from ... import ...` -riveillä, jotka kopioidaan sellaisinaan
generoituun moduuliin. `import *` ja `from __future__` hylätään.

Juurilohkon otsake nimeää luokan. `Name(Base):` periytyy tuodusta luokasta; pelkkä `Name:` periytyy luokasta
[`Widget`](../../reference/navkit/widget.md#widget).

```nml
from navml.widgets.window import Window

#: A window on the desktop.
NotesWindow(Window):
    title: "Notes"
```

- Juurilohkolla ei ole `id`:tä: se on `root` jokaisessa lausekkeessa.
- Kirjoita pelkkä `Banner:`, ei koskaan `Banner(Widget):`; nimetty kantaluokka on tuotava.
- Lapsen tyypin on oltava luotavissa ilman argumentteja: lapsilohko käännetään muotoon `Type(parent=self)`.

## Lapset ja id:t

Isolla alkukirjaimella alkava otsake lohkon sisällä on lapsiwidget. `id` tekee siitä juuren attribuutin, johon
pääsee käsiksi dokumentin jokaisesta lausekkeesta ja Python-puoliskosta.

```nml
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label

Prompt:
    Label:
        x: 0
        width: 8
        text: "~Q~uery"
        link: query

    InputLine:
        id: query
        x: 9
        width: max(0, parent.width - 9)
```

- Id on dokumentissa yksilöllinen, eikä se saa peittää juuren ominaisuutta (`name` on `Widget.name`, joten se
  hylätään).
- Pythonissa lapsi on `prompt.query`.

## Ominaisuusrivit

`name: expression` asettaa ominaisuuden. Lausekkeesta, joka lukee mitä tahansa reaktiivista, tulee **sidonta**: se
arvioidaan uudelleen aina, kun sen lukema arvo muuttuu.

```nml
from navml.widgets.dialog.static_text import StaticText

Status:
    property count: 0

    StaticText:
        id: line
        width: parent.width
        text: "Nothing" if root.count == 0 else str(root.count)
        visible: parent.height > 0
```

Lausekkeen nimet ratkaistaan tässä järjestyksessä:

| Nimi | Tarkoittaa |
|---|---|
| `self` | widgetiä, jolla rivi on |
| `parent` | tuon widgetin vanhempaa |
| `root` | dokumentin esittelemää komponenttia |
| widgetin oma ominaisuus (`width`, `text`) | tuota ominaisuutta |
| `id` | juuren tuota lasta |
| mikä tahansa muu | globaalia nimeä: sisäänrakennettua tai tuotua |

Pelkkä nimi tarkoittaa ensisijaisesti widgetin omaa ominaisuutta: `Label`-lohkossa `text` on nimiön teksti, vaikka
dokumentissa olisi `id: text`. Kirjoita `root.text` päästäksesi lapseen.

Rivi, joka ei lue mitään reaktiivista, on tavallinen sijoitus (`width: 11`). Rivi, joka lukee tuotua moduulia tai
oliota (`SETTINGS.interface.clock`), sidotaan, koska se voi muuttua.

## Kerran asetettava: `name = expression`

`=` merkin `:` sijasta arvioi lausekkeen kerran, kun widget rakennetaan, ja sijoittaa tuloksen. Käytä sitä
ominaisuudelle, jota widget itse muuttaa myöhemmin (paneelin polku, ikkunan suorakulmio), minkä sidonta kieltäisi.

```nml
from navml.widgets.window import Window

#: Opens at a fixed place; the user moves it afterwards.
ToolWindow(Window):
    x = 4
    y = 2
    width = 40
    height = 12
    title: "Tools"
```

Sijoittaminen elävän sidonnan päälle aiheuttaa poikkeuksen, joten mitään ominaisuutta, jossa navigoidaan, ei saa
sitoa.

## Esittelyt

Viisi direktiiviriviä esittelee asioita juuren luokkaan. Kaikki ovat juurilohkon rivejä.

```nml
from navml.widgets.dialog.input_line import InputLine

Search:
    #: A new reactive property, with its default.
    property case_sensitive: False

    #: A property a stylesheet sets: its default, then the other values allowed.
    style_property icons: auto | none

    #: Another name for a child's property, read and written through.
    alias query: entry.value

    #: Override a plain class attribute the base already has.
    class default_height: 1

    #: An event class this component emits, created in the generated module.
    event Submitted

    InputLine:
        id: entry
        width: parent.width
```

- `property`-arvot ovat lausekkeita; tyyppi päätellään oletusarvosta.
- `style_property`-arvot ovat tyylitiedoston arvoja, eivät Pythonia: `auto | none`, `0`, `true`.
- `alias`-kohteet ovat muotoa `id.attribute`, yhden tason syvyydeltä. Aliaksen kautta sijoitettu sidonta arvioidaan
  aliaksen esittelevän widgetin suhteen.
- `class`-rivin on nimettävä attribuutti, joka kantaluokalla jo on, ja sen arvo saa käyttää vain tuotuja nimiä.
- `event Submitted` antaa luokalle `emits`-merkinnän ja käsittelijän nimen `on_submitted`. Tapahtuma, jonka
  Python-puolisko lähettää, esitellään sen sijaan Pythonissa, ei koskaan molemmissa.

## Käsittelijät

Widgetin `on_<event>: statement` on yksirivinen käsittelijä. Sen ainoa argumentti on `event`; se kuluttaa tapahtuman
aina. `await` on sallittu.

```nml
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog

AskDialog(Dialog):
    buttons: "none"
    event Picked

    Button:
        id: pick
        x: 2
        y: 2
        width: 11
        height: 2
        text: "~P~ick"
        on_click: await root.emit(Picked())

    Button:
        id: later
        x: 15
        y: 2
        width: 11
        height: 2
        text: "~L~ater"
        on_click: root.close("later")
```

- Rivi voi käsitellä vain tapahtumaa, jonka widgetin luokka lähettää (`Button` lähettää `ClickEvent`-tapahtuman,
  siis `on_click`).
- Kaikki yhtä lausetta pidempi on Python-puoliskon metodi, jota rivi kutsuu.
- Kun käsittelijästä käynnistetään valintaikkuna, anna se `spawn`-metodille: `on_click: root.spawn(root.edit_link())`.
  Älä koskaan odota valintaikkunaa (`await`) käsittelijän sisällä.

Jokainen lapsi, jolla on `id`, saa myös `on_<id>_<event>`-metodin jokaiselle luokkansa lähettämälle tapahtumalle.
Generoitu metodi ei tee mitään; korvaa se Python-puoliskossa:

```nml
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog

PathDialog(Dialog):
    Button:
        id: browse
        x: 2
        y: 2
        width: 11
        height: 2
        text: "~B~rowse"
```

```python
# path_dialog.py
from navkit.events import Event
from navml.widgets.dialog.dialog import Dialog


class PathDialog(Dialog):
    async def on_browse_click(self, event: Event) -> bool:
        self.spawn(self.browse())
        return True

    async def browse(self) -> None:
        ...
```

Lapsen eksplisiittinen `on_click:`-rivi korvaa `on_browse_click`-reitin.

## Lapsen rivinsisäinen muoto

Lapsen otsake voi kantaa ominaisuuksiaan avainsana-argumentteina. Kustakin tulee ominaisuusrivi, jota se edustaa,
joten tulos on sama kuin lohkomuodossa. Runko voi silti seurata.

```nml
from navml.commands import CloseWindow, ZoomWindow
from navml.widgets.menu.menu_item import MenuItem
from navml.widgets.menu.menu_line import MenuLine
from navml.widgets.menu.sub_menu import SubMenu
from navml.widgets.window import Window

ViewerWindow(Window):
    SubMenu: text='~V~iew', after='File'
        id: view_menu
        tooltip: "What the viewer shows"
        MenuItem: text='~Z~oom', command=ZoomWindow, key='Alt-Z'
        MenuLine:
        MenuItem: text='~C~lose', command=CloseWindow
            tooltip: "Close this window"
```

Otsakkeessa ei sallita: `id=`, `on_*=` eikä lohkoja (`style`, `keys`, `anchors`, `when`). Juurilohkolla ei ole
rivinsisäistä muotoa.

## `style:`

Minkä tahansa widgetin `style:`-lohko on tyylitiedoston määritysjoukko vain tälle widgetille. Se tarkistetaan
käännöksen aikana; `$variables` ratkaistaan ohjelman ajon aikana. Katso [Tyylitiedostot](06-stylesheets.md).

```nml
from navml.widgets.dialog.static_text import StaticText

Footer:
    style:
        bg: $dialog-bg

    StaticText:
        width: parent.width
        text: "Ready"
        style:
            fg: yellow
            bold: true
```

## `keys:`

Vain juuressa: komponentin näppäintaulukko, näppäinmäärityksestä komentoon.

```nml
from navml.commands import CloseWindow, ZoomWindow
from navml.widgets.window import Window

LogWindow(Window):
    keys:
        escape: CloseWindow
        f5: ZoomWindow
        ctrl+k z: ZoomWindow
```

`ctrl+k z` on näppäinyhdistelmäsarja (chord): kaksi näppäintä peräkkäin. Katso
[Tapahtumat, komennot ja näppäimet](05-events-commands-keys.md).

## `commands:`

Vain juuressa: komennot, jotka tämä komponentti käsittelee, kukin yhdellä lauseella. Komennon alla olevat
`enabled:`- ja `checked:`-rivit kertovat, milloin sen voi suorittaa ja merkitseekö valikko sen valintamerkillä.

```nml
from navml.commands import ZoomWindow
from navml.widgets.dialog.commands import Clear
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.window import Window

EditorWindow(Window):
    commands:
        ZoomWindow: root.toggle_zoom()
            checked: root.zoomed
        Clear: root.entry.value = ""
            enabled: root.entry.value != ""

    InputLine:
        id: entry
        x: 1
        y: 1
        width: max(0, parent.width - 2)
```

Kukin rivi käännetään metodiksi, jolle komento toimitetaan (`on_zoom_window`, `on_clear`). Käsittelijä, joka tarvitsee
useamman kuin yhden lauseen tai jonka on voitava kieltäytyä komennosta, jää Pythoniin.

## `anchors:`

Widgetin paikka reunoina ilmaistuna. Käännös muuttaa ne `x`/`y`/`width`/`height`-sidonnoiksi.

```nml
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.list_viewer import ListViewer
from navml.widgets.dialog.static_text import StaticText

Picker:
    StaticText:
        id: heading
        anchors:
            left: 1
            right: 1
            top: 0
        text: "Pick one"

    ListViewer:
        id: list
        anchors:
            left: 1
            right: 1
            below: heading + 1
            bottom: 3

    Button:
        id: ok
        width: 11
        height: 2
        anchors:
            center: horizontal
            bottom: 0
        text: "O~K~"
```

| Avain | Tarkoittaa |
|---|---|
| `left`, `top` | etäisyys vanhemman alkureunasta |
| `right`, `bottom` | etäisyys vanhemman loppureunasta; yksinään widget säilyttää kokonsa |
| `after: id + gap`, `below: id + gap` | niin kauas sisaruksen loppureunan ohi |
| `before: id + gap`, `above: id + gap` | niin paljon ennen sisaruksen alkureunaa |
| alku ja loppu samalla akselilla | venyttää niiden väliin |
| `fill: N` | kaikki neljä etäisyyttä |
| `center: horizontal`, `vertical`, `both` | keskitetty vanhempaan |

Ankkuroitua sivua ei voi kirjoittaa myös ominaisuusrivinä. Asettelun lapset sijoittaa asettelu, eivätkä ne ota
ankkureita.

## `when`-lohkot

`when CONDITION:` sisältää ominaisuusrivejä (ja enintään yhden `anchors:`-lohkon), jotka korvaavat widgetin omat
rivit niin kauan kuin ehto on voimassa. Jokainen sen korvaama rivi on kirjoitettava myös sen ulkopuolelle.

```nml
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.radio_buttons import RadioButtons

Choice:
    Label:
        x: 2
        y: 1
        width: 14
        when parent.width < 60:
            y: 2
        text: "~M~ode"
        link: mode

    RadioButtons:
        id: mode
        x: 18
        y: 1
        width: max(0, parent.width - 20)
        height: 1
        when parent.width < 60:
            x: 2
            y: 3
            width: max(0, parent.width - 4)
            height: 2
        items: ["~F~ast", "~S~afe"]
```

Useita `when`-lohkoja: ensimmäinen, jonka ehto on voimassa, voittaa.

## Varatut nimet

- `self`, `root`, `parent` ja `event` tarkoittavat jotakin jokaisessa lausekkeessa; mikään id, ominaisuus tai tuotu
  nimi ei saa käyttää niitä.
- `when` on avainsana; minkään ominaisuuden tai id:n nimi ei saa olla se.
- Kaikki, mitä generaattori kirjoittaa omaan käyttöönsä, alkaa merkillä `_`, joten kaikki muut nimet ovat vapaita.

## Tekstit käännetään

Merkkijonoliteraali, joka annetaan ominaisuudelle `text`, `title`, `label_text`, `items` tai `prompt`, käännetään
automaattisesti, ja se seuraa kielen vaihtoa. Muiden ominaisuuksien merkkijonot (`key:`, `history_id:`) ovat nimiä ja
pysyvät kirjoitetussa muodossa. Katso [Käännökset ja oikealta vasemmalle kirjoitettava teksti](13-i18n.md).
