<!-- source: a4f4642c6a46 -->
# `.nml` dili

`.nml` resminamasy bir widjet klasyny yglan edýär: onuň häsiýetlerini, çagalaryny we olaryň nähili
ýerleşdirilýändigini, şeýle hem wakalara bir setirlik reaksiýalary. Gurnama ony Python-a öwürýär
([Komponentler](08-components.md) serediň). Sintaksis Kivy-niňki ýaly yzyna süýşürmä esaslanýar; model bolsa QML-iňki:
häsiýetleriniň bahalary hemişe täze saklanýan aňlatmalar bolan widjetler agajy.

## Doly resminama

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

Ýokardan aşak: Python importlary, `#:` resminama teswiri, klasy we onuň esasyny atlandyrýan kök blok, yglan edilen
häsiýet, esasy klasyň yglan edýän häsiýetlerini belleýän üç setir, soňra her biri özbaşdak blok bolan üç çaga.

## Leksik düzgünler

- Bloklar boşluklar bilen yzyna süýşürmek arkaly emele gelýär. Tab ýalňyşlykdyr.
- Yzynda hiç zat bolmadyk `:` bilen gutarýan setir blok açýar.
- Logiki setir, Python-daky ýaly, diňe ýaý açyk wagty dowam edýär.
- `#` diňe yzynda boşluk, setiriň soňy ýa-da `:` gelende teswir başlaýar, şonuň üçin `style:` blokundaky `#1e1e2e`
  reňkdir.
- Yglan edişiň, häsiýet setiriniň ýa-da çaganyň göni üstündäki `#:` setirler onuň resminamasydyr. Generator olary
  ýazýan Python koduna göçürýär.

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

## Importlar we kök blok

Resminama öz görnüşlerini adaty Python `from ... import ...` setirleri bilen atlandyrýar, olar döredilen modula
üýtgewsiz göçürilýär. `import *` we `from __future__` ret edilýär.

