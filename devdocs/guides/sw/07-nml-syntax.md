<!-- source: a4f4642c6a46 -->
# Lugha ya `.nml`

Hati ya `.nml` hutangaza darasa moja la wijeti: sifa zake, watoto wake na jinsi wanavyowekwa, na miitikio ya mstari mmoja kwa matukio. Ujenzi huigeuza kuwa Python (tazama [Vijenzi](08-components.md)). Sintaksia inategemea ujongezaji, kama ya Kivy; modeli ni ya QML: mti wa wijeti ambazo thamani za sifa zake ni semi zinazobaki za kisasa.

## Hati nzima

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

Kutoka juu hadi chini: uingizaji wa Python, maoni ya hati ya `#:`, kizuizi cha mzizi kinachotaja darasa na darasa lake msingi, sifa iliyotangazwa, mistari mitatu inayoweka sifa ambazo darasa msingi hutangaza, kisha watoto watatu, kila mmoja kizuizi chake.

## Kanuni za kileksika

- Vizuizi (blocks) huundwa kwa ujongezaji, kwa nafasi. Tab ni hitilafu.
- Mstari unaoishia kwa `:` bila chochote baada yake hufungua kizuizi.
- Mstari wa kimantiki huendelea tu wakati bano liko wazi, kama katika Python.
- `#` huanzisha maoni tu pale nafasi, mwisho wa mstari au `:` vinapoifuata, kwa hiyo `#1e1e2e` katika kizuizi cha `style:` ni rangi.
- Mistari ya `#:` iliyo moja kwa moja juu ya tamko, mstari wa sifa au mtoto ni nyaraka zake. Kizalishaji huinakili katika Python kinachoandika.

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

## Uingizaji na kizuizi cha mzizi

Hati hutaja aina zake kwa mistari ya kawaida ya Python `from ... import ...`, inayonakiliwa neno kwa neno katika moduli iliyozalishwa. `import *` na `from __future__` hukataliwa.

