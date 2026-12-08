<!-- source: a4f4642c6a46 -->
# Езикът `.nml`

Документът `.nml` декларира един клас уиджет: свойствата му, дъщерните му уиджети и как са разположени, както и
едноредови реакции на събития. Компилирането го превръща в Python (вижте [Компоненти](08-components.md)). Синтаксисът
се основава на отстъпите, както при Kivy; моделът е като на QML: дърво от уиджети, чиито стойности на свойства са
изрази, които остават актуални.

## Цял документ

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

Отгоре надолу: импортирания на Python, документиращ коментар `#:`, кореновият блок, който посочва класа и базата му,
декларирано свойство, три реда, задаващи свойства, декларирани от базата, и после три дъщерни уиджета, всеки в
собствен блок.

## Лексикални правила

- Блоковете се образуват с отстъпи от интервали. Табулацията е грешка.
- Ред, завършващ на `:` без нищо след него, отваря блок.
- Логическият ред продължава само докато има отворена скоба, както в Python.
- `#` започва коментар само когато след него следва интервал, краят на реда или `:`, така че `#1e1e2e` в блок `style:`
  е цвят.
- Редовете `#:` непосредствено над декларация, ред със свойство или дъщерен уиджет са неговата документация.
  Генераторът ги копира в Python кода, който пише.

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

## Импортирания и кореновият блок

Документът назовава типовете си с обикновени редове `from ... import ...` на Python, които се копират дословно в
генерирания модул. `import *` и `from __future__` се отхвърлят.

