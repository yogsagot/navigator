<!-- source: a4f4642c6a46 -->
# Мова `.nml`

Дакумент `.nml` абвяшчае адзін клас віджэта: яго ўласцівасці, яго даччыныя віджэты і тое, як яны размешчаны, а
таксама аднарадковыя рэакцыі на падзеі. Зборка ператварае яго ў Python (гл. [Кампаненты](08-components.md)).
Сінтаксіс заснаваны на водступах, як у Kivy; мадэль — як у QML: дрэва віджэтаў, значэнні ўласцівасцей якіх — выразы,
што заўсёды застаюцца актуальнымі.

## Цэлы дакумент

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

Зверху ўніз: імпарты Python, дакументацыйны каментарый `#:`, каранёвы блок, які называе клас і яго базу, абвешчаная
ўласцівасць, тры радкі, што задаюць уласцівасці, абвешчаныя базай, потым тры даччыныя віджэты, кожны ва ўласным
блоку.

## Лексічныя правілы

- Блокі ўтвараюцца водступамі, прабеламі. Табуляцыя — памылка.
- Радок, які заканчваецца на `:` і пасля якога нічога няма, адкрывае блок.
- Лагічны радок працягваецца толькі пакуль адкрыта дужка, як у Python.
- `#` пачынае каментарый толькі калі за ім ідзе прабел, канец радка або `:`, таму `#1e1e2e` у блоку `style:` — гэта
  колер.
- Радкі `#:` непасрэдна над аб'явай, радком уласцівасці або даччыным віджэтам — гэта яго дакументацыя. Генератар
  капіюе іх у Python, які ён піша.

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

## Імпарты і каранёвы блок

Дакумент называе свае тыпы звычайнымі радкамі Python `from ... import ...`, якія капіююцца ў згенераваны модуль без
змен. `import *` і `from __future__` адхіляюцца.

