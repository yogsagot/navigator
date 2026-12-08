<!-- source: a4f4642c6a46 -->
# Ang wikang `.nml`

Ang isang `.nml` na dokumento ay nagdedeklara ng iisang widget class: ang mga property nito, ang mga anak nito at kung
paano sila inilalagay, at mga isang-linyang tugon sa mga event. Ginagawa itong Python ng build (tingnan ang
[Mga component](08-components.md)). Nakabatay sa indentation ang syntax, gaya ng sa Kivy; ang modelo ay sa QML: isang
puno ng mga widget na ang mga value ng property ay mga expression na laging napapanahon.

## Isang buong dokumento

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

Mula itaas pababa: mga import ng Python, isang `#:` doc comment, ang root block na nagpapangalan sa class at sa base
nito, isang idineklarang property, tatlong linyang nagse-set ng mga property na idinedeklara ng base, at pagkatapos ay
tatlong anak, bawat isa ay sariling block.

## Mga tuntuning leksikal

- Gawa ang mga block sa indentation, gamit ang mga space. Error ang tab.
- Ang linyang nagtatapos sa `:` na walang kasunod ay nagbubukas ng block.
- Nagpapatuloy ang isang lohikal na linya habang may bukas na bracket lamang, gaya ng sa Python.
- Nagsisimula ng comment ang `#` kapag ang kasunod nito ay space, dulo ng linya o `:` lamang, kaya ang `#1e1e2e` sa
  isang `style:` block ay isang kulay.
- Ang mga linyang `#:` na nasa mismong itaas ng isang deklarasyon, isang linya ng property o isang anak ay ang
  dokumentasyon nito. Kinokopya ng generator ang mga ito sa Python na isinusulat nito.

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

## Mga import at ang root block

Pinangangalanan ng isang dokumento ang mga type nito gamit ang karaniwang mga linyang `from ... import ...` ng Python,
na kinokopya nang eksakto sa generated na module. Tinatanggihan ang `import *` at ang `from __future__`.

