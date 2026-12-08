<!-- source: a4f4642c6a46 -->
# Мова `.nml`

Документ `.nml` оголошує один клас віджета: його властивості, його дочірні віджети та їхнє розташування, а також
однорядкові реакції на події. Збирання перетворює його на Python (див. [Компоненти](08-components.md)). Синтаксис
базується на відступах, як у Kivy; модель — як у QML: дерево віджетів, значення властивостей яких є виразами, що
лишаються актуальними.

## Документ цілком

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

Згори донизу: імпорти Python, документаційний коментар `#:`, кореневий блок, що називає клас і його базу, оголошена
властивість, три рядки, які задають властивості, оголошені базою, а потім три дочірні віджети, кожен окремим блоком.

## Лексичні правила

- Блоки утворюються відступами з пропусків. Табуляція — помилка.
- Рядок, що закінчується на `:` і після якого нічого немає, відкриває блок.
- Логічний рядок продовжується, лише поки відкрита дужка, як у Python.
- `#` починає коментар, лише коли за ним іде пропуск, кінець рядка або `:`, тож `#1e1e2e` у блоці `style:` — це
  колір.
- Рядки `#:` безпосередньо над оголошенням, рядком властивості або дочірнім віджетом — це його документація.
  Генератор копіює їх у Python, який пише.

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

## Імпорти та кореневий блок

Документ називає свої типи звичайними рядками Python `from ... import ...`, які дослівно копіюються в згенерований
модуль. `import *` і `from __future__` відхиляються.

