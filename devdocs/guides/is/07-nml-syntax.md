<!-- source: a4f4642c6a46 -->
# Málið `.nml`

`.nml`-skjal skilgreinir einn klasa viðmótshluta: eiginleika hans, börn hans og hvernig þeim er raðað, og
einnar línu viðbrögð við atburðum. Smíðin breytir því í Python (sjá [Íhlutir](08-components.md)). Málskipanin byggir
á inndrætti, eins og í Kivy; líkanið er úr QML: tré viðmótshluta þar sem gildi eiginleika eru segðir sem haldast
uppfærðar.

## Heilt skjal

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

Ofan frá og niður: innflutningur Python, `#:`-skjölunarathugasemd, rótarbálkurinn sem nefnir klasann og grunnklasa
hans, skilgreindur eiginleiki, þrjár línur sem stilla eiginleika sem grunnklasinn skilgreinir, og síðan þrjú börn,
hvert í eigin bálki.

## Lesgreiningarreglur

- Bálkar myndast með inndrætti, með bilum. Dálkalykill (tab) er villa.
- Lína sem endar á `:` án nokkurs á eftir opnar bálk.
- Rökleg lína heldur aðeins áfram meðan svigi er opinn, eins og í Python.
- `#` hefur athugasemd aðeins þegar bil, endir línunnar eða `:` fylgir því, svo að `#1e1e2e` í `style:`-bálki er
  litur.
- `#:`-línur beint fyrir ofan skilgreiningu, eiginleikalínu eða barn eru skjölun þess. Myndarinn afritar þær inn í
  Python-kóðann sem hann skrifar.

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

## Innflutningur og rótarbálkurinn

Skjal nefnir tegundir sínar með venjulegum Python-línum `from ... import ...`, sem eru afritaðar óbreyttar inn í
myndaðu eininguna. `import *` og `from __future__` er hafnað.