Kichwa cha kizuizi cha mzizi hutaja darasa. `Name(Base):` hurithi kutoka kwa darasa lililoingizwa; `Name:` pekee hurithi kutoka kwa [`Widget`](../../reference/navkit/widget.md#widget).

```nml
from navml.widgets.window import Window

#: A window on the desktop.
NotesWindow(Window):
    title: "Notes"
```

- Kizuizi cha mzizi hakichukui `id`: ni `root` katika kila usemi.
- Andika `Banner:` pekee, kamwe `Banner(Widget):`; darasa msingi lenye jina lazima liwe limeingizwa.
- Aina ya mtoto lazima iweze kuundwa bila hoja: kizuizi cha mtoto hukusanywa kuwa `Type(parent=self)`.

## Watoto na id

Kichwa kinachoanza kwa herufi kubwa ndani ya kizuizi ni wijeti mtoto. `id` huifanya kuwa atribuuti ya mzizi, inayofikiwa kutoka kwa kila usemi katika hati na kutoka kwa nusu ya Python.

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

- Id ni ya kipekee katika hati na haipaswi kuficha sifa ya mzizi (`name` ni `Widget.name`, kwa hiyo hukataliwa).
- Katika Python mtoto ni `prompt.query`.

## Mistari ya sifa

`name: expression` huweka sifa. Usemi unaosoma chochote tendaji huwa **ufungaji** (binding): hukokotolewa upya kila wakati kile ulichosoma kinapobadilika.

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

Majina katika usemi hutatuliwa kwa mpangilio huu:

| Jina | Maana yake |
|---|---|
| `self` | wijeti ambayo mstari uko juu yake |
| `parent` | mzazi wa wijeti hiyo |
| `root` | kijenzi ambacho hati hutangaza |
| sifa ya wijeti yenyewe (`width`, `text`) | sifa hiyo |
| `id` | mtoto huyo wa mzizi |
| kitu kingine chochote | jina la kimataifa (global): kilichojengewa ndani (builtin) au kilichoingizwa |

Jina pekee humaanisha kwanza sifa ya wijeti yenyewe: chini ya `Label`, `text` ni maandishi ya lebo hata kama kuna `id: text`. Andika `root.text` ili kumfikia mtoto.

Mstari usiosoma chochote tendaji ni ugawaji wa kawaida (`width: 11`). Mstari unaosoma moduli au kitu kilichoingizwa (`SETTINGS.interface.clock`) hufungwa, kwa kuwa hicho kinaweza kubadilika.

## Weka mara moja: `name = expression`

`=` badala ya `:` hukokotoa usemi mara moja, wakati wijeti inajengwa, na hugawa matokeo. Itumie kwa sifa ambayo wijeti yenyewe huibadilisha baadaye (njia ya paneli, mstatili wa dirisha), jambo ambalo ufungaji ungelikataza.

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

Kugawa thamani juu ya ufungaji ulio hai hutupa hitilafu, kwa hiyo chochote kinachopitia sifa hakipaswi kuifunga.

## Matamko

Mistari mitano ya maagizo hutangaza vitu kwenye darasa la mzizi. Yote ni mistari ya kizuizi cha mzizi.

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

- Thamani za `property` ni semi; aina hukisiwa kutoka kwa thamani chaguomsingi.
- Thamani za `style_property` ni thamani za laha ya mitindo, si Python: `auto | none`, `0`, `true`.
- Shabaha za `alias` ni `id.attribute`, ngazi moja tu. Ufungaji unaogawiwa kupitia jina mbadala hukokotolewa dhidi ya wijeti yenye jina hilo mbadala.
- `class` lazima itaje atribuuti ambayo darasa msingi tayari linayo, na thamani yake inaweza kutumia uingizaji pekee.
- `event Submitted` hulipa darasa ingizo la `emits` na jina la kishughulikiaji, `on_submitted`. Tukio ambalo nusu ya Python hutoa hutangazwa katika Python badala yake, kamwe si katika zote mbili.

## Vishughulikiaji

`on_<event>: statement` kwenye wijeti ni kishughulikiaji cha mstari mmoja. Hoja yake moja ni `event`; daima hulitumia (consume) tukio. `await` inaruhusiwa.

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

- Mstari unaweza kushughulikia tu tukio ambalo darasa la wijeti hutoa (`Button` hutoa `ClickEvent`, kwa hiyo `on_click`).
- Chochote kirefu kuliko kauli moja ni mbinu katika nusu ya Python, ambayo mstari huiita.
- Ili kuanzisha kisanduku cha mazungumzo kutoka kwa kishughulikiaji, kikabidhi kwa `spawn`: `on_click: root.spawn(root.edit_link())`. Kamwe usisubiri (await) kisanduku ndani ya kishughulikiaji.

Kila mtoto mwenye `id` pia hupata mbinu ya `on_<id>_<event>` kwa kila tukio ambalo darasa lake hutoa. Ile iliyozalishwa haifanyi chochote; ibatilishe (override) katika nusu ya Python:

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

Mstari wa wazi wa `on_click:` kwenye mtoto huyo huchukua nafasi ya njia ya `on_browse_click`.

## Umbo la mtoto la ndani ya mstari

Kichwa cha mtoto kinaweza kubeba sifa zake kama hoja za maneno muhimu (keyword arguments). Kila moja huwa mstari wa sifa inaowakilisha, kwa hiyo matokeo ni sawa na umbo la kizuizi. Mwili bado unaweza kufuata.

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

Hairuhusiwi kwenye kichwa: `id=`, `on_*=`, na vizuizi (`style`, `keys`, `anchors`, `when`). Kizuizi cha mzizi hakina umbo la ndani ya mstari.

## `style:`

Kizuizi cha `style:` kwenye wijeti yoyote ni seti ya matamko ya laha ya mitindo kwa ajili ya wijeti hiyo pekee. Hukaguliwa wakati wa ujenzi; `$variables` hutatuliwa programu inapoendeshwa. Tazama [Laha za mitindo](06-stylesheets.md).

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

Kwenye mzizi pekee: jedwali la vitufe la kijenzi, kutoka maelezo ya kitufe hadi amri.

```nml
from navml.commands import CloseWindow, ZoomWindow
from navml.widgets.window import Window

LogWindow(Window):
    keys:
        escape: CloseWindow
        f5: ZoomWindow
        ctrl+k z: ZoomWindow
```

`ctrl+k z` ni chord: vitufe viwili kwa zamu. Tazama [Matukio, amri na vitufe](05-events-commands-keys.md).

## `commands:`

Kwenye mzizi pekee: amri ambazo kijenzi hiki hushughulikia, kauli moja kila moja. Mistari ya `enabled:` na `checked:` chini ya amri husema lini inaweza kutekelezwa na kama menyu huiwekea tiki.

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

Kila mstari hukusanywa kuwa mbinu ambayo amri hupelekwa kwayo (`on_zoom_window`, `on_clear`). Kishughulikiaji kinachohitaji zaidi ya kauli moja, au kinachopaswa kukataa amri, hubaki katika Python.

## `anchors:`

Mahali wijeti ilipo, kunakoelezwa kwa kingo. Ujenzi huzigeuza nanga hizi kuwa ufungaji wa `x`/`y`/`width`/`height`.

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

| Ufunguo | Maana yake |
|---|---|
| `left`, `top` | umbali kutoka ukingo wa mwanzo wa mzazi |
| `right`, `bottom` | umbali kutoka ukingo wa mwisho wa mzazi; peke yake, wijeti huhifadhi ukubwa wake |
| `after: id + gap`, `below: id + gap` | umbali huo kupita ukingo wa mwisho wa ndugu |
| `before: id + gap`, `above: id + gap` | umbali huo kabla ya ukingo wa mwanzo wa ndugu |
| mwanzo na mwisho kwenye mhimili mmoja | nyoosha kati yake |
| `fill: N` | umbali wote wanne |
| `center: horizontal`, `vertical`, `both` | katikati ya mzazi |

Upande uliotiwa nanga hauwezi pia kuandikwa kama mstari wa sifa. Watoto wa muundo (layout) huwekwa na muundo huo na hawachukui nanga.

## Vizuizi vya `when`

`when CONDITION:` hushikilia mistari ya sifa (na si zaidi ya kizuizi kimoja cha `anchors:`) inayochukua nafasi ya mistari ya wijeti yenyewe wakati sharti linatimia. Kila mstari unaouchukulia nafasi lazima pia uandikwe nje yake.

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

Vizuizi kadhaa vya `when`: cha kwanza ambacho sharti lake linatimia hushinda.

## Majina yaliyohifadhiwa

- `self`, `root`, `parent` na `event` yana maana katika kila usemi; hakuna id, sifa wala uingizaji unaoweza kuyachukua.
- `when` ni neno kuu; hakuna sifa wala id inayoweza kuitwa hivyo.
- Kila kitu ambacho kizalishaji hujiandikia huanza kwa `_`, kwa hiyo jina lingine lolote liko huru.

## Maandishi hutafsiriwa

Mfuatano halisi wa herufi (string literal) unaopewa `text`, `title`, `label_text`, `items` au `prompt` hutafsiriwa kiotomatiki na hufuata mabadiliko ya lugha. Mifuatano ya sifa nyingine (`key:`, `history_id:`) ni majina na hubaki kama ilivyoandikwa. Tazama [Tafsiri na maandishi ya kulia kwenda kushoto](13-i18n.md).
