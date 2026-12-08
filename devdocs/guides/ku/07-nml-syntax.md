<!-- source: a4f4642c6a46 -->
# Zimanê `.nml`

Belgeyeke `.nml` yek class-a widgetê diyar dike: taybetmendiyên (property) wê, zarokên wê û çawa tên danîn, û
bertekên yek-rêzî li hember bûyeran. Avakirin (build) wê dike Python (binêre [Pêkhate](08-components.md)). Hevoksazî
li ser paşvekişandinê (indentation) ye, wekî ya Kivy; model ya QML e: dareke widgetan ku nirxên taybetmendiyên wan
îfadeyên (expression) ku her dem rojane dimînin in.

## Belgeyeke tevahî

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

Ji jor ber bi jêr: importên Python, şîroveyeke belgekirinê ya `#:`, bloka root ku class û bingeha wê bi nav dike,
taybetmendiyeke diyarkirî, sê rêz ku taybetmendiyên ku bingeh diyar dike datînin, paşê sê zarok, her yek blokeke xwe.

## Qaîdeyên leksîkal

- Blok bi paşvekişandinê, bi valahiyan, çêdibin. Tab xeletiyek e.
- Rêzeke ku bi `:` diqede û piştî wê tiştek tune, blokekê vedike.
- Rêzeke mantiqî tenê heta ku kevanek vekirî be didome, wekî di Python de.
- `#` tenê gava valahiyek, dawiya rêzê an `:` li pey wê were şîroveyekê dide destpêkirin, ji ber vê `#1e1e2e` di
  bloka `style:` de rengek e.
- Rêzên `#:` ên rasterast li ser diyarkirinekê, rêzeke taybetmendiyê an zarokekê belgekirina wê ne. Generator wan
  kopî dike nav Python-a ku dinivîse.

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

## Import û bloka root

Belgeyek cureyên xwe bi rêzên asayî yên Python `from ... import ...` bi nav dike, ku wekî xwe di modula çêkirî
(generated) de tên kopîkirin. `import *` û `from __future__` tên redkirin.