Haus rótarbálksins nefnir klasann. `Name(Base):` leiðir af innfluttum klasa; bert `Name:` leiðir af
[`Widget`](../../reference/navkit/widget.md#widget).

```nml
from navml.widgets.window import Window

#: A window on the desktop.
NotesWindow(Window):
    title: "Notes"
```

- Rótarbálkurinn tekur ekkert `id`: hann er `root` í öllum segðum.
- Skrifaðu bert `Banner:`, aldrei `Banner(Widget):`; nefndur grunnklasi verður að vera innfluttur.
- Tegund barns verður að vera hægt að smíða án viðfanga: barnsbálkur þýðist í `Type(parent=self)`.

## Börn og auðkenni

Haus með stórum upphafsstaf inni í bálki er barn, viðmótshluti. `id` gerir það að eigind rótarinnar, sem hægt er að
ná til úr öllum segðum skjalsins og úr Python-helmingnum.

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

- Auðkenni er einkvæmt í skjalinu og má ekki skyggja á eiginleika rótarinnar (`name` er `Widget.name`, svo því er
  hafnað).
- Í Python er barnið `prompt.query`.

## Eiginleikalínur

`name: expression` stillir eiginleika. Segð sem les eitthvað hvarfgjarnt verður að **bindingu**: hún er metin aftur
í hvert sinn sem það sem hún las breytist.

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

Nöfn í segð eru leyst í þessari röð:

| Nafn | Merkir |
|---|---|
| `self` | viðmótshlutann sem línan er á |
| `parent` | foreldri þess viðmótshluta |
| `root` | íhlutinn sem skjalið skilgreinir |
| eiginleiki viðmótshlutans sjálfs (`width`, `text`) | þann eiginleika |
| `id` | það barn rótarinnar |
| allt annað | víðvært nafn: innbyggt nafn eða innflutt |

Bert nafn merkir fyrst eigin eiginleika viðmótshlutans: undir `Label` er `text` texti merkisins jafnvel þó að til sé
`id: text`. Skrifaðu `root.text` til að ná til barnsins.

Lína sem les ekkert hvarfgjarnt er venjuleg gildisveiting (`width: 11`). Lína sem les innflutta einingu eða hlut
(`SETTINGS.interface.clock`) er bundin, þar sem það getur breyst.

## Stillt einu sinni: `name = expression`

`=` í stað `:` metur segðina einu sinni, meðan viðmótshlutinn er smíðaður, og veitir niðurstöðuna. Notaðu það fyrir
eiginleika sem viðmótshlutinn sjálfur breytir síðar (slóð spjalds, rétthyrning glugga), sem binding myndi banna.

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

Að veita gildi yfir lifandi bindingu veldur villu, svo að ekkert sem fer um eiginleika má binda hann.

## Skilgreiningar

Fimm tilskipunarlínur skilgreina hluti á klasa rótarinnar. Þær eru allar línur í rótarbálkinum.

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

- Gildi `property` eru segðir; tegundin er ályktuð af sjálfgefna gildinu.
- Gildi `style_property` eru stílblaðsgildi, ekki Python: `auto | none`, `0`, `true`.
- Mörk `alias` eru `id.attribute`, eitt stig niður. Binding sem veitt er í gegnum samnefni er metin miðað við
  viðmótshlutann sem á samnefnið.
- `class` verður að nefna eigind sem grunnklasinn hefur þegar, og gildi hennar má aðeins nota innflutninginn.
- `event Submitted` gefur klasanum færslu í `emits` og nafn á meðhöndlara, `on_submitted`. Atburður sem
  Python-helmingurinn sendir er skilgreindur í Python í staðinn, aldrei á báðum stöðum.

## Meðhöndlarar

`on_<event>: statement` á viðmótshluta er einnar línu meðhöndlari. Eina viðfang hans er `event`; hann afgreiðir
atburðinn alltaf. `await` er leyfilegt.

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

- Lína má aðeins meðhöndla atburð sem klasi viðmótshlutans sendir (`Button` sendir `ClickEvent`, því `on_click`).
- Allt sem er lengra en ein setning er aðferð í Python-helmingnum, sem línan kallar á.
- Til að opna svarglugga úr meðhöndlara skaltu fá hann `spawn`: `on_click: root.spawn(root.edit_link())`. Bíddu
  aldrei eftir svarglugga (await) inni í meðhöndlara.

Sérhvert barn með `id` fær líka aðferðina `on_<id>_<event>` fyrir hvern atburð sem klasi þess sendir. Myndaða
aðferðin gerir ekkert; yfirskrifaðu hana í Python-helmingnum:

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

Bein `on_click:`-lína á því barni kemur í stað leiðarinnar um `on_browse_click`.

## Innfellda barnsformið

Haus barns getur borið eiginleika þess sem lykilorðaviðföng. Hvert þeirra verður að eiginleikalínunni sem það
stendur fyrir, svo að útkoman er sú sama og með bálkforminu. Meginmál getur samt fylgt á eftir.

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

Ekki leyft á hausnum: `id=`, `on_*=` og bálkarnir (`style`, `keys`, `anchors`, `when`). Rótarbálkurinn hefur ekkert
innfellt form.

## `style:`

`style:`-bálkur á hvaða viðmótshluta sem er er safn stílblaðsyfirlýsinga fyrir þann viðmótshluta einan. Hann er
kannaður við smíði; `$variables` eru leystar þegar forritið keyrir. Sjá [Stílblöð](06-stylesheets.md).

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

Aðeins á rótinni: lyklatafla íhlutarins, lyklalýsing á skipun.

```nml
from navml.commands import CloseWindow, ZoomWindow
from navml.widgets.window import Window

LogWindow(Window):
    keys:
        escape: CloseWindow
        f5: ZoomWindow
        ctrl+k z: ZoomWindow
```

`ctrl+k z` er lyklaruna: tveir lyklar hvor á eftir öðrum. Sjá
[Atburðir, skipanir og lyklar](05-events-commands-keys.md).

## `commands:`

Aðeins á rótinni: skipanirnar sem þessi íhlutur meðhöndlar, ein setning fyrir hverja. Línurnar `enabled:` og
`checked:` undir skipun segja hvenær hún getur keyrt og hvort valmynd hakar við hana.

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

Hver lína þýðist í aðferðina sem skipunin er afhent (`on_zoom_window`, `on_clear`). Meðhöndlari sem þarf meira en
eina setningu, eða verður að hafna skipuninni, er áfram í Python.

## `anchors:`

Hvar viðmótshluti situr, sagt með brúnum. Smíðin breytir þeim í bindingar fyrir `x`/`y`/`width`/`height`.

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

| Lykill | Merkir |
|---|---|
| `left`, `top` | inndráttur frá upphafsbrún foreldrisins |
| `right`, `bottom` | inndráttur frá lokabrún foreldrisins; einn og sér heldur viðmótshlutinn stærð sinni |
| `after: id + gap`, `below: id + gap` | svo langt handan við lokabrún systkinis |
| `before: id + gap`, `above: id + gap` | svo langt frá upphafsbrún systkinis |
| upphaf og endir á sama ás | teygist á milli þeirra |
| `fill: N` | allir fjórir inndrættirnir |
| `center: horizontal`, `vertical`, `both` | miðjað í foreldrinu |

Akkerða hlið má ekki líka skrifa sem eiginleikalínu. Börnum uppröðunar (layout) er raðað af uppröðuninni og þau taka
engin akkeri.

## `when`-bálkar

`when CONDITION:` geymir eiginleikalínur (og í mesta lagi einn `anchors:`-bálk) sem koma í stað eigin lína
viðmótshlutans meðan skilyrðið er uppfyllt. Hver lína sem bálkurinn leysir af hólmi verður líka að vera skrifuð utan
hans.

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

Nokkrir `when`-bálkar: sá fyrsti sem hefur uppfyllt skilyrði ræður.

## Frátekin nöfn

- `self`, `root`, `parent` og `event` merkja eitthvað í öllum segðum; ekkert auðkenni, eiginleiki eða innflutningur
  má taka þau.
- `when` er lykilorð; enginn eiginleiki eða auðkenni má heita það.
- Allt sem myndarinn skrifar fyrir sjálfan sig byrjar á `_`, svo að öll önnur nöfn eru laus.

## Textar eru þýddir

Strengjalesgildi sem gefið er `text`, `title`, `label_text`, `items` eða `prompt` er þýtt sjálfkrafa og fylgir
tungumálaskiptum. Strengir annarra eiginleika (`key:`, `history_id:`) eru nöfn og haldast eins og þeir eru skrifaðir.
Sjá [Þýðingar og texti frá hægri til vinstri](13-i18n.md).