Kök blokuň başy klasy atlandyrýar. `Name(Base):` import edilen klasdan önýär; ýalaňaç `Name:` bolsa
[`Widget`](../../reference/navkit/widget.md#widget)-den önýär.

```nml
from navml.widgets.window import Window

#: A window on the desktop.
NotesWindow(Window):
    title: "Notes"
```

- Kök blok `id` almaýar: her aňlatmada ol `root`.
- Ýalaňaç `Banner:` ýazyň, hiç haçan `Banner(Widget):` däl; atlandyrylan esasy klas import edilmeli.
- Çaganyň görnüşi argumentsiz gurlup bilinmeli: çaga bloky `Type(parent=self)`-e kompilirlenýär.

## Çagalar we id-ler

Blokuň içindäki baş harp bilen başlaýan baş çaga widjetdir. `id` ony köküň atributyna öwürýär, resminamadaky her
aňlatmadan we Python ýarymyndan elýeterli edýär.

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

- Id resminamada täk bolýar we köküň häsiýetini ýapmaly däl (`name` `Widget.name`-dir, şonuň üçin ret edilýär).
- Python-da çaga `prompt.query` bolýar.

## Häsiýet setirleri

`name: expression` häsiýeti belleýär. Reaktiw bir zady okaýan aňlatma **baglama** bolýar: okan zady üýtgände ol
täzeden hasaplanýar.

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

Aňlatmadaky atlar şu tertipde çözülýär:

| Ady | Manysy |
|---|---|
| `self` | setiriň duran widjeti |
| `parent` | şol widjetiň enesi |
| `root` | resminamanyň yglan edýän komponenti |
| widjetiň öz häsiýeti (`width`, `text`) | şol häsiýet |
| `id` | köküň şol çagasy |
| başga islendik zat | global at: içine gurlan funksiýa ýa-da import |

Ýalaňaç at ilki widjetiň öz häsiýetini aňladýar: `Label`-iň aşagynda `id: text` bar bolsa-da, `text` şol `Label`-iň öz
ýazgysydyr. Çaga ýetmek üçin `root.text` ýazyň.

Reaktiw hiç zat okamaýan setir adaty baha bermedir (`width: 11`). Import edilen moduly ýa-da obýekti okaýan setir
(`SETTINGS.interface.clock`) baglanýar, sebäbi ol üýtgäp biler.

## Bir gezek bellemek: `name = expression`

`:` ýerine `=` aňlatmany widjet gurlanda bir gezek hasaplaýar we netijäni berýär. Ony widjetiň özüniň soňra üýtgedýän
häsiýeti üçin ulanyň (paneliň ýoly, penjiräniň gönüburçlugy), baglama muny gadagan ederdi.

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

Işjeň baglamanyň üstünden baha bermek kadadan çykma döredýär, şonuň üçin häsiýeti özi üýtgedip ýören islendik zat ony
baglamaly däl.

## Yglan edişler

Bäş direktiwa setiri köküň klasynda zatlary yglan edýär. Olaryň hemmesi kök blokuň setirleridir.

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

- `property` bahalary aňlatmalardyr; görnüş deslapky bahadan çykarylýar.
- `style_property` bahalary Python däl-de, stil tablisasynyň bahalarydyr: `auto | none`, `0`, `true`.
- `alias` nyşanalary `id.attribute`, bir derejeli. Lakam arkaly berlen baglama lakamy ulanýan widjete görä
  hasaplanýar.
- `class` esasy klasda eýýäm bar bolan atributy atlandyrmaly we onuň bahasy diňe importlary ulanyp biler.
- `event Submitted` klasa `emits` ýazgysyny we `on_submitted` işleýji adyny berýär. Python ýarymynyň iberýän wakasy
  ikisinde däl-de, Python-da yglan edilýär.

## Işleýjiler

Widjetdäki `on_<event>: statement` bir setirlik işleýjidir. Onuň ýeke-täk argumenti `event`; ol wakany hemişe sarp
edýär. `await` rugsat edilýär.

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

- Setir diňe widjetiň klasynyň iberýän wakasyny işläp biler (`Button` `ClickEvent` iberýär, şonuň üçin `on_click`).
- Bir operatordan uzyn zat Python ýarymynda metod bolup, setir ony çagyrýar.
- Işleýjiden dialog penjiresini başlatmak üçin ony `spawn`-a beriň: `on_click: root.spawn(root.edit_link())`. Hiç
  haçan işleýjiniň içinde dialog penjiresine garaşmaň (await).

`id`-li her çaga, klasynyň iberýän her wakasy üçin `on_<id>_<event>` metodyny hem alýar. Döredilen metod hiç zat
etmeýär; ony Python ýarymynda täzeden kesgitläň:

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

Şol çagadaky aç-açan `on_click:` setiri `on_browse_click` ugrunyň ornuny tutýar.

## Çaganyň setir içi görnüşi

Çaganyň başy öz häsiýetlerini açar sözli argumentler hökmünde göterip biler. Olaryň her biri wekilçilik edýän häsiýet
setirine öwrülýär, şonuň üçin netije blok görnüşindäki bilen birmeňzeş. Yzyndan beden hem gelip biler.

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

Başda rugsat edilmeýär: `id=`, `on_*=` we bloklar (`style`, `keys`, `anchors`, `when`). Kök blokuň setir içi görnüşi
ýok.

## `style:`

Islendik widjetdäki `style:` bloky diňe şol widjet üçin stil tablisasynyň yglan edişler toplumydyr. Ol gurnama
wagtynda barlanýar; `$variables` programma işlände çözülýär. [Stil tablisalary](06-stylesheets.md) serediň.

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

Diňe kökde: komponentiň düwme tablisasy, düwme spesifikasiýasyndan buýruga.

```nml
from navml.commands import CloseWindow, ZoomWindow
from navml.widgets.window import Window

LogWindow(Window):
    keys:
        escape: CloseWindow
        f5: ZoomWindow
        ctrl+k z: ZoomWindow
```

`ctrl+k z` akkorddyr: yzly-yzyna iki düwme. [Wakalar, buýruklar we düwmeler](05-events-commands-keys.md) serediň.

## `commands:`

Diňe kökde: bu komponentiň işleýän buýruklary, her biri bir operator. Buýrugyň aşagyndaky `enabled:` we `checked:`
setirleri onuň haçan işläp bilýändigini we menýunyň ony belgileýändigini aýdýar.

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

Her setir buýrugyň iberilýän metodyna kompilirlenýär (`on_zoom_window`, `on_clear`). Birden köp operator gerek bolan
ýa-da buýrukdan ýüz öwürmeli işleýji Python-da galýar.

## `anchors:`

Widjetiň nirede durýandygy, gyralar bilen aýdylýar. Gurnama olary `x`/`y`/`width`/`height` baglamalaryna öwürýär.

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

| Açar | Manysy |
|---|---|
| `left`, `top` | ene widjetiň başlangyç gyrasyndan içeri aralyk |
| `right`, `bottom` | ene widjetiň ahyrky gyrasyndan içeri aralyk; ýeke özi bolsa widjet ölçegini saklaýar |
| `after: id + gap`, `below: id + gap` | dogan widjetiň ahyrky gyrasyndan şonça daşda |
| `before: id + gap`, `above: id + gap` | dogan widjetiň başlangyç gyrasyna şonça ýetmän |
| bir okda başlangyç we ahyr | olaryň arasynda süýnmek |
| `fill: N` | dört aralygyň hemmesi |
| `center: horizontal`, `vertical`, `both` | ene widjetde merkezde |

Labyrlanan tarap häsiýet setiri hökmünde hem ýazylyp bilmez. Ýerleşişiň çagalaryny ýerleşiş özi ýerleşdirýär, olar
labyr (anchor) almaýar.

## `when` bloklary

`when CONDITION:` şert ýerine ýetýänçä widjetiň öz setirleriniň ornuny tutýan häsiýet setirlerini (we iň köp bir
`anchors:` blokuny) saklaýar. Onuň çalyşýan her setiri daşynda hem ýazylmaly.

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

Birnäçe `when` bloky: şerti ýerine ýetýän birinjisi üstün çykýar.

## Bellenen atlar

- `self`, `root`, `parent` we `event` her aňlatmada bir zady aňladýar; hiç bir id, häsiýet ýa-da import olary alyp
  bilmez.
- `when` açar sözdür; hiç bir häsiýet ýa-da id şeýle atlandyrylyp bilmez.
- Generatoryň özi üçin ýazýan ähli zady `_` bilen başlaýar, şonuň üçin başga islendik at boş.

## Ýazgylar terjime edilýär

`text`, `title`, `label_text`, `items` ýa-da `prompt`-a berlen setir literaly awtomatik terjime edilýär we dil
üýtgände yzarlaýar. Beýleki häsiýetleriň setirleri (`key:`, `history_id:`) atlardyr we ýazylyşy ýaly galýar. [Terjime
we sagdan çepe tekst](13-i18n.md) serediň.