Pinangangalanan ng ulo ng root block ang class. Ang `Name(Base):` ay nagmumula sa isang na-import na class; ang bare na
`Name:` ay nagmumula sa [`Widget`](../../reference/navkit/widget.md#widget).

```nml
from navml.widgets.window import Window

#: A window on the desktop.
NotesWindow(Window):
    title: "Notes"
```

- Walang `id` ang root block: ito ang `root` sa bawat expression.
- Isulat ang bare na `Banner:`, hindi kailanman ang `Banner(Widget):`; kailangang na-import ang isang base na may
  pangalan.
- Kailangang malikha ang type ng isang anak nang walang argument: ang block ng anak ay nako-compile sa
  `Type(parent=self)`.

## Mga anak at mga id

Ang ulong nagsisimula sa malaking titik sa loob ng isang block ay isang anak na widget. Ginagawa ito ng `id` na isang
attribute ng root, na naaabot mula sa bawat expression sa dokumento at mula sa Python half.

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

- Natatangi ang isang id sa dokumento at hindi dapat tumakip sa isang property ng root (ang `name` ay `Widget.name`,
  kaya tinatanggihan ito).
- Sa Python, ang anak ay `prompt.query`.

## Mga linya ng property

Nagse-set ng property ang `name: expression`. Ang expression na bumabasa ng anumang reactive ay nagiging **binding**:
sinusuri itong muli tuwing nagbabago ang binasa nito.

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

Nireresolba ang mga pangalan sa isang expression sa ganitong ayos:

| Pangalan | Kahulugan |
|---|---|
| `self` | ang widget na kinaroroonan ng linya |
| `parent` | ang parent ng widget na iyon |
| `root` | ang component na idinedeklara ng dokumento |
| isang property ng widget mismo (`width`, `text`) | ang property na iyon |
| isang `id` | ang anak na iyon ng root |
| anupaman | isang global: isang builtin o isang import |

Ang bare na pangalan ay nangangahulugan muna ng sariling property ng widget: sa ilalim ng isang `Label`, ang `text` ay
ang caption ng label kahit may `id: text`. Isulat ang `root.text` para maabot ang anak.

Ang linyang walang binabasang reactive ay isang plain na assignment (`width: 11`). Ang linyang bumabasa ng isang
na-import na module o object (`SETTINGS.interface.clock`) ay naka-bind, dahil maaaring magbago iyon.

## Isang beses na pag-set: `name = expression`

Ang `=` sa halip na `:` ay sinusuri ang expression nang isang beses, habang binubuo ang widget, at ina-assign ang
resulta. Gamitin ito para sa property na binabago mismo ng widget sa kalaunan (ang path ng isang panel, ang
parihaba ng isang window), na ipagbabawal ng isang binding.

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

Nagre-raise ng exception ang pag-assign sa ibabaw ng isang buhay na binding, kaya ang anumang nagna-navigate ng isang
property ay hindi dapat mag-bind dito.

## Mga deklarasyon

Limang linya ng direktiba ang nagdedeklara ng mga bagay sa class ng root. Lahat ay mga linya ng root block.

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

- Mga expression ang mga value ng `property`; hinuhulaan ang type mula sa default.
- Ang mga value ng `style_property` ay mga value ng stylesheet, hindi Python: `auto | none`, `0`, `true`.
- Ang mga target ng `alias` ay `id.attribute`, isang antas lamang ang lalim. Ang binding na ina-assign sa pamamagitan
  ng alias ay sinusuri laban sa widget na may alias.
- Kailangang pangalanan ng `class` ang isang attribute na mayroon na ang base, at ang value nito ay maaari lamang
  gumamit ng mga import.
- Binibigyan ng `event Submitted` ang class ng isang entry sa `emits` at ng isang pangalan ng handler, ang
  `on_submitted`. Ang event na ine-emit ng Python half ay idinedeklara sa Python, hindi kailanman sa pareho.

## Mga handler

Ang `on_<event>: statement` sa isang widget ay isang isang-linyang handler. Ang nag-iisang argument nito ay `event`;
lagi nitong kinukonsumo ang event. Pinapayagan ang `await`.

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

- Ang isang linya ay maaari lamang humawak ng event na ine-emit ng class ng widget (nag-e-emit ang `Button` ng
  `ClickEvent`, kaya `on_click`).
- Ang anumang mas mahaba sa isang statement ay isang method sa Python half, na tinatawag ng linya.
- Para magsimula ng dialog mula sa isang handler, ipasa ito sa `spawn`: `on_click: root.spawn(root.edit_link())`.
  Huwag kailanman mag-await ng dialog sa loob ng isang handler.

Bawat anak na may `id` ay nakakakuha rin ng method na `on_<id>_<event>` para sa bawat event na ine-emit ng class nito.
Walang ginagawa ang generated na method; i-override ito sa Python half:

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

Pinapalitan ng tahasang linyang `on_click:` sa anak na iyon ang rutang `on_browse_click`.

## Ang inline na anyo ng anak

Maaaring dalhin ng ulo ng isang anak ang mga property nito bilang mga keyword argument. Nagiging linya ng property
ang bawat isa, kaya pareho ang resulta sa anyong block. Maaari pa ring sumunod ang isang body.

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

Hindi pinapayagan sa ulo: ang `id=`, ang `on_*=`, at ang mga block (`style`, `keys`, `anchors`, `when`). Walang inline
na anyo ang root block.

## `style:`

Ang `style:` block sa anumang widget ay isang hanay ng mga deklarasyon ng stylesheet para sa widget na iyon lamang.
Sinusuri ito sa oras ng build; nireresolba ang mga `$variables` kapag tumatakbo ang programa. Tingnan ang
[Mga stylesheet](06-stylesheets.md).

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

Sa root lamang: ang key table ng component, mula key spec patungong utos.

```nml
from navml.commands import CloseWindow, ZoomWindow
from navml.widgets.window import Window

LogWindow(Window):
    keys:
        escape: CloseWindow
        f5: ZoomWindow
        ctrl+k z: ZoomWindow
```

Ang `ctrl+k z` ay isang chord: dalawang key na sunud-sunod. Tingnan ang
[Mga event, utos at key](05-events-commands-keys.md).

## `commands:`

Sa root lamang: ang mga utos na hinahawakan ng component na ito, tig-isang statement bawat isa. Ang mga linyang
`enabled:` at `checked:` sa ilalim ng isang utos ay nagsasabi kung kailan ito maaaring tumakbo at kung lalagyan ito
ng tsek ng isang menu.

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

Nako-compile ang bawat linya sa method na pinaghahatiran ng utos (`on_zoom_window`, `on_clear`). Ang handler na
nangangailangan ng higit sa isang statement, o kailangang tumanggi sa utos, ay nananatili sa Python.

## `anchors:`

Kung saan nakapuwesto ang isang widget, sinasabi bilang mga gilid. Ginagawa ng build ang mga ito na mga binding ng
`x`/`y`/`width`/`height`.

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

| Key | Kahulugan |
|---|---|
| `left`, `top` | layo mula sa simulang gilid ng parent |
| `right`, `bottom` | layo mula sa dulong gilid ng parent; kung nag-iisa, pinananatili ng widget ang laki nito |
| `after: id + gap`, `below: id + gap` | ganoong layo lampas sa dulong gilid ng isang kapatid |
| `before: id + gap`, `above: id + gap` | ganoong layo bago ang simulang gilid ng isang kapatid |
| isang simula at isang dulo sa iisang axis | binabanat sa pagitan ng dalawa |
| `fill: N` | lahat ng apat na layo |
| `center: horizontal`, `vertical`, `both` | nakagitna sa parent |

Ang gilid na naka-anchor ay hindi na rin maaaring isulat bilang linya ng property. Ang mga anak ng isang layout ay
inilalagay ng layout at hindi tumatanggap ng anchors.

## Mga `when` block

Ang `when CONDITION:` ay naglalaman ng mga linya ng property (at hanggang isang `anchors:` block) na pumapalit sa
sariling mga linya ng widget habang totoo ang kondisyon. Bawat linyang pinapalitan nito ay kailangang nakasulat din sa
labas nito.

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

Kapag may ilang `when` block: nananalo ang una na ang kondisyon ay totoo.

## Mga nakareserbang pangalan

- May kahulugan ang `self`, `root`, `parent` at `event` sa bawat expression; walang id, property o import na maaaring
  gumamit ng mga ito.
- Keyword ang `when`; walang property o id na maaaring tawaging ganoon.
- Nagsisimula sa `_` ang lahat ng isinusulat ng generator para sa sarili nito, kaya malaya ang anumang ibang pangalan.

## Isinasalin ang mga caption

Ang string literal na ibinibigay sa `text`, `title`, `label_text`, `items` o `prompt` ay awtomatikong isinasalin at
sumusunod sa pagpapalit ng wika. Ang mga string ng ibang property (`key:`, `history_id:`) ay mga pangalan at
nananatili gaya ng pagkakasulat. Tingnan ang [Pagsasalin at tekstong kanan pakaliwa](13-i18n.md).
