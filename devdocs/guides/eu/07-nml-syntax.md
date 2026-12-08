<!-- source: a4f4642c6a46 -->
# `.nml` lengoaia

`.nml` dokumentu batek widget-klase bakar bat deklaratzen du: haren propietateak, haren haurrak eta nola kokatzen
diren, eta gertaerei lerro bakarreko erreakzioak. Eraikitzeak Python bihurtzen du (ikus [Osagaiak](08-components.md)).
Sintaxia koskan oinarritzen da, Kivy-rena bezala; eredua QML-rena da: widgeten zuhaitz bat, zeinaren
propietate-balioak eguneratuta mantentzen diren adierazpenak baitira.

## Dokumentu oso bat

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

Goitik behera: Python inportazioak, `#:` dokumentazio-iruzkin bat, klasea eta haren oinarria izendatzen dituen
erro-blokea, deklaratutako propietate bat, oinarriak deklaratzen dituen propietateak ezartzen dituzten hiru lerro, eta
gero hiru haur, bakoitza bere blokean.

## Arau lexikoak

- Blokeak koskaren bidez egiten dira, zuriuneekin. Tabulazio bat errore bat da.
- Ondoren ezer ez duen `:` batez amaitzen den lerroak bloke bat irekitzen du.
- Lerro logiko batek parentesi edo kortxete bat irekita dagoen bitartean bakarrik jarraitzen du, Python-en bezala.
- `#` karaktereak iruzkin bat hasten du soilik ondoren zuriune bat, lerro-amaiera edo `:` datorrenean; beraz,
  `style:` bloke bateko `#1e1e2e` kolore bat da.
- Deklarazio, propietate-lerro edo haur baten gainean zuzenean dauden `#:` lerroak haren dokumentazioa dira.
  Sortzaileak idazten duen Python kodera kopiatzen ditu.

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

## Inportazioak eta erro-blokea

Dokumentu batek bere motak Python-en `from ... import ...` lerro arruntekin izendatzen ditu, eta lerro horiek hitzez
hitz kopiatzen dira sortutako modulura. `import *` eta `from __future__` baztertu egiten dira.