Serê bloka root class-ê bi nav dike. `Name(Base):` ji class-eke importkirî tê derxistin; `Name:` a tazî ji
[`Widget`](../../reference/navkit/widget.md#widget) tê derxistin.

```nml
from navml.widgets.window import Window

#: A window on the desktop.
NotesWindow(Window):
    title: "Notes"
```

- Bloka root `id` nagire: di her îfadeyê de ew `root` e.
- `Banner:` a tazî binivîse, qet ne `Banner(Widget):`; bingeheke bi nav divê were import kirin.
- Divê cureyê zarokekê bê argûman were avakirin: bloka zarokekê dibe `Type(parent=self)`.

## Zarok û id

Serekî bi tîpa mezin di nav blokekê de widgeteke zarok e. `id` wê dike atrîbuteke root, ku ji her îfadeya belgeyê
û ji nîvê Python ve digihîjê.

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

- Id di belgeyê de yekane ye û divê taybetmendiyeke root veneşêre (`name` `Widget.name` e, ji ber vê tê
  redkirin).
- Di Python de zarok `prompt.query` e.

## Rêzên taybetmendiyan

`name: expression` taybetmendiyekê datîne. Îfadeyeke ku tiştekî reaktîf dixwîne dibe **girêdan** (binding): her gava
tiştê ku xwendiye biguhere, ji nû ve tê hesibandin.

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

Nav di îfadeyekê de bi vê rêzê tên çareserkirin:

| Nav | Wate |
|---|---|
| `self` | widgeta ku rêz li ser wê ye |
| `parent` | dêûbavê wê widgetê |
| `root` | pêkhateya (component) ku belge diyar dike |
| taybetmendiyeke widgetê bi xwe (`width`, `text`) | ew taybetmendî |
| `id` yek | ew zaroka root |
| her tiştekî din | globalek: builtin an importek |

Navekî tazî pêşî taybetmendiya widgetê bi xwe ye: di bin `Label` de, `text` sernavê label-ê ye her çend `id: text`
hebe jî. Ji bo gihîştina zarokê `root.text` binivîse.

Rêzeke ku tiştekî reaktîf naxwîne danîneke asayî ye (`width: 11`). Rêzeke ku modul an objeyeke importkirî dixwîne
(`SETTINGS.interface.clock`) tê girêdan, ji ber ku ew dikare biguhere.

## Carekê danîn: `name = expression`

`=` li şûna `:` îfadeyê carekê, dema widget tê avakirin, dihesibîne û encamê datîne. Wê ji bo taybetmendiyeke ku
widget bi xwe paşê diguherîne (riya panelekê, çargoşeya paceyekê) bi kar bîne, ku girêdanek wê qedexe dike.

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

Dayîna nirxekê li ser girêdaneke zindî îstîsnayekê davêje, ji ber vê her tiştê ku di nav taybetmendiyekê de digere
divê wê girê nede.

## Diyarkirin

Pênc rêzên rêwerzê (directive) tiştan li ser class-a root diyar dikin. Hemû rêzên bloka root in.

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

- Nirxên `property` îfade ne; cure ji nirxa standard tê derxistin.
- Nirxên `style_property` nirxên pelê şêwazan in, ne Python: `auto | none`, `0`, `true`.
- Armancên `alias` `id.attribute` in, kûrahiya wan yek ast. Girêdaneke ku bi nasnavekê (alias) tê dayîn li hember
  widgeta xwedî nasnav tê hesibandin.
- Divê `class` atrîbuteke ku bingeh jixwe heye bi nav bike, û nirxa wê tenê dikare importan bi kar bîne.
- `event Submitted` têketineke `emits` û navekî handlerê, `on_submitted`, dide class-ê. Bûyereke ku nîvê Python
  dişîne li şûna vê di Python de tê diyarkirin, qet ne di herduyan de.

## Handler

`on_<event>: statement` li ser widgetekê handlerekî (destgirê bûyeran) yek-rêzî ye. Argûmana wê ya yekane `event` e;
ew her dem bûyerê dixwe. `await` destûr e.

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

- Rêzek tenê dikare bûyereke ku class-a widgetê dişîne bi dest bixe (`Button` `ClickEvent` dişîne, ji ber vê
  `on_click`).
- Her tiştê ji gotinekê (statement) dirêjtir metodek e di nîvê Python de, ku rêz wê bang dike.
- Ji bo destpêkirina diyalogekê ji handlerekê, wê bide `spawn`: `on_click: root.spawn(root.edit_link())`. Qet di
  handlerekê de li diyalogekê `await` neke.

Her zarokeke bi `id` ji bo her bûyera ku class-a wê dişîne metodeke `on_<id>_<event>` jî digire. Ya çêkirî tiştekî
nake; wê di nîvê Python de override bike:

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

Rêzeke eşkere ya `on_click:` li ser wê zarokê şûna riya `on_browse_click` digire.

## Forma zarokê ya inline

Serê zarokekê dikare taybetmendiyên wê wekî argûmanên keyword hilgire. Her yek dibe rêza taybetmendiyê ku li şûna
wê ye, ji ber vê encam wekî forma blokê ye. Laşek dîsa jî dikare li pey were.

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

Li ser serî destûr nîn in: `id=`, `on_*=`, û blok (`style`, `keys`, `anchors`, `when`). Bloka root forma inline tune.

## `style:`

Bloka `style:` li ser her widgetê komeke danezanên pelê şêwazan e ji bo wê widgetê tenê. Dema avakirinê tê
kontrolkirin; `$variables` gava bername dimeşe tên çareserkirin. Binêre [Pelên şêwazan](06-stylesheets.md).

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

Tenê li ser root: tabloya bişkojkan a pêkhateyê, ji danasîna bişkojkê ber bi fermanê.

```nml
from navml.commands import CloseWindow, ZoomWindow
from navml.widgets.window import Window

LogWindow(Window):
    keys:
        escape: CloseWindow
        f5: ZoomWindow
        ctrl+k z: ZoomWindow
```

`ctrl+k z` akordek e: du bişkojk li pey hev. Binêre [Bûyer, ferman û bişkojk](05-events-commands-keys.md).

## `commands:`

Tenê li ser root: fermanên ku ev pêkhate bi dest dixe, her yek gotinek. Rêzên `enabled:` û `checked:` di bin
fermanekê de dibêjin kengî dikare bimeşe û gelo menu nîşanekê (tick) li ber datîne.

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

Her rêz dibe metoda ku ferman jê re tê radestkirin (`on_zoom_window`, `on_clear`). Handlerekî ku ji gotinekê zêdetir
hewce dike, an divê fermanê red bike, di Python de dimîne.

## `anchors:`

Cihê widgetekê, bi keviyan tê gotin. Avakirin wan dike girêdanên `x`/`y`/`width`/`height`.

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

| Kilît | Wate |
|---|---|
| `left`, `top` | dûrahiya ji keviya destpêkê ya dêûbav |
| `right`, `bottom` | dûrahiya ji keviya dawiyê ya dêûbav; bi tena serê xwe, widget mezinahiya xwe diparêze |
| `after: id + gap`, `below: id + gap` | ewqas derbasî keviya dawiyê ya hevalbirekê (sibling) |
| `before: id + gap`, `above: id + gap` | ewqas berî keviya destpêkê ya hevalbirekê |
| destpêkek û dawiyek li ser yek eksenê | di navbera wan de dirêj dibe |
| `fill: N` | her çar dûrahî |
| `center: horizontal`, `vertical`, `both` | di nîvê dêûbav de |

Aliyekî lengerkirî nikare wekî rêzeke taybetmendiyê jî were nivîsandin. Zarokên rêzkirinekê (layout) ji aliyê
rêzkirinê ve tên danîn û lenger (anchor) nagirin.

## Blokên `when`

`when CONDITION:` rêzên taybetmendiyan (û herî zêde yek bloka `anchors:`) digire ku heta şert rast be şûna yên
widgetê bi xwe digirin. Divê her rêza ku ew şûna wê digire li derveyî wê jî were nivîsandin.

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

Çend blokên `when`: ya yekem ku şerta wê rast e bi ser dikeve.

## Navên parastî

- `self`, `root`, `parent` û `event` di her îfadeyê de wateyekê didin; tu id, taybetmendî an import nikare wan
  bigire.
- `when` peyveke sereke (keyword) e; tu taybetmendî an id nikare bi vî navî be.
- Her tiştê ku generator ji bo xwe dinivîse bi `_` dest pê dike, ji ber vê her navekî din azad e.

## Sernav tên wergerandin

Literaleke rêzikê (string) ku ji `text`, `title`, `label_text`, `items` an `prompt` re tê dayîn bixweber tê
wergerandin û li pey guhertina zimên diçe. Rêzikên taybetmendiyên din (`key:`, `history_id:`) nav in û wekî xwe
dimînin. Binêre [Werger û nivîsa ji rastê ber bi çepê](13-i18n.md).