Заглавието на кореновия блок назовава класа. `Name(Base):` наследява импортиран клас; само `Name:` наследява
[`Widget`](../../reference/navkit/widget.md#widget).

```nml
from navml.widgets.window import Window

#: A window on the desktop.
NotesWindow(Window):
    title: "Notes"
```

- Кореновият блок не приема `id`: във всеки израз той е `root`.
- Пишете само `Banner:`, никога `Banner(Widget):`; посочена база трябва да е импортирана.
- Типът на дъщерния уиджет трябва да може да се създаде без аргументи: дъщерен блок се компилира до
  `Type(parent=self)`.

## Дъщерни уиджети и id

Заглавие с главна буква вътре в блок е дъщерен уиджет. `id` го прави атрибут на корена, достъпен от всеки израз в
документа и от половината на Python.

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

- id е уникален в документа и не бива да засенчва свойство на корена (`name` е `Widget.name`, затова се отхвърля).
- В Python дъщерният уиджет е `prompt.query`.

## Редове със свойства

`name: expression` задава свойство. Израз, който чете нещо реактивно, става **обвързване**: изчислява се отново
всеки път, когато прочетеното се промени.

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

Имената в израз се търсят в следния ред:

| Име | Означава |
|---|---|
| `self` | уиджетът, на който е редът |
| `parent` | родителят на този уиджет |
| `root` | компонентът, който документът декларира |
| свойство на самия уиджет (`width`, `text`) | това свойство |
| `id` | този дъщерен уиджет на корена |
| всичко останало | глобално име: вградено или импортирано |

Самото име означава първо собственото свойство на уиджета: под `Label` `text` е надписът на етикета, дори ако има
`id: text`. Пишете `root.text`, за да стигнете до дъщерния уиджет.

Ред, който не чете нищо реактивно, е обикновено присвояване (`width: 11`). Ред, който чете импортиран модул или обект
(`SETTINGS.interface.clock`), се обвързва, тъй като той може да се промени.

## Задаване веднъж: `name = expression`

`=` вместо `:` изчислява израза веднъж, докато уиджетът се изгражда, и присвоява резултата. Използвайте го за
свойство, което самият уиджет променя по-късно (пътя на панел, правоъгълника на прозорец), нещо, което обвързването
би забранило.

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

Присвояването върху активно обвързване хвърля изключение, затова нищо, което навигира свойство, не бива да го
обвързва.

## Декларации

Пет реда с директиви декларират неща в класа на корена. Всички те са редове на кореновия блок.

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

- Стойностите на `property` са изрази; типът се извежда от стойността по подразбиране.
- Стойностите на `style_property` са стойности от стилов лист, а не Python: `auto | none`, `0`, `true`.
- Целите на `alias` са `id.attribute`, на едно ниво дълбочина. Обвързване, присвоено чрез псевдоним, се изчислява
  спрямо уиджета, който има псевдонима.
- `class` трябва да посочва атрибут, който базата вече има, а стойността му може да използва само импортираните
  имена.
- `event Submitted` дава на класа запис в `emits` и име на обработчик, `on_submitted`. Събитие, което половината на
  Python изпраща, се декларира вместо това в Python, никога и на двете места.

## Обработчици

`on_<event>: statement` на уиджет е едноредов обработчик. Единственият му аргумент е `event`; той винаги поема
събитието. `await` е позволен.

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

- Ред може да обработва само събитие, което класът на уиджета изпраща (`Button` изпраща `ClickEvent`, затова
  `on_click`).
- Всичко по-дълго от един оператор е метод в половината на Python, който редът извиква.
- За да отворите диалогов прозорец от обработчик, предайте го на `spawn`: `on_click: root.spawn(root.edit_link())`.
  Никога не чакайте (await) диалогов прозорец вътре в обработчик.

Всеки дъщерен уиджет с `id` получава и метод `on_<id>_<event>` за всяко събитие, което класът му изпраща.
Генерираният не прави нищо; предефинирайте го в половината на Python:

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

Изричен ред `on_click:` на този дъщерен уиджет заменя пътя `on_browse_click`.

## Вградената форма на дъщерен уиджет

Заглавието на дъщерен уиджет може да носи свойствата му като именувани аргументи. Всеки от тях става редът със
свойство, който замества, така че резултатът е същият като при блоковата форма. След него все пак може да следва
тяло.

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

Не са позволени в заглавието: `id=`, `on_*=` и блоковете (`style`, `keys`, `anchors`, `when`). Кореновият блок няма
вградена форма.

## `style:`

Блокът `style:` на който и да е уиджет е набор от декларации на стилов лист само за този уиджет. Проверява се при
компилирането; `$variables` се определят, когато програмата работи. Вижте [Стилови листове](06-stylesheets.md).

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

Само на корена: таблицата с клавиши на компонента, от описание на клавиш към команда.

```nml
from navml.commands import CloseWindow, ZoomWindow
from navml.widgets.window import Window

LogWindow(Window):
    keys:
        escape: CloseWindow
        f5: ZoomWindow
        ctrl+k z: ZoomWindow
```

`ctrl+k z` е акорд: два клавиша един след друг. Вижте [Събития, команди и клавиши](05-events-commands-keys.md).

## `commands:`

Само на корена: командите, които този компонент обработва, по един оператор за всяка. Редовете `enabled:` и `checked:`
под команда казват кога тя може да се изпълни и дали менюто я отбелязва с отметка.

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

Всеки ред се компилира до метода, на който се доставя командата (`on_zoom_window`, `on_clear`). Обработчик, който
има нужда от повече от един оператор или трябва да откаже командата, остава в Python.

## `anchors:`

Къде стои уиджетът, казано чрез ръбове. Компилирането ги превръща в обвързвания на `x`/`y`/`width`/`height`.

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

| Ключ | Означава |
|---|---|
| `left`, `top` | отстъп от началния ръб на родителя |
| `right`, `bottom` | отстъп от крайния ръб на родителя; сам, уиджетът запазва размера си |
| `after: id + gap`, `below: id + gap` | толкова отвъд крайния ръб на съседен уиджет |
| `before: id + gap`, `above: id + gap` | толкова преди началния ръб на съседен уиджет |
| начало и край по една ос | разтягане между тях |
| `fill: N` | и четирите отстъпа |
| `center: horizontal`, `vertical`, `both` | центриран в родителя |

Закотвена страна не може да се пише и като ред със свойство. Дъщерните уиджети на подредба (layout) се разполагат от
подредбата и не приемат котви.

## Блокове `when`

`when CONDITION:` съдържа редове със свойства (и най-много един блок `anchors:`), които заменят собствените на
уиджета, докато условието е изпълнено. Всеки ред, който той заменя, трябва да е написан и извън него.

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

При няколко блока `when` печели първият, чието условие е изпълнено.

## Запазени имена

- `self`, `root`, `parent` и `event` имат значение във всеки израз; никой id, свойство или импорт не може да ги
  заема.
- `when` е ключова дума; никое свойство или id не може да се казва така.
- Всичко, което генераторът пише за себе си, започва с `_`, така че всяко друго име е свободно.

## Надписите се превеждат

Низов литерал, даден на `text`, `title`, `label_text`, `items` или `prompt`, се превежда автоматично и следва
смяната на езика. Низовете на други свойства (`key:`, `history_id:`) са имена и остават, както са написани. Вижте
[Превод и текст отдясно наляво](13-i18n.md).
