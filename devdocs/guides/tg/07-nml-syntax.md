<!-- source: a4f4642c6a46 -->
# Забони `.nml`

Ҳуҷҷати `.nml` як синфи виҷетро эълон мекунад: хосиятҳои он, фарзандони он ва ҷойгиршавии онҳо, инчунин вокунишҳои
яксатра ба ҳодисаҳо. Сохтан онро ба Python табдил медиҳад (нигаред ба [Компонентҳо](08-components.md)). Синтаксис ба
фосилагузории сатрҳо асос ёфтааст, мисли Kivy; модел аз QML аст: дарахти виҷетҳо, ки қиматҳои хосиятҳояшон ифодаҳое
мебошанд, ки ҳамеша навшуда мемонанд.

## Ҳуҷҷати пурра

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

Аз боло ба поён: воридоти Python, шарҳи ҳуҷҷатии `#:`, блоки решагӣ, ки синф ва асоси онро ном мебарад, як хосияти
эълоншуда, се сатре, ки хосиятҳои эълонкардаи асосро муқаррар мекунанд, баъд се фарзанд, ки ҳар кадом блоки худро
дорад.

## Қоидаҳои лексикӣ

- Блокҳо бо фосилагузорӣ сохта мешаванд, бо фосилаҳо. Табулятсия хатост.
- Сатре, ки бо `:` ба охир мерасад ва баъд аз он чизе нест, блок мекушояд.
- Сатри мантиқӣ танҳо то он даме идома меёбад, ки қавс кушода бошад, мисли Python.
- `#` танҳо вақте шарҳро оғоз мекунад, ки пас аз он фосила, охири сатр ё `:` ояд, бинобар ин `#1e1e2e` дар блоки
  `style:` ранг аст.
- Сатрҳои `#:` бевосита дар болои эълон, сатри хосият ё фарзанд ҳуҷҷатҳои онанд. Тавлидкунанда онҳоро ба Python-е, ки
  менависад, нусха мекунад.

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

## Воридот ва блоки решагӣ

Ҳуҷҷат навъҳои худро бо сатрҳои оддии Python-и `from ... import ...` ном мебарад, ки айнан ба модули тавлидшуда нусха
мешаванд. `import *` ва `from __future__` рад карда мешаванд.