Загаловак каранёвага блока называе клас. `Name(Base):` вытворны ад імпартаванага класа; голы `Name:` вытворны ад
[`Widget`](../../reference/navkit/widget.md#widget).

```nml
from navml.widgets.window import Window

#: A window on the desktop.
NotesWindow(Window):
    title: "Notes"
```

- Каранёвы блок не прымае `id`: у кожным выразе ён — `root`.
- Пішыце голы `Banner:`, ніколі `Banner(Widget):`; названую базу трэба імпартаваць.
- Тып даччынага віджэта павінен стварацца без аргументаў: даччыны блок кампілюецца ў `Type(parent=self)`.

## Даччыныя віджэты і id

Загаловак з вялікай літары ўнутры блока — гэта даччыны віджэт. `id` робіць яго атрыбутам кораня, даступным з
кожнага выразу ў дакуменце і з паловы на Python.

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

- id унікальны ў дакуменце і не павінен засланяць уласцівасць кораня (`name` — гэта `Widget.name`, таму ён
  адхіляецца).
- У Python даччыны віджэт — гэта `prompt.query`.

## Радкі ўласцівасцей

`name: expression` задае ўласцівасць. Выраз, які чытае што-небудзь рэактыўнае, становіцца **прывязкай**: ён
вылічваецца зноў кожны раз, калі змяняецца тое, што ён прачытаў.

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

Імёны ў выразе вызначаюцца ў такім парадку:

| Імя | Азначае |
|---|---|
| `self` | віджэт, на якім знаходзіцца радок |
| `parent` | бацька гэтага віджэта |
| `root` | кампанент, які абвяшчае дакумент |
| уласцівасць самога віджэта (`width`, `text`) | гэту ўласцівасць |
| `id` | гэты даччыны віджэт кораня |
| усё астатняе | глабальнае імя: убудаванае або імпартаванае |

Голае імя азначае перш за ўсё ўласцівасць самога віджэта: пад `Label` імя `text` — гэта подпіс меткі, нават калі ёсць
`id: text`. Каб дабрацца да даччынага віджэта, пішыце `root.text`.

Радок, які не чытае нічога рэактыўнага, — звычайнае прысвойванне (`width: 11`). Радок, які чытае імпартаваны модуль
або аб'ект (`SETTINGS.interface.clock`), прывязваецца, бо гэта можа змяніцца.

## Аднаразовае задаванне: `name = expression`

`=` замест `:` вылічвае выраз адзін раз, пакуль віджэт будуецца, і прысвойвае вынік. Выкарыстоўвайце гэта для
ўласцівасці, якую віджэт пазней змяняе сам (шлях панэлі, прамавугольнік акна), чаго прывязка не дазволіла б.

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

Прысвойванне па-над жывой прывязкай выклікае выключэнне, таму тое, што навігуе па ўласцівасці, не павінна яе
прывязваць.

## Аб'явы

Пяць радкоў-дырэктыў абвяшчаюць рэчы на класе кораня. Усе яны — радкі каранёвага блока.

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

- Значэнні `property` — выразы; тып выводзіцца са значэння па змаўчанні.
- Значэнні `style_property` — значэнні табліцы стыляў, а не Python: `auto | none`, `0`, `true`.
- Мэты `alias` — гэта `id.attribute`, на адзін узровень углыб. Прывязка, прысвоеная праз псеўданім, вылічваецца
  адносна віджэта, які аб'яўляе псеўданім.
- `class` павінен называць атрыбут, які ўжо ёсць у базы, а яго значэнне можа выкарыстоўваць толькі імпарты.
- `event Submitted` дае класу запіс у `emits` і імя апрацоўшчыка `on_submitted`. Падзея, якую адпраўляе палова на
  Python, абвяшчаецца замест гэтага ў Python, ніколі не ў абодвух месцах.

## Апрацоўшчыкі

`on_<event>: statement` на віджэце — гэта аднарадковы апрацоўшчык. Яго адзіны аргумент — `event`; ён заўсёды спажывае
падзею. `await` дазволены.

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

- Радок можа апрацоўваць толькі падзею, якую адпраўляе клас віджэта (`Button` адпраўляе `ClickEvent`, адсюль
  `on_click`).
- Усё, што даўжэй за адзін аператар, — гэта метад у палове на Python, які выклікае радок.
- Каб запусціць дыялог з апрацоўшчыка, перадайце яго `spawn`: `on_click: root.spawn(root.edit_link())`. Ніколі не
  чакайце (await) дыялог унутры апрацоўшчыка.

Кожны даччыны віджэт з `id` таксама атрымлівае метад `on_<id>_<event>` для кожнай падзеі, якую адпраўляе яго клас.
Згенераваны метад нічога не робіць; перавызначце яго ў палове на Python:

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

Яўны радок `on_click:` на гэтым даччыным віджэце замяняе маршрут праз `on_browse_click`.

## Убудаваная форма даччынага віджэта

Загаловак даччынага віджэта можа несці яго ўласцівасці як іменаваныя аргументы. Кожны з іх становіцца тым радком
уласцівасці, які ён азначае, таму вынік той жа, што і ў блочнай формы. Цела пры гэтым можа ісці далей.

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

У загалоўку не дазволены: `id=`, `on_*=` і блокі (`style`, `keys`, `anchors`, `when`). У каранёвага блока
ўбудаванай формы няма.

## `style:`

Блок `style:` на любым віджэце — гэта набор аб'яў табліцы стыляў толькі для гэтага віджэта. Ён правяраецца падчас
зборкі; `$variables` вызначаюцца, калі праграма працуе. Гл. [Табліцы стыляў](06-stylesheets.md).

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

Толькі на корані: табліца клавіш кампанента, апісанне клавішы → каманда.

```nml
from navml.commands import CloseWindow, ZoomWindow
from navml.widgets.window import Window

LogWindow(Window):
    keys:
        escape: CloseWindow
        f5: ZoomWindow
        ctrl+k z: ZoomWindow
```

`ctrl+k z` — гэта акорд: дзве клавішы адна за адной. Гл. [Падзеі, каманды і клавішы](05-events-commands-keys.md).

## `commands:`

Толькі на корані: каманды, якія апрацоўвае гэты кампанент, па адным аператары на кожную. Радкі `enabled:` і
`checked:` пад камандай кажуць, калі яна можа выконвацца і ці ставіць меню каля яе птушку.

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

Кожны радок кампілюецца ў метад, якому дастаўляецца каманда (`on_zoom_window`, `on_clear`). Апрацоўшчык, якому
патрэбны больш чым адзін аператар або які павінен адхіліць каманду, застаецца ў Python.

## `anchors:`

Дзе знаходзіцца віджэт, выказана праз краі. Зборка ператварае іх у прывязкі `x`/`y`/`width`/`height`.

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

| Ключ | Азначае |
|---|---|
| `left`, `top` | водступ ад пачатковага краю бацькі |
| `right`, `bottom` | водступ ад канцавога краю бацькі; калі адзін, віджэт захоўвае свой памер |
| `after: id + gap`, `below: id + gap` | на столькі за канцавым краем суседа |
| `before: id + gap`, `above: id + gap` | на столькі не даходзячы да пачатковага краю суседа |
| пачатак і канец на адной восі | расцягнуць паміж імі |
| `fill: N` | усе чатыры водступы |
| `center: horizontal`, `vertical`, `both` | па цэнтры бацькі |

Прывязаны бок нельга таксама запісаць радком уласцівасці. Даччыныя віджэты кампаноўкі размяшчае кампаноўка, і
блока `anchors:` у іх не бывае.

## Блокі `when`

`when CONDITION:` утрымлівае радкі ўласцівасцей (і не больш за адзін блок `anchors:`), якія замяняюць уласныя радкі
віджэта, пакуль умова выконваецца. Кожны радок, які ён замяняе, павінен быць напісаны і па-за ім.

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

Калі блокаў `when` некалькі, перамагае першы, умова якога выконваецца.

## Зарэзерваваныя імёны

- `self`, `root`, `parent` і `event` нешта азначаюць у кожным выразе; ніводны id, уласцівасць або імпарт не можа іх
  заняць.
- `when` — ключавое слова; ніводная ўласцівасць або id не можа так называцца.
- Усё, што генератар піша для сябе, пачынаецца з `_`, таму любое іншае імя вольнае.

## Подпісы перакладаюцца

Радковы літарал, перададзены ў `text`, `title`, `label_text`, `items` або `prompt`, перакладаецца аўтаматычна і
змяняецца разам са зменай мовы. Радкі іншых уласцівасцей (`key:`, `history_id:`) — гэта імёны, і яны застаюцца як
напісаныя. Гл. [Пераклад і тэкст справа налева](13-i18n.md).
