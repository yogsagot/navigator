<!-- source: a4f4642c6a46 -->
# `.nml` լեզուն

`.nml` փաստաթուղթը հայտարարում է մեկ վիջեթի դաս. նրա հատկությունները, երեխաները և դրանց տեղադրումը, ինչպես նաև իրադարձություններին մեկտողանի արձագանքները։ Կառուցումը (build) այն վերածում է Python-ի (տե՛ս [Բաղադրիչներ](08-components.md))։ Շարահյուսությունը հիմնված է խորքի (indentation) վրա, ինչպես Kivy-ում, իսկ մոդելը QML-ինն է. վիջեթների ծառ, որոնց հատկությունների արժեքները արտահայտություններ են, որոնք մշտապես մնում են արդիական։

## Ամբողջական փաստաթուղթ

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

Վերևից ներքև՝ Python-ի ներմուծումներ, `#:` փաստաթղթային մեկնաբանություն, արմատային բլոկը, որն անվանում է դասը և նրա բազային դասը, մեկ հայտարարված հատկություն, երեք տող, որոնք սահմանում են բազային դասի հայտարարած հատկություններ, ապա երեք երեխա, յուրաքանչյուրը՝ իր սեփական բլոկով։

## Լեքսիկական կանոններ

- Բլոկները կազմվում են խորքով՝ բացատներով։ Տաբուլյացիան սխալ է։
- Տողը, որն ավարտվում է `:` նշանով և դրանից հետո ոչինչ չունի, բացում է բլոկ։
- Տրամաբանական տողը շարունակվում է միայն այնքան ժամանակ, քանի դեռ փակագիծը բաց է, ինչպես Python-ում։
- `#` նշանը մեկնաբանություն է սկսում միայն այն դեպքում, երբ նրան հաջորդում է բացատ, տողի վերջը կամ `:`, ուստի `style:` բլոկում `#1e1e2e` արժեքը գույն է։
- Հայտարարության, հատկության տողի կամ երեխայի անմիջապես վերևում գտնվող `#:` տողերը նրա փաստաթղթավորումն են։ Գեներատորը դրանք պատճենում է իր գրած Python կոդի մեջ։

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

## Ներմուծումներ և արմատային բլոկը

Փաստաթուղթն իր տիպերն անվանում է Python-ի սովորական `from ... import ...` տողերով, որոնք անփոփոխ պատճենվում են գեներացված մոդուլի մեջ։ `import *` և `from __future__` տողերը մերժվում են։

