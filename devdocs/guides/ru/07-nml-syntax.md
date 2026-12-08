<!-- source: a4f4642c6a46 -->
# Язык `.nml`

Документ `.nml` объявляет один класс виджета: его свойства, его дочерние виджеты и их размещение, а также однострочные
реакции на события. Сборка превращает его в Python (см. [Компоненты](08-components.md)). Синтаксис основан на
отступах, как у Kivy; модель взята у QML: дерево виджетов, значения свойств которых — выражения, остающиеся
актуальными.

## Документ целиком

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

Сверху вниз: импорты Python, документирующий комментарий `#:`, корневой блок, называющий класс и его базу,
объявленное свойство, три строки, задающие свойства, которые объявляет база, а затем три дочерних виджета, у каждого
свой блок.

## Лексические правила

- Блоки образуются отступами из пробелов. Табуляция — ошибка.
- Строка, которая заканчивается на `:` и после этого ничего не содержит, открывает блок.
- Логическая строка продолжается, только пока открыта скобка, как в Python.
- `#` начинает комментарий, только если за ним следует пробел, конец строки или `:`, поэтому `#1e1e2e` в блоке
  `style:` — это цвет.
- Строки `#:` непосредственно над объявлением, строкой свойства или дочерним виджетом — его документация. Генератор
  копирует их в Python, который пишет.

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

## Импорты и корневой блок

Документ называет свои типы обычными строками Python `from ... import ...`, которые дословно копируются в
сгенерированный модуль. `import *` и `from __future__` отвергаются.

