<!-- source: a4f4642c6a46 -->
# Јазикот `.nml`

Документот `.nml` декларира една класа на виџет: нејзините својства, нејзините деца и како се поставени, и
едноредни реакции на настани. Изградбата го претвора во Python (видете [Компоненти](08-components.md)). Синтаксата
се заснова на вовлекување, како кај Kivy; моделот е како кај QML: дрво од виџети чии вредности на својствата се
изрази што остануваат ажурни.

## Цел документ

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

Одозгора надолу: увози на Python, документациски коментар `#:`, коренскиот блок што ги именува класата и нејзината
основа, едно декларирано својство, три реда што поставуваат својства што ги декларира основата, а потоа три деца,
секое во свој блок.

## Лексички правила

- Блоковите се прават со вовлекување, со празни места. Табулатор е грешка.
- Ред што завршува на `:` без ништо по него отвора блок.
- Логичкиот ред продолжува само додека има отворена заграда, како во Python.
- `#` започнува коментар само кога по него следи празно место, крај на редот или `:`, така што `#1e1e2e` во блок
  `style:` е боја.
- Редовите `#:` веднаш над декларација, ред со својство или дете се неговата документација. Генераторот ги
  копира во Python-кодот што го пишува.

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

## Увози и коренскиот блок

Документот ги именува своите типови со обични Python-редови `from ... import ...`, што се копираат дословно во
генерираниот модул. `import *` и `from __future__` се одбиваат.