Сарлавҳаи блоки решагӣ синфро ном мебарад. `Name(Base):` аз синфи воридшуда мерос мегирад; `Name:`-и холис аз
[`Widget`](../../reference/navkit/widget.md#widget) мерос мегирад.

```nml
from navml.widgets.window import Window

#: A window on the desktop.
NotesWindow(Window):
    title: "Notes"
```

- Блоки решагӣ `id` намегирад: он дар ҳар ифода `root` аст.
- `Banner:`-и холис нависед, ҳеҷ гоҳ `Banner(Widget):`; асоси номбаршуда бояд ворид шуда бошад.
- Навъи фарзанд бояд бе аргументҳо сохта шавад: блоки фарзанд ба `Type(parent=self)` компилятсия мешавад.

## Фарзандон ва id-ҳо

Сарлавҳаи бо ҳарфи калон оғозшаванда дар дохили блок виҷети фарзанд аст. `id` онро атрибути реша мегардонад, ки аз ҳар
ифодаи ҳуҷҷат ва аз нимаи Python дастрас аст.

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

- id дар ҳуҷҷат ягона аст ва набояд хосияти решаро пӯшонад (`name` ҳамон `Widget.name` аст, бинобар ин рад карда
  мешавад).
- Дар Python фарзанд `prompt.query` аст.

## Сатрҳои хосият

`name: expression` хосиятро муқаррар мекунад. Ифодае, ки ягон чизи реактивиро мехонад, **пайвастан** (binding)
мешавад: ҳар вақте ки он чизе, ки хондааст, тағйир ёбад, аз нав ҳисоб карда мешавад.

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

Номҳо дар ифода бо ин тартиб ҳал мешаванд:

| Ном | Маъно |
|---|---|
| `self` | виҷете, ки сатр дар он аст |
| `parent` | волиди он виҷет |
| `root` | компоненте, ки ҳуҷҷат эълон мекунад |
| хосияти худи виҷет (`width`, `text`) | ҳамон хосият |
| `id` | ҳамон фарзанди реша |
| ҳар чизи дигар | номи глобалӣ: функсияи дарунсохт ё воридот |

Номи холис аввал хосияти худи виҷетро ифода мекунад: дар зери `Label`, `text` сарлавҳаи худи нишона аст, ҳатто агар
`id: text` бошад. Барои расидан ба фарзанд `root.text` нависед.

Сатре, ки ҳеҷ чизи реактивиро намехонад, таъини оддист (`width: 11`). Сатре, ки модул ё объекти воридшударо мехонад
(`SETTINGS.interface.clock`), пайваст мешавад, зеро он метавонад тағйир ёбад.

## Як бор муқаррар кардан: `name = expression`

`=` ба ҷои `:` ифодаро як бор, ҳангоми сохтани виҷет, ҳисоб мекунад ва натиҷаро таъин мекунад. Онро барои хосияте
истифода баред, ки худи виҷет баъдтар тағйир медиҳад (роҳи панел, росткунҷаи тиреза), ки пайвастан онро манъ мекард.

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

Таъин кардан бар болои пайвасти зинда истисно мебарорад, бинобар ин ҳар чизе, ки хосиятро тағйир медиҳад, набояд онро
пайвандад.

## Эълонҳо

Панҷ сатри дастурӣ чизҳоро дар синфи реша эълон мекунанд. Ҳамаашон сатрҳои блоки решагӣ мебошанд.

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

- Қиматҳои `property` ифодаҳоянд; навъ аз қимати пешфарз муайян карда мешавад.
- Қиматҳои `style_property` қиматҳои ҷадвали услубҳоянд, на Python: `auto | none`, `0`, `true`.
- Ҳадафҳои `alias` `id.attribute` мебошанд, як сатҳ чуқур. Пайвастане, ки тавассути тахаллус таъин шудааст, нисбат ба
  виҷети тахаллусдор ҳисоб карда мешавад.
- `class` бояд атрибутеро ном барад, ки асос аллакай дорад, ва қимати он метавонад танҳо воридотро истифода барад.
- `event Submitted` ба синф сабти `emits` ва номи коркардкунанда, `on_submitted`, медиҳад. Ҳодисае, ки нимаи Python
  мефиристад, ба ҷояш дар Python эълон карда мешавад, ҳеҷ гоҳ дар ҳарду.

## Коркардкунандагон

`on_<event>: statement` дар виҷет коркардкунандаи яксатра аст. Аргументи ягонаи он `event` аст; он ҳамеша ҳодисаро
истеъмол мекунад. `await` иҷозат дода мешавад.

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

- Сатр метавонад танҳо ҳодисаеро коркард кунад, ки синфи виҷет мефиристад (`Button` `ClickEvent`-ро мефиристад,
  бинобар ин `on_click`).
- Ҳар чизи дарозтар аз як дастур методест дар нимаи Python, ки сатр онро даъват мекунад.
- Барои оғоз кардани равзанаи гуфтугӯ аз коркардкунанда онро ба `spawn` супоред:
  `on_click: root.spawn(root.edit_link())`. Ҳеҷ гоҳ равзанаи гуфтугӯро дар дохили коркардкунанда интизор нашавед
  (await накунед).

Ҳар фарзанде, ки `id` дорад, инчунин барои ҳар ҳодисае, ки синфи он мефиристад, методи `on_<id>_<event>` мегирад.
Методи тавлидшуда ҳеҷ кор намекунад; онро дар нимаи Python аз нав муайян кунед:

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

Сатри ошкори `on_click:` дар ҳамон фарзанд роҳи `on_browse_click`-ро иваз мекунад.

## Шакли дохилхаттии фарзанд

Сарлавҳаи фарзанд метавонад хосиятҳои онро ҳамчун аргументҳои калидӣ дошта бошад. Ҳар кадоме сатри хосияте мешавад, ки
онро ифода мекунад, бинобар ин натиҷа ҳамон шакли блокӣ аст. Баъд аз он ҳанӯз бадана омада метавонад.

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

Дар сарлавҳа иҷозат дода намешаванд: `id=`, `on_*=` ва блокҳо (`style`, `keys`, `anchors`, `when`). Блоки решагӣ
шакли дохилхаттӣ надорад.

## `style:`

Блоки `style:` дар ҳар виҷет маҷмӯи эълонҳои ҷадвали услубҳо танҳо барои ҳамон виҷет аст. Он ҳангоми сохтан санҷида
мешавад; `$variables` ҳангоми иҷрои барнома ҳал мешаванд. Нигаред ба [Ҷадвалҳои услубҳо](06-stylesheets.md).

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

Танҳо дар реша: ҷадвали тугмаҳои компонент, аз тавсифи тугма ба фармон.

```nml
from navml.commands import CloseWindow, ZoomWindow
from navml.widgets.window import Window

LogWindow(Window):
    keys:
        escape: CloseWindow
        f5: ZoomWindow
        ctrl+k z: ZoomWindow
```

`ctrl+k z` аккорд аст: ду тугма пай дар пай. Нигаред ба [Ҳодисаҳо, фармонҳо ва тугмаҳо](05-events-commands-keys.md).

## `commands:`

Танҳо дар реша: фармонҳое, ки ин компонент коркард мекунад, ҳар кадом як дастур. Сатрҳои `enabled:` ва `checked:` дар
зери фармон мегӯянд, ки он кай иҷро шуда метавонад ва оё меню онро қайд мекунад.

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

Ҳар сатр ба методе компилятсия мешавад, ки фармон ба он расонида мешавад (`on_zoom_window`, `on_clear`).
Коркардкунандае, ки беш аз як дастур лозим дорад ё бояд фармонро рад кунад, дар Python мемонад.

## `anchors:`

Ҷои виҷет, ки бо канорҳо ифода шудааст. Сохтан онҳоро ба пайвастҳои `x`/`y`/`width`/`height` табдил медиҳад.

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

| Калид | Маъно |
|---|---|
| `left`, `top` | фосила аз канори ибтидоии волид |
| `right`, `bottom` | фосила аз канори охирини волид; танҳо худаш бошад, виҷет андозаи худро нигоҳ медорад |
| `after: id + gap`, `below: id + gap` | ҳамон қадар дуртар аз канори охирини ҳамсоя |
| `before: id + gap`, `above: id + gap` | ҳамон қадар пештар аз канори ибтидоии ҳамсоя |
| ибтидо ва охир дар як тир | байни онҳо кашида мешавад |
| `fill: N` | ҳар чор фосила |
| `center: horizontal`, `vertical`, `both` | дар маркази волид |

Тарафи лангаргузошта (anchored) наметавонад ҳамчун сатри хосият низ навишта шавад. Фарзандони ҷойгиркунӣ (layout)-ро
худи ҷойгиркунӣ ҷой медиҳад ва онҳо лангар намегиранд.

## Блокҳои `when`

`when CONDITION:` сатрҳои хосиятро (ва ҳадди аксар як блоки `anchors:`) дар бар мегирад, ки то даме ки шарт иҷро
мешавад, сатрҳои худи виҷетро иваз мекунанд. Ҳар сатре, ки он иваз мекунад, бояд берун аз он низ навишта шавад.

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

Якчанд блоки `when`: аввалине, ки шарташ иҷро мешавад, ғолиб меояд.

## Номҳои маҳфуз

- `self`, `root`, `parent` ва `event` дар ҳар ифода маъное доранд; ҳеҷ id, хосият ё воридот онҳоро гирифта наметавонад.
- `when` калимаи калидӣ аст; ҳеҷ хосият ё id наметавонад чунин ном дошта бошад.
- Ҳар чизе, ки тавлидкунанда барои худ менависад, бо `_` оғоз мешавад, бинобар ин ҳар номи дигар озод аст.

## Сарлавҳаҳо тарҷума мешаванд

Литерали сатрие, ки ба `text`, `title`, `label_text`, `items` ё `prompt` дода мешавад, худкор тарҷума мешавад ва аз
пайи иваз кардани забон меравад. Сатрҳои хосиятҳои дигар (`key:`, `history_id:`) номҳоянд ва ҳамон тавре ки навишта
шудаанд, мемонанд. Нигаред ба [Тарҷума ва матни аз рост ба чап](13-i18n.md).