Заголовок корневого блока называет класс. `Name(Base):` наследует от импортированного класса; голый `Name:`
наследует от [`Widget`](../../reference/navkit/widget.md#widget).

```nml
from navml.widgets.window import Window

#: A window on the desktop.
NotesWindow(Window):
    title: "Notes"
```

- У корневого блока нет `id`: в каждом выражении он — `root`.
- Пишите голый `Banner:`, а не `Banner(Widget):`; именованная база должна быть импортирована.
- Тип дочернего виджета должен создаваться без аргументов: дочерний блок компилируется в `Type(parent=self)`.

## Дочерние виджеты и id

Заголовок с заглавной буквы внутри блока — это дочерний виджет. `id` делает его атрибутом корня, доступным из любого
выражения документа и из Python-половины.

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

- id уникален в документе и не должен заслонять свойство корня (`name` — это `Widget.name`, поэтому он
  отвергается).
- В Python дочерний виджет — это `prompt.query`.

## Строки свойств

`name: expression` задаёт свойство. Выражение, которое читает что-либо реактивное, становится **привязкой**: оно
вычисляется заново всякий раз, когда меняется то, что оно прочитало.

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

Имена в выражении разрешаются в таком порядке:

| Имя | Означает |
|---|---|
| `self` | виджет, на котором стоит строка |
| `parent` | родителя этого виджета |
| `root` | компонент, который объявляет документ |
| свойство самого виджета (`width`, `text`) | это свойство |
| `id` | этот дочерний виджет корня |
| что-либо другое | глобальное имя: встроенное или импортированное |

Голое имя означает в первую очередь собственное свойство виджета: под `Label` `text` — это надпись метки, даже если
есть `id: text`. Чтобы добраться до дочернего виджета, пишите `root.text`.

Строка, которая не читает ничего реактивного, — это обычное присваивание (`width: 11`). Строка, читающая
импортированный модуль или объект (`SETTINGS.interface.clock`), привязывается, поскольку это может измениться.

## Задать один раз: `name = expression`

`=` вместо `:` вычисляет выражение один раз, пока строится виджет, и присваивает результат. Используйте его для
свойства, которое виджет позже меняет сам (путь панели, прямоугольник окна), что привязка запретила бы.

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

Присваивание поверх действующей привязки выбрасывает исключение, поэтому свойство, которое меняется при навигации, нельзя
привязывать.

## Объявления

Пять строк-директив объявляют что-либо в классе корня. Все они — строки корневого блока.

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

- Значения `property` — выражения; тип выводится из значения по умолчанию.
- Значения `style_property` — значения таблицы стилей, а не Python: `auto | none`, `0`, `true`.
- Цели `alias` — это `id.attribute`, на один уровень вглубь. Привязка, присвоенная через псевдоним, вычисляется
  относительно виджета, объявившего псевдоним.
- `class` должен называть атрибут, который у базы уже есть, а его значение может использовать только импорты.
- `event Submitted` даёт классу запись в `emits` и имя обработчика, `on_submitted`. Событие, которое отправляет
  Python-половина, объявляется в Python, и никогда в обоих местах.

## Обработчики

`on_<event>: statement` на виджете — однострочный обработчик. Его единственный аргумент — `event`; он всегда
поглощает событие. `await` разрешён.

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

- Строка может обрабатывать только событие, которое отправляет класс виджета (`Button` отправляет `ClickEvent`,
  поэтому `on_click`).
- Всё, что длиннее одного оператора, — метод в Python-половине, который строка вызывает.
- Чтобы запустить диалог из обработчика, передайте его в `spawn`: `on_click: root.spawn(root.edit_link())`. Никогда
  не ожидайте (await) диалог внутри обработчика.

Каждый дочерний виджет с `id` также получает метод `on_<id>_<event>` для каждого события, которое отправляет его
класс. Сгенерированный ничего не делает; переопределите его в Python-половине:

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

Явная строка `on_click:` на этом дочернем виджете заменяет маршрут `on_browse_click`.

## Встроенная форма дочернего виджета

Заголовок дочернего виджета может нести его свойства как именованные аргументы. Каждый становится строкой свойства,
которую он заменяет, поэтому результат такой же, как в блочной форме. Тело всё равно может следовать.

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

В заголовке не разрешены: `id=`, `on_*=` и блоки (`style`, `keys`, `anchors`, `when`). У корневого блока встроенной
формы нет.

## `style:`

Блок `style:` на любом виджете — набор объявлений таблицы стилей только для этого виджета. Он проверяется при
сборке; `$variables` разрешаются при выполнении программы. См. [Таблицы стилей](06-stylesheets.md).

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

Только в корне: таблица клавиш компонента, описание клавиши → команда.

```nml
from navml.commands import CloseWindow, ZoomWindow
from navml.widgets.window import Window

LogWindow(Window):
    keys:
        escape: CloseWindow
        f5: ZoomWindow
        ctrl+k z: ZoomWindow
```

`ctrl+k z` — это аккорд: две клавиши по очереди. См. [События, команды и клавиши](05-events-commands-keys.md).

## `commands:`

Только в корне: команды, которые обрабатывает этот компонент, по одному оператору на каждую. Строки `enabled:` и
`checked:` под командой говорят, когда она может выполняться и ставит ли меню у неё галочку.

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

Каждая строка компилируется в метод, которому доставляется команда (`on_zoom_window`, `on_clear`). Обработчик,
которому нужно больше одного оператора или который должен отклонить команду, остаётся в Python.

## `anchors:`

Где находится виджет, выраженное через края. Сборка превращает их в привязки `x`/`y`/`width`/`height`.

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

| Ключ | Означает |
|---|---|
| `left`, `top` | отступ от начального края родителя |
| `right`, `bottom` | отступ от конечного края родителя; сам по себе виджет сохраняет свой размер |
| `after: id + gap`, `below: id + gap` | на столько дальше конечного края соседнего виджета |
| `before: id + gap`, `above: id + gap` | на столько не доходя до начального края соседнего виджета |
| начало и конец на одной оси | растянуть между ними |
| `fill: N` | все четыре отступа |
| `center: horizontal`, `vertical`, `both` | по центру родителя |

Привязанную сторону нельзя одновременно записать строкой свойства. Дочерние виджеты компоновки размещает компоновка,
и якорей они не принимают.

## Блоки `when`

`when CONDITION:` содержит строки свойств (и не более одного блока `anchors:`), которые заменяют собственные строки
виджета, пока условие выполняется. Каждая заменяемая строка должна быть записана и вне блока.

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

Если блоков `when` несколько, побеждает первый, условие которого выполняется.

## Зарезервированные имена

- `self`, `root`, `parent` и `event` что-то означают в каждом выражении; ни id, ни свойство, ни импорт не может их
  занимать.
- `when` — ключевое слово; ни свойство, ни id не может так называться.
- Всё, что генератор пишет для себя, начинается с `_`, поэтому любое другое имя свободно.

## Надписи переводятся

Строковый литерал, переданный в `text`, `title`, `label_text`, `items` или `prompt`, переводится автоматически и
следует за сменой языка. Строки других свойств (`key:`, `history_id:`) — это имена, и они остаются как написаны. См.
[Перевод и текст справа налево](13-i18n.md).