Главата на коренскиот блок ја именува класата. `Name(Base):` изведува од увезена класа; гол `Name:` изведува од
[`Widget`](../../reference/navkit/widget.md#widget).

```nml
from navml.widgets.window import Window

#: A window on the desktop.
NotesWindow(Window):
    title: "Notes"
```

- Коренскиот блок не прима `id`: во секој израз тој е `root`.
- Пишувајте гол `Banner:`, никогаш `Banner(Widget):`; именуваната основа мора да биде увезена.
- Типот на детето мора да може да се конструира без аргументи: блокот на дете се компајлира во `Type(parent=self)`.

## Деца и id

Глава со голема почетна буква внатре во блок е дете-виџет. `id` го прави атрибут на коренот, достапен од секој израз
во документот и од половината во Python.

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

- Id е единствен во документот и не смее да засенува својство на коренот (`name` е `Widget.name`, па се
  одбива).
- Во Python детето е `prompt.query`.

## Редови со својства

`name: expression` поставува својство. Израз што чита нешто реактивно станува **врзување**: повторно се пресметува
секогаш кога ќе се промени она што го прочитал.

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

Имињата во изразот се разрешуваат по овој редослед:

| Име | Значи |
|---|---|
| `self` | виџетот на кој е редот |
| `parent` | родителот на тој виџет |
| `root` | компонентата што ја декларира документот |
| својство на самиот виџет (`width`, `text`) | тоа својство |
| `id` | тоа дете на коренот |
| сè друго | глобално име: вградено или увезено |

Голо име значи најпрво сопственото својство на виџетот: под `Label`, `text` е натписот на самиот `Label` дури и ако постои
`id: text`. Напишете `root.text` за да стигнете до детето.

Ред што не чита ништо реактивно е обично доделување (`width: 11`). Ред што чита увезен модул или објект
(`SETTINGS.interface.clock`) е врзан, бидејќи тоа може да се промени.

## Поставено еднаш: `name = expression`

`=` наместо `:` го пресметува изразот еднаш, додека се гради виџетот, и го доделува резултатот. Користете го за
својство што подоцна го менува самиот виџет (патеката на панелот, правоаголникот на прозорецот), што врзувањето би го
забранило.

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

Доделувањето преку живо врзување фрла исклучок, па сè што навигира по некое својство не смее да го врзува.

## Декларации

Пет директивни реда декларираат нешта на класата на коренот. Сите се редови од коренскиот блок.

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

- Вредностите на `property` се изрази; типот се изведува од стандардната вредност.
- Вредностите на `style_property` се вредности од листот со стилови, а не Python: `auto | none`, `0`, `true`.
- Целите на `alias` се `id.attribute`, едно ниво длабоко. Врзување доделено преку алијас се пресметува во однос на
  виџетот што го дефинира алијасот.
- `class` мора да именува атрибут што основата веќе го има, а неговата вредност смее да ги користи само увозите.
- `event Submitted` ѝ дава на класата ставка во `emits` и име на ракувач, `on_submitted`. Настан што го емитува
  половината во Python се декларира во Python, никогаш на двете места.

## Ракувачи

`on_<event>: statement` на виџет е едноред ракувач. Неговиот единствен аргумент е `event`; секогаш го троши настанот.
`await` е дозволено.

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

- Редот смее да обработува само настан што класата на виџетот го емитува (`Button` емитува `ClickEvent`, па
  `on_click`).
- Сè што е подолго од една наредба е метод во половината во Python, што редот го повикува.
- За да стартувате дијалог од ракувач, предајте го на `spawn`: `on_click: root.spawn(root.edit_link())`. Никогаш не
  чекајте (await) дијалог внатре во ракувач.

Секое дете со `id` добива и метод `on_<id>_<event>` за секој настан што неговата класа го емитува. Генерираниот не
прави ништо; препокријте го во половината во Python:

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

Експлицитен ред `on_click:` на тоа дете ја заменува рутата `on_browse_click`.

## Вградената форма на дете

Главата на детето може да ги носи неговите својства како клучни аргументи. Секој станува редот со својство што го
претставува, па резултатот е ист како во формата со блок. По неа може да следи и тело.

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

Не се дозволени на главата: `id=`, `on_*=` и блоковите (`style`, `keys`, `anchors`, `when`). Коренскиот блок нема
вградена форма.

## `style:`

Блокот `style:` на кој било виџет е множество декларации од листот со стилови само за тој виџет. Се проверува при
изградбата; `$variables` се разрешуваат кога програмата работи. Видете [Листови со стилови](06-stylesheets.md).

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

Само на коренот: табелата на тастери на компонентата, од спецификација на тастер во команда.

```nml
from navml.commands import CloseWindow, ZoomWindow
from navml.widgets.window import Window

LogWindow(Window):
    keys:
        escape: CloseWindow
        f5: ZoomWindow
        ctrl+k z: ZoomWindow
```

`ctrl+k z` е акорд: два тастери еден по друг. Видете [Настани, команди и тастери](05-events-commands-keys.md).

## `commands:`

Само на коренот: командите што оваа компонента ги обработува, по една наредба за секоја. Редовите `enabled:` и
`checked:` под командата кажуваат кога може да се изврши и дали менито ја штиклира.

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

Секој ред се компајлира во методот до кој се доставува командата (`on_zoom_window`, `on_clear`). Ракувач на кој му
треба повеќе од една наредба, или мора да ја одбие командата, останува во Python.

## `anchors:`

Каде се наоѓа виџетот, кажано преку рабови. Изградбата ги претвора во врзувања за `x`/`y`/`width`/`height`.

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

| Клуч | Значи |
|---|---|
| `left`, `top` | вовлекување од почетниот раб на родителот |
| `right`, `bottom` | вовлекување од крајниот раб на родителот; сам, виџетот ја задржува својата големина |
| `after: id + gap`, `below: id + gap` | толку подалеку од крајниот раб на соседот |
| `before: id + gap`, `above: id + gap` | толку пред почетниот раб на соседот |
| почеток и крај на една оска | растегнување меѓу нив |
| `fill: N` | сите четири вовлекувања |
| `center: horizontal`, `vertical`, `both` | центрирано во родителот |

Закотвена страна не може да се напише и како ред со својство. Децата на распоред ги поставува распоредот и не
примаат сидра.

## Блоковите `when`

`when CONDITION:` содржи редови со својства (и најмногу еден блок `anchors:`) што ги заменуваат сопствените на
виџетот додека условот важи. Секој ред што го заменува мора да биде напишан и надвор од него.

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

Неколку блокови `when`: победува првиот чиј услов важи.

## Резервирани имиња

- `self`, `root`, `parent` и `event` значат нешто во секој израз; ниеден id, својство или увоз не смее да ги
  земе.
- `when` е клучен збор; ниедно својство или id не смее да се вика така.
- Сè што генераторот пишува за себе започнува со `_`, па секое друго име е слободно.

## Натписите се преведуваат

Стринг-литерал даден на `text`, `title`, `label_text`, `items` или `prompt` се преведува автоматски и ја следи
промената на јазикот. Стринговите на другите својства (`key:`, `history_id:`) се имиња и остануваат како што се
напишани. Видете [Превод и текст од десно кон лево](13-i18n.md).