Erro-blokearen buruak klasea izendatzen du. `Name(Base):` buruak inportatutako klase batetik eratortzen du; `Name:`
soilak [`Widget`](../../reference/navkit/widget.md#widget) klasetik.

```nml
from navml.widgets.window import Window

#: A window on the desktop.
NotesWindow(Window):
    title: "Notes"
```

- Erro-blokeak ez du `id` atributurik hartzen: `root` da adierazpen guztietan.
- Idatzi `Banner:` soila, inoiz ez `Banner(Widget):`; izendatutako oinarria inportatuta egon behar da.
- Haur baten motak argumenturik gabe eraikitzeko modukoa izan behar du: haur-bloke bat `Type(parent=self)` bihurtzen
  da konpilatzean.

## Haurrak eta id-ak

Bloke baten barruan maiuskulaz hasten den buru bat haur-widget bat da. `id` batek erroaren atributu bihurtzen du
haurra, dokumentuko adierazpen guztietatik eta Python erditik eskuragarri.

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

- Id bat bakarra da dokumentuan, eta ez du erroaren propietaterik estali behar (`name` `Widget.name` da, beraz
  baztertu egiten da).
- Python-en haurra `prompt.query` da.

## Propietate-lerroak

`name: expression` lerroak propietate bat ezartzen du. Zerbait erreaktiboa irakurtzen duen adierazpena **lotura**
bihurtzen da: berriro ebaluatzen da irakurri duena aldatzen den bakoitzean.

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

Adierazpen bateko izenak ordena honetan ebazten dira:

| Izena | Esanahia |
|---|---|
| `self` | lerroa dagoen widgeta |
| `parent` | widget horren gurasoa |
| `root` | dokumentuak deklaratzen duen osagaia |
| widgetaren beraren propietate bat (`width`, `text`) | propietate hori |
| `id` bat | erroaren haur hori |
| beste edozer | izen global bat: builtin bat edo inportazio bat |

Izen soil batek widgetaren beraren propietatea esan nahi du lehenik: `Label` baten azpian, `text` etiketaren testua
da, nahiz eta `id: text` bat egon. Idatzi `root.text` haurrera iristeko.

Ezer erreaktiborik irakurtzen ez duen lerroa esleipen arrunt bat da (`width: 11`). Inportatutako modulu edo objektu
bat irakurtzen duen lerroa (`SETTINGS.interface.clock`) lotu egiten da, hori alda daitekeelako.

## Behin ezarria: `name = expression`

`:` ordez `=` idazten bada, adierazpena behin ebaluatzen da, widgeta eraikitzen den bitartean, eta emaitza esleitzen
da. Erabili widgetak berak geroago aldatzen duen propietate baterako (panel baten bidea, leiho baten laukizuzena),
lotura batek debekatuko lukeelako.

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

Lotura bizi baten gainean esleitzeak salbuespena jaurtitzen du; beraz, propietate batean nabigatzen duen ezerk ez du
propietate hori lotu behar.

## Deklarazioak

Bost zuzentarau-lerrok gauzak deklaratzen dituzte erroaren klasean. Guztiak erro-blokeko lerroak dira.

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

- `property` balioak adierazpenak dira; mota balio lehenetsitik ondorioztatzen da.
- `style_property` balioak estilo-orriko balioak dira, ez Python: `auto | none`, `0`, `true`.
- `alias` helburuak `id.attribute` erakoak dira, maila bakarrekoak. Alias baten bidez esleitutako lotura bat aliasa
  duen widgetaren aurka ebaluatzen da.
- `class` lerroak oinarriak dagoeneko duen atributu bat izendatu behar du, eta haren balioak inportazioak bakarrik
  erabil ditzake.
- `event Submitted` lerroak klaseari `emits` sarrera bat eta kudeatzaile-izen bat ematen dizkio, `on_submitted`.
  Python erdiak igortzen duen gertaera Python-en deklaratzen da, inoiz ez bietan.

## Kudeatzaileak

Widget bateko `on_<event>: statement` lerroa lerro bakarreko kudeatzaile bat da. Haren argumentu bakarra `event` da;
beti kontsumitzen du gertaera. `await` onartzen da.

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

- Lerro batek widgetaren klaseak igortzen duen gertaera bat bakarrik kudea dezake (`Button` klaseak `ClickEvent`
  igortzen du, beraz `on_click`).
- Sententzia bat baino luzeagoa den oro Python erdiko metodo bat da, eta lerroak hari deitzen dio.
- Kudeatzaile batetik elkarrizketa-koadro bat abiarazteko, eman `spawn` metodoari:
  `on_click: root.spawn(root.edit_link())`. Ez itxaron (await) inoiz elkarrizketa-koadro bati kudeatzaile baten
  barruan.

`id` bat duen haur orok `on_<id>_<event>` metodo bat ere jasotzen du bere klaseak igortzen duen gertaera bakoitzeko.
Sortutakoak ez du ezer egiten; gainidatzi Python erdian:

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

Haur horretako `on_click:` lerro esplizitu batek `on_browse_click` bidea ordezten du.

## Haurraren lerroko forma

Haur baten buruak bere propietateak gako-argumentu gisa eraman ditzake. Bakoitza ordezkatzen duen propietate-lerroa
bihurtzen da; beraz, emaitza bloke-formaren berdina da. Gorputz bat ere etor daiteke ondoren.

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

Buruan ez dira onartzen `id=`, `on_*=` eta blokeak (`style`, `keys`, `anchors`, `when`). Erro-blokeak ez du lerroko
formarik.

## `style:`

Edozein widgetetako `style:` bloke bat widget horrentzat bakarrik den estilo-orriko deklarazio multzo bat da.
Eraikitzean egiaztatzen da; `$variables` aldagaiak programa exekutatzen denean ebazten dira. Ikus
[Estilo-orriak](06-stylesheets.md).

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

Erroan bakarrik: osagaiaren tekla-taula, tekla-zehaztapenetik komandora.

```nml
from navml.commands import CloseWindow, ZoomWindow
from navml.widgets.window import Window

LogWindow(Window):
    keys:
        escape: CloseWindow
        f5: ZoomWindow
        ctrl+k z: ZoomWindow
```

`ctrl+k z` akorde bat da: bi tekla, bata bestearen ondoren. Ikus
[Gertaerak, komandoak eta teklak](05-events-commands-keys.md).

## `commands:`

Erroan bakarrik: osagai honek kudeatzen dituen komandoak, sententzia bana. Komando baten azpiko `enabled:` eta
`checked:` lerroek esaten dute noiz exekuta daitekeen eta menu batek marka jartzen dion ala ez.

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

Lerro bakoitza komandoa entregatzen zaion metodo bihurtzen da konpilatzean (`on_zoom_window`, `on_clear`). Sententzia
bat baino gehiago behar duen kudeatzailea, edo komandoari uko egin behar diona, Python-en geratzen da.

## `anchors:`

Widget bat non dagoen, ertzen bidez esanda. Eraikitzeak `x`/`y`/`width`/`height` lotura bihurtzen ditu.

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

| Gakoa | Esanahia |
|---|---|
| `left`, `top` | gurasoaren hasierako ertzetik barrurako tartea |
| `right`, `bottom` | gurasoaren amaierako ertzetik barrurako tartea; bakarrik badago, widgetak bere tamaina mantentzen du |
| `after: id + gap`, `below: id + gap` | anai-arreba baten amaierako ertzetik hainbeste haratago |
| `before: id + gap`, `above: id + gap` | anai-arreba baten hasierako ertza baino hainbeste lehenago |
| hasiera bat eta amaiera bat ardatz berean | bien artean luzatzen da |
| `fill: N` | lau tarteak |
| `center: horizontal`, `vertical`, `both` | gurasoan zentratuta |

Ainguratutako alde bat ezin da propietate-lerro gisa ere idatzi. Antolamendu baten haurrak antolamenduak kokatzen
ditu, eta ez dute aingurarik hartzen.

## `when` blokeak

`when CONDITION:` blokeak propietate-lerroak (eta gehienez `anchors:` bloke bat) ditu, eta lerro horiek widgetaren
beraren lerroak ordezten dituzte baldintza betetzen den bitartean. Ordezten duen lerro bakoitza blokearen kanpoan ere
idatzita egon behar da.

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

Hainbat `when` bloke badaude, baldintza betetzen duen lehenak irabazten du.

## Izen erreserbatuak

- `self`, `root`, `parent` eta `event` izenek zerbait esan nahi dute adierazpen guztietan; ezein id, propietate edo
  inportaziok ezin ditu hartu.
- `when` gako-hitz bat da; ezein propietatek edo id-k ezin du izen hori izan.
- Sortzaileak bere kabuz idazten duen guztia `_` karaktereaz hasten da; beraz, beste edozein izen libre dago.

## Testuak itzuli egiten dira

`text`, `title`, `label_text`, `items` edo `prompt` propietateei emandako kate-literal bat automatikoki itzultzen da,
eta hizkuntza-aldaketari jarraitzen dio. Beste propietateen kateak (`key:`, `history_id:`) izenak dira, eta idatzita
dauden bezala geratzen dira. Ikus [Itzulpena eta eskuinetik ezkerrerako testua](13-i18n.md).