Заголовок кореневого блоку називає клас. `Name(Base):` успадковує від імпортованого класу; просто `Name:` успадковує
від [`Widget`](../../reference/navkit/widget.md#widget).

```nml
from navml.widgets.window import Window

#: A window on the desktop.
NotesWindow(Window):
    title: "Notes"
```

- Кореневий блок не має `id`: у кожному виразі він — `root`.
- Пишіть просто `Banner:`, ніколи `Banner(Widget):`; названу базу потрібно імпортувати.
- Тип дочірнього віджета має створюватися без аргументів: дочірній блок компілюється в `Type(parent=self)`.

## Дочірні віджети та id

Заголовок із великої літери всередині блоку — це дочірній віджет. `id` робить його атрибутом кореня, доступним із
кожного виразу в документі та з половини на Python.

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

- id унікальний у документі й не повинен затіняти властивість кореня (`name` — це `Widget.name`, тож його
  відхиляють).
- У Python дочірній віджет — це `prompt.query`.

## Рядки властивостей

`name: expression` задає властивість. Вираз, який читає щось реактивне, стає **прив'язкою**: його обчислюють знову
щоразу, коли змінюється те, що він прочитав.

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

Імена у виразі розв'язуються в такому порядку:

| Ім'я | Означає |
|---|---|
| `self` | віджет, на якому стоїть рядок |
| `parent` | батьківський віджет цього віджета |
| `root` | компонент, який оголошує документ |
| властивість самого віджета (`width`, `text`) | цю властивість |
| `id` | цей дочірній віджет кореня |
| будь-що інше | глобальне ім'я: вбудоване або імпортоване |

Просте ім'я передусім означає власну властивість віджета: під `Label` `text` — це надпис мітки, навіть якщо є
`id: text`. Щоб дістатися дочірнього віджета, пишіть `root.text`.

Рядок, який не читає нічого реактивного, — це звичайне присвоєння (`width: 11`). Рядок, що читає імпортований модуль
або об'єкт (`SETTINGS.interface.clock`), прив'язується, бо це може змінитися.

## Задати один раз: `name = expression`

`=` замість `:` обчислює вираз один раз, під час побудови віджета, і присвоює результат. Використовуйте це для
властивості, яку пізніше змінює сам віджет (шлях панелі, прямокутник вікна), а прив'язка цього не дозволила б.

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

Присвоєння поверх живої прив'язки викидає виняток, тож усе, що змінює властивість під час навігації, не повинно її
прив'язувати.

## Оголошення

П'ять рядків-директив оголошують щось на класі кореня. Усі вони — рядки кореневого блоку.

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

- Значення `property` — це вирази; тип виводиться зі значення за замовчуванням.
- Значення `style_property` — це значення таблиці стилів, а не Python: `auto | none`, `0`, `true`.
- Цілі `alias` мають вигляд `id.attribute`, на один рівень углиб. Прив'язку, присвоєну через псевдонім, обчислюють
  відносно віджета, який оголошує псевдонім.
- `class` має називати атрибут, який база вже має, а його значення може використовувати лише імпорти.
- `event Submitted` дає класу запис в `emits` та ім'я обробника `on_submitted`. Подію, яку надсилає половина на
  Python, натомість оголошують у Python, ніколи в обох місцях.

## Обробники

`on_<event>: statement` на віджеті — це однорядковий обробник. Його єдиний аргумент — `event`; він завжди поглинає
подію. `await` дозволено.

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

- Рядок може обробляти лише подію, яку надсилає клас віджета (`Button` надсилає `ClickEvent`, тому `on_click`).
- Усе, що довше за одну інструкцію, — це метод у половині на Python, який рядок викликає.
- Щоб відкрити діалог з обробника, передайте його `spawn`: `on_click: root.spawn(root.edit_link())`. Ніколи не
  чекайте (await) діалогу всередині обробника.

Кожен дочірній віджет з `id` також отримує метод `on_<id>_<event>` для кожної події, яку надсилає його клас.
Згенерований метод нічого не робить; перевизначте його в половині на Python:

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

Явний рядок `on_click:` на цьому дочірньому віджеті замінює маршрут `on_browse_click`.

## Вбудована форма дочірнього віджета

Заголовок дочірнього віджета може нести його властивості як іменовані аргументи. Кожен стає рядком властивості, який
він заміщує, тож результат той самий, що й у блоковій формі. Тіло все одно може йти далі.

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

У заголовку не дозволено: `id=`, `on_*=` та блоки (`style`, `keys`, `anchors`, `when`). Кореневий блок не має
вбудованої форми.

## `style:`

Блок `style:` на будь-якому віджеті — це набір оголошень таблиці стилів лише для цього віджета. Його перевіряють під
час збирання; `$variables` розв'язуються, коли програма працює. Див. [Таблиці стилів](06-stylesheets.md).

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

Лише на корені: таблиця клавіш компонента, специфікація клавіші → команда.

```nml
from navml.commands import CloseWindow, ZoomWindow
from navml.widgets.window import Window

LogWindow(Window):
    keys:
        escape: CloseWindow
        f5: ZoomWindow
        ctrl+k z: ZoomWindow
```

`ctrl+k z` — це акорд: дві клавіші по черзі. Див. [Події, команди та клавіші](05-events-commands-keys.md).

## `commands:`

Лише на корені: команди, які обробляє цей компонент, по одній інструкції на кожну. Рядки `enabled:` і `checked:` під
командою кажуть, коли її можна виконати і чи позначає її меню.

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

Кожен рядок компілюється в метод, якому доставляється команда (`on_zoom_window`, `on_clear`). Обробник, якому
потрібно більше за одну інструкцію або який мусить відхилити команду, лишається в Python.

## `anchors:`

Де стоїть віджет, сказано через краї. Збирання перетворює їх на прив'язки `x`/`y`/`width`/`height`.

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

| Ключ | Означає |
|---|---|
| `left`, `top` | відступ від початкового краю батьківського віджета |
| `right`, `bottom` | відступ від кінцевого краю батьківського віджета; сам по собі зберігає розмір віджета |
| `after: id + gap`, `below: id + gap` | на стільки далі за кінцевий край сусіднього віджета |
| `before: id + gap`, `above: id + gap` | на стільки не доходячи до початкового краю сусіднього віджета |
| початок і кінець на одній осі | розтягнути між ними |
| `fill: N` | усі чотири відступи |
| `center: horizontal`, `vertical`, `both` | по центру батьківського віджета |

Прив'язану сторону не можна водночас записати рядком властивості. Дочірні віджети компонування розташовує саме
компонування, і якорів вони не приймають.

## Блоки `when`

`when CONDITION:` містить рядки властивостей (і не більше одного блоку `anchors:`), які замінюють власні рядки
віджета, поки умова виконується. Кожен рядок, який він замінює, має бути записаний і поза ним.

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

Кілька блоків `when`: перемагає перший, умова якого виконується.

## Зарезервовані імена

- `self`, `root`, `parent` і `event` мають значення в кожному виразі; жоден id, властивість чи імпорт не може їх
  зайняти.
- `when` — ключове слово; так не можна назвати жодну властивість чи id.
- Усе, що генератор пише для себе, починається з `_`, тож будь-яке інше ім'я вільне.

## Надписи перекладаються

Рядковий літерал, переданий у `text`, `title`, `label_text`, `items` або `prompt`, перекладається автоматично й
змінюється разом зі зміною мови. Рядки інших властивостей (`key:`, `history_id:`) — це імена, вони лишаються як
написано. Див. [Переклад і текст справа наліво](13-i18n.md).