Արմատային բլոկի գլուխն անվանում է դասը։ `Name(Base):` ձևը ժառանգում է ներմուծված դասից, իսկ պարզ `Name:` ձևը՝ [`Widget`](../../reference/navkit/widget.md#widget) դասից։

```nml
from navml.widgets.window import Window

#: A window on the desktop.
NotesWindow(Window):
    title: "Notes"
```

- Արմատային բլոկը `id` չի ընդունում. յուրաքանչյուր արտահայտության մեջ այն `root` է։
- Գրեք պարզապես `Banner:`, երբեք՝ `Banner(Widget):`. անվանված բազային դասը պետք է ներմուծված լինի։
- Երեխայի տիպը պետք է հնարավոր լինի ստեղծել առանց արգումենտների. երեխայի բլոկը կոմպիլացվում է որպես `Type(parent=self)`։

## Երեխաներ և id-ներ

Բլոկի ներսում մեծատառով սկսվող գլուխը երեխա վիջեթ է։ `id` տողն այն դարձնում է արմատի ատրիբուտ, որը հասանելի է փաստաթղթի բոլոր արտահայտություններից և Python կեսից։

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

- id-ն եզակի է փաստաթղթում և չպետք է ծածկի արմատի որևէ հատկություն (`name` անունը `Widget.name` հատկությունն է, ուստի այն մերժվում է)։
- Python-ում երեխան `prompt.query` է։

## Հատկությունների տողեր

`name: expression` տողը սահմանում է հատկություն։ Արտահայտությունը, որը կարդում է որևէ ռեակտիվ բան, դառնում է **կապում**. այն նորից հաշվարկվում է ամեն անգամ, երբ փոխվում է այն, ինչ նա կարդացել է։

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

Արտահայտության մեջ անունները որոշվում են հետևյալ հերթականությամբ.

| Անուն | Նշանակում է |
|---|---|
| `self` | վիջեթը, որի վրա գտնվում է տողը |
| `parent` | այդ վիջեթի ծնողը |
| `root` | բաղադրիչը, որը փաստաթուղթը հայտարարում է |
| հենց վիջեթի հատկությունը (`width`, `text`) | այդ հատկությունը |
| որևէ `id` | արմատի այդ երեխան |
| մնացած ամեն ինչ | գլոբալ անուն. ներկառուցված (builtin) կամ ներմուծված |

Պարզ անունը նախ նշանակում է վիջեթի սեփական հատկությունը. `Label` բլոկի ներսում `text` անունը պիտակի մակագրությունն է, նույնիսկ եթե կա `id: text`։ Երեխային հասնելու համար գրեք `root.text`։

Տողը, որը ոչ մի ռեակտիվ բան չի կարդում, պարզ վերագրում է (`width: 11`)։ Ներմուծված մոդուլ կամ օբյեկտ կարդացող տողը (`SETTINGS.interface.clock`) կապվում է, քանի որ դա կարող է փոխվել։

## Մեկ անգամ սահմանում. `name = expression`

`=` նշանը `:` նշանի փոխարեն արտահայտությունը հաշվարկում է մեկ անգամ՝ վիջեթի կառուցման ժամանակ, և վերագրում է արդյունքը։ Օգտագործեք այն այնպիսի հատկության համար, որը վիջեթն ինքը հետագայում փոխում է (վահանակի ուղին, պատուհանի ուղղանկյունը), ինչը կապումը կարգելեր։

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

Կենդանի կապման վրա վերագրելը բացառություն է նետում, ուստի հատկությունը, որը փոխվում է նավարկման ընթացքում, չպետք է կապվի։

## Հայտարարություններ

Հինգ դիրեկտիվ տող հայտարարություններ են անում արմատի դասի վրա։ Բոլորը արմատային բլոկի տողեր են։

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

- `property` տողերի արժեքները արտահայտություններ են. տիպը եզրակացվում է լռելյայն արժեքից։
- `style_property` տողերի արժեքները ոճերի աղյուսակի արժեքներ են, ոչ թե Python. `auto | none`, `0`, `true`։
- `alias` տողերի թիրախները `id.attribute` ձևի են՝ մեկ մակարդակ խորությամբ։ Այլանվան միջոցով վերագրված կապումը հաշվարկվում է այլանունը հայտարարող վիջեթի նկատմամբ։
- `class` տողը պետք է անվանի ատրիբուտ, որն արդեն ունի բազային դասը, և նրա արժեքը կարող է օգտագործել միայն ներմուծումները։
- `event Submitted` տողը դասին տալիս է `emits` գրառում և մշակիչի անուն՝ `on_submitted`։ Իրադարձությունը, որն արձակում է Python կեսը, հայտարարվում է Python-ում, երբեք՝ երկու տեղում։

## Մշակիչներ

Վիջեթի վրա `on_<event>: statement` տողը մեկտողանի մշակիչ է։ Նրա միակ արգումենտը կոչվում է `event`. այն միշտ սպառում է իրադարձությունը։ `await` թույլատրված է։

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

- Տողը կարող է մշակել միայն այն իրադարձությունը, որն արձակում է վիջեթի դասը (`Button` դասն արձակում է `ClickEvent`, ուստի՝ `on_click`)։
- Մեկ հրահանգից երկար ցանկացած բան Python կեսի մեթոդ է, որը տողը կանչում է։
- Մշակիչից երկխոսության պատուհան բացելու համար այն հանձնեք `spawn` մեթոդին. `on_click: root.spawn(root.edit_link())`։ Երբեք մի սպասեք (await) երկխոսության պատուհանին մշակիչի ներսում։

`id` ունեցող յուրաքանչյուր երեխա նաև ստանում է `on_<id>_<event>` մեթոդ իր դասի արձակած յուրաքանչյուր իրադարձության համար։ Գեներացված մեթոդը ոչինչ չի անում. վերասահմանեք այն Python կեսում.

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

Այդ երեխայի վրա բացահայտ `on_click:` տողը փոխարինում է `on_browse_click` ուղին։

## Երեխայի ներտող ձևը

Երեխայի գլուխը կարող է կրել իր հատկությունները որպես անվանված (keyword) արգումենտներ։ Յուրաքանչյուրը դառնում է այն հատկության տողը, որը ներկայացնում է, ուստի արդյունքը նույնն է, ինչ բլոկային ձևում։ Մարմինը դեռ կարող է հաջորդել։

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

Գլխում թույլատրված չեն `id=`, `on_*=` և բլոկները (`style`, `keys`, `anchors`, `when`)։ Արմատային բլոկը ներտող ձև չունի։

## `style:`

Ցանկացած վիջեթի վրա `style:` բլոկը ոճերի աղյուսակի հայտարարությունների հավաքածու է միայն այդ վիջեթի համար։ Այն ստուգվում է կառուցման ժամանակ, իսկ `$variables` փոփոխականները որոշվում են ծրագրի աշխատանքի ժամանակ։ Տե՛ս [Ոճերի աղյուսակներ](06-stylesheets.md)։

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

Միայն արմատի վրա. բաղադրիչի ստեղների աղյուսակը՝ ստեղնի նկարագրից դեպի հրաման։

```nml
from navml.commands import CloseWindow, ZoomWindow
from navml.widgets.window import Window

LogWindow(Window):
    keys:
        escape: CloseWindow
        f5: ZoomWindow
        ctrl+k z: ZoomWindow
```

`ctrl+k z` նկարագիրն ակորդ է. երկու ստեղն հերթով։ Տե՛ս [Իրադարձություններ, հրամաններ և ստեղներ](05-events-commands-keys.md)։

## `commands:`

Միայն արմատի վրա. այն հրամանները, որոնք մշակում է այս բաղադրիչը, յուրաքանչյուրը՝ մեկ հրահանգով։ Հրամանի տակ `enabled:` և `checked:` տողերն ասում են, թե երբ այն կարող է կատարվել և արդյոք մենյուն այն նշում է։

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

Յուրաքանչյուր տող կոմպիլացվում է այն մեթոդի, որին հանձնվում է հրամանը (`on_zoom_window`, `on_clear`)։ Մշակիչը, որին պետք է մեկից ավելի հրահանգ, կամ որը պետք է մերժի հրամանը, մնում է Python-ում։

## `anchors:`

Որտեղ է գտնվում վիջեթը՝ արտահայտված եզրերով։ Կառուցումը դրանք վերածում է `x`/`y`/`width`/`height` կապումների։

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

| Բանալի | Նշանակում է |
|---|---|
| `left`, `top` | հեռավորություն ծնողի սկզբնային եզրից |
| `right`, `bottom` | հեռավորություն ծնողի վերջնային եզրից. միայնակ լինելիս վիջեթը պահպանում է իր չափը |
| `after: id + gap`, `below: id + gap` | այդքան այն կողմ քույր վիջեթի վերջնային եզրից |
| `before: id + gap`, `above: id + gap` | այդքան առաջ քույր վիջեթի սկզբնային եզրից |
| սկիզբ և վերջ նույն առանցքի վրա | ձգվել դրանց միջև |
| `fill: N` | բոլոր չորս հեռավորությունները |
| `center: horizontal`, `vertical`, `both` | կենտրոնացված ծնողի մեջ |

Խարսխված կողմը չի կարող նաև գրվել որպես հատկության տող։ Դասավորության երեխաներին տեղադրում է դասավորությունը, և նրանք խարիսխներ չեն ընդունում։

## `when` բլոկներ

`when CONDITION:` բլոկը պարունակում է հատկությունների տողեր (և առավելագույնը մեկ `anchors:` բլոկ), որոնք փոխարինում են վիջեթի սեփական տողերին, քանի դեռ պայմանը ճշմարիտ է։ Յուրաքանչյուր տող, որը նա փոխարինում է, պետք է գրված լինի նաև նրանից դուրս։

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

Մի քանի `when` բլոկի դեպքում հաղթում է առաջինը, որի պայմանը ճշմարիտ է։

## Ամրագրված անուններ

- `self`, `root`, `parent` և `event` անունները նշանակություն ունեն յուրաքանչյուր արտահայտության մեջ. ոչ մի id, հատկություն կամ ներմուծում չի կարող դրանք վերցնել։
- `when` բառը բանալի բառ է. ոչ մի հատկություն կամ id չի կարող այդպես կոչվել։
- Այն ամենը, ինչ գեներատորը գրում է իր համար, սկսվում է `_` նշանով, ուստի ցանկացած այլ անուն ազատ է։

## Մակագրությունները թարգմանվում են

`text`, `title`, `label_text`, `items` կամ `prompt` հատկություններին տրված տողային լիտերալը թարգմանվում է ավտոմատ և հետևում է լեզվի փոփոխությանը։ Այլ հատկությունների տողերը (`key:`, `history_id:`) անուններ են և մնում են այնպես, ինչպես գրված են։ Տե՛ս [Թարգմանություն և աջից ձախ գրվող տեքստ](13-i18n.md)։
