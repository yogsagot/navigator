<!-- source: a4f4642c6a46 -->
# ენა `.nml`

დოკუმენტი `.nml` ერთ ვიჯეტის კლასს აცხადებს: მის თვისებებს, მის შვილებს და მათ განლაგებას, ასევე მოვლენებზე
ერთსტრიქონიან რეაქციებს. აწყობა მას Python-ად აქცევს (იხ. [კომპონენტები](08-components.md)). სინტაქსი შეწევებზეა
დაფუძნებული, როგორც Kivy-ში; მოდელი QML-ისაა: ვიჯეტების ხე, რომლის თვისებების მნიშვნელობები გამოსახულებებია და
მუდამ განახლებული რჩება.

## სრული დოკუმენტი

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

ზემოდან ქვემოთ: Python-ის იმპორტები, `#:` დოკუმენტაციის კომენტარი, ძირეული ბლოკი, რომელიც კლასსა და მის საბაზო
კლასს ასახელებს, გამოცხადებული თვისება, სამი სტრიქონი, რომლებიც საბაზო კლასის გამოცხადებულ თვისებებს აყენებს, და
შემდეგ სამი შვილი, თითოეული საკუთარი ბლოკით.

## ლექსიკური წესები

- ბლოკები შეწევით იქმნება, ჰარებით. ტაბულაცია შეცდომაა.
- სტრიქონი, რომელიც `:`-ით მთავრდება და მის შემდეგ არაფერია, ბლოკს ხსნის.
- ლოგიკური სტრიქონი გრძელდება მხოლოდ მანამ, სანამ ფრჩხილი ღიაა, როგორც Python-ში.
- `#` კომენტარს იწყებს მხოლოდ მაშინ, როცა მას მოსდევს ჰარი, სტრიქონის დასასრული ან `:`, ამიტომ `#1e1e2e` ბლოკში
  `style:` ფერია.
- სტრიქონები `#:` უშუალოდ დეკლარაციის, თვისების სტრიქონის ან შვილის ზემოთ მისი დოკუმენტაციაა. გენერატორი მათ მის
  მიერ დაწერილ Python-ში აკოპირებს.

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

## იმპორტები და ძირეული ბლოკი

დოკუმენტი თავის ტიპებს ასახელებს Python-ის ჩვეულებრივი `from ... import ...` სტრიქონებით, რომლებიც უცვლელად
კოპირდება გენერირებულ მოდულში. `import *` და `from __future__` უარყოფილია.

ძირეული ბლოკის თავი კლასს ასახელებს. `Name(Base):` იმპორტირებული კლასიდან მემკვიდრეობს; შიშველი `Name:`
მემკვიდრეობს [`Widget`](../../reference/navkit/widget.md#widget)-იდან.

```nml
from navml.widgets.window import Window

#: A window on the desktop.
NotesWindow(Window):
    title: "Notes"
```

- ძირეული ბლოკი `id`-ს არ იღებს: ყოველ გამოსახულებაში იგი არის `root`.
- დაწერეთ შიშველი `Banner:` და არასოდეს `Banner(Widget):`; დასახელებული საბაზო კლასი იმპორტირებული უნდა იყოს.
- შვილის ტიპი არგუმენტების გარეშე უნდა იქმნებოდეს: შვილის ბლოკი კომპილირდება როგორც `Type(parent=self)`.

## შვილები და id

ბლოკის შიგნით დიდი ასოთი დაწყებული თავი შვილი ვიჯეტია. `id` მას ძირეული ელემენტის ატრიბუტად აქცევს, რომელიც
ხელმისაწვდომია დოკუმენტის ყოველი გამოსახულებიდან და Python-ის ნახევრიდან.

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

- id დოკუმენტში უნიკალურია და არ უნდა ფარავდეს ძირეული ელემენტის თვისებას (`name` არის `Widget.name`, ამიტომ
  უარყოფილია).
- Python-ში შვილი არის `prompt.query`.

## თვისების სტრიქონები

`name: expression` თვისებას აყენებს. გამოსახულება, რომელიც რაიმე რეაქტიულს კითხულობს, **მიბმა** ხდება: იგი
ხელახლა გამოითვლება ყოველთვის, როცა წაკითხული იცვლება.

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

გამოსახულებაში სახელები ამ თანმიმდევრობით იხსნება:

| სახელი | ნიშნავს |
|---|---|
| `self` | ვიჯეტს, რომელზეც სტრიქონია |
| `parent` | ამ ვიჯეტის მშობელს |
| `root` | კომპონენტს, რომელსაც დოკუმენტი აცხადებს |
| თავად ვიჯეტის თვისება (`width`, `text`) | ამ თვისებას |
| `id` | ძირეული ელემენტის ამ შვილს |
| ყველაფერი დანარჩენი | გლობალურს: ჩაშენებულს ან იმპორტს |

შიშველი სახელი პირველ რიგში ვიჯეტის საკუთარ თვისებას ნიშნავს: `Label`-ის ქვეშ `text` ჭდის წარწერაა, თუნდაც
არსებობდეს `id: text`. შვილამდე მისაღწევად დაწერეთ `root.text`.

სტრიქონი, რომელიც არაფერს რეაქტიულს არ კითხულობს, ჩვეულებრივი მინიჭებაა (`width: 11`). სტრიქონი, რომელიც
იმპორტირებულ მოდულს ან ობიექტს კითხულობს (`SETTINGS.interface.clock`), მიბმულია, რადგან ის შეიძლება შეიცვალოს.

## ერთჯერადი მინიჭება: `name = expression`

`=` `:`-ის ნაცვლად გამოსახულებას ერთხელ გამოითვლის, ვიჯეტის აგებისას, და შედეგს მიანიჭებს. გამოიყენეთ ეს
თვისებისთვის, რომელსაც მოგვიანებით თავად ვიჯეტი ცვლის (პანელის გზა, ფანჯრის მართკუთხედი) და რასაც მიბმა
აკრძალავდა.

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

ცოცხალ მიბმაზე მინიჭება გამონაკლისს აგდებს, ამიტომ ის, რაც თვისებას ცვლის ნავიგაციისას, მას არ უნდა მიაბას.

## დეკლარაციები

ხუთი დირექტივის სტრიქონი ძირეული ელემენტის კლასზე რაღაცას აცხადებს. ყველა მათგანი ძირეული ბლოკის სტრიქონია.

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

- `property`-ის მნიშვნელობები გამოსახულებებია; ტიპი ნაგულისხმევი მნიშვნელობიდან გამოიყვანება.
- `style_property`-ის მნიშვნელობები სტილების ცხრილის მნიშვნელობებია და არა Python: `auto | none`, `0`, `true`.
- `alias`-ის სამიზნეებია `id.attribute`, ერთი დონის სიღრმით. ფსევდონიმის გავლით მინიჭებული მიბმა ფსევდონიმის
  მქონე ვიჯეტის მიმართ გამოითვლება.
- `class` უნდა ასახელებდეს ატრიბუტს, რომელიც საბაზო კლასს უკვე აქვს, და მის მნიშვნელობას მხოლოდ იმპორტების
  გამოყენება შეუძლია.
- `event Submitted` კლასს აძლევს `emits`-ის ჩანაწერს და დამმუშავებლის სახელს, `on_submitted`. მოვლენა, რომელსაც
  Python-ის ნახევარი აგზავნის, Python-შივე ცხადდება და არასოდეს ორივეგან.

## დამმუშავებლები

`on_<event>: statement` ვიჯეტზე ერთსტრიქონიანი დამმუშავებელია. მისი ერთადერთი არგუმენტია `event`; იგი მოვლენას
ყოველთვის მოიხმარს. `await` დაშვებულია.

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

- სტრიქონს შეუძლია მხოლოდ ისეთი მოვლენის დამუშავება, რომელსაც ვიჯეტის კლასი აგზავნის (`Button` აგზავნის
  `ClickEvent`-ს, ამიტომ `on_click`).
- ყველაფერი, რაც ერთ ინსტრუქციაზე გრძელია, Python-ის ნახევრის მეთოდია, რომელსაც სტრიქონი იძახებს.
- დამმუშავებლიდან დიალოგის დასაწყებად გადაეცით იგი `spawn`-ს: `on_click: root.spawn(root.edit_link())`.
  დამმუშავებლის შიგნით დიალოგს არასოდეს დაელოდოთ (await).

`id`-ის მქონე ყოველი შვილი ასევე იღებს მეთოდს `on_<id>_<event>` ყოველი მოვლენისთვის, რომელსაც მისი კლასი აგზავნის.
გენერირებული მეთოდი არაფერს აკეთებს; გადაფარეთ იგი Python-ის ნახევარში:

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

ცხადი სტრიქონი `on_click:` ამ შვილზე `on_browse_click`-ის მარშრუტს ცვლის.

## შვილის ჩაშენებული ფორმა

შვილის თავს შეუძლია თავისი თვისებები საკვანძო არგუმენტებად ატაროს. თითოეული ხდება თვისების ის სტრიქონი, რომელსაც
ის ცვლის, ამიტომ შედეგი ბლოკის ფორმისას იგივეა. მას შემდეგ ტანი მაინც შეიძლება მოჰყვეს.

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

თავზე დაუშვებელია: `id=`, `on_*=` და ბლოკები (`style`, `keys`, `anchors`, `when`). ძირეულ ბლოკს ჩაშენებული ფორმა
არ აქვს.

## `style:`

ბლოკი `style:` ნებისმიერ ვიჯეტზე სტილების ცხრილის დეკლარაციების ნაკრებია მხოლოდ ამ ვიჯეტისთვის. იგი აწყობისას
მოწმდება; `$variables` პროგრამის გაშვებისას იხსნება. იხ. [სტილების ცხრილები](06-stylesheets.md).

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

მხოლოდ ძირეულ ელემენტზე: კომპონენტის ღილაკების ცხრილი, ღილაკის აღწერა ბრძანებასთან.

```nml
from navml.commands import CloseWindow, ZoomWindow
from navml.widgets.window import Window

LogWindow(Window):
    keys:
        escape: CloseWindow
        f5: ZoomWindow
        ctrl+k z: ZoomWindow
```

`ctrl+k z` აკორდია: ორი ღილაკი ერთმანეთის მიყოლებით. იხ. [მოვლენები, ბრძანებები და ღილაკები](05-events-commands-keys.md).

## `commands:`

მხოლოდ ძირეულ ელემენტზე: ბრძანებები, რომლებსაც ეს კომპონენტი ამუშავებს, თითო ინსტრუქცია თითოეულზე. სტრიქონები
`enabled:` და `checked:` ბრძანების ქვეშ ამბობს, როდის შეიძლება მისი გაშვება და მონიშნავს თუ არა მას მენიუ.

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

თითოეული სტრიქონი კომპილირდება იმ მეთოდად, რომელსაც ბრძანება მიეწოდება (`on_zoom_window`, `on_clear`).
დამმუშავებელი, რომელსაც ერთზე მეტი ინსტრუქცია სჭირდება ან ბრძანებაზე უარი უნდა თქვას, Python-ში რჩება.

## `anchors:`

სად დგას ვიჯეტი, კიდეებით გამოხატული. აწყობა მათ `x`/`y`/`width`/`height` მიბმებად აქცევს.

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

| გასაღები | ნიშნავს |
|---|---|
| `left`, `top` | დაშორება მშობლის საწყისი კიდიდან |
| `right`, `bottom` | დაშორება მშობლის ბოლო კიდიდან; მარტოდ ვიჯეტი ზომას ინარჩუნებს |
| `after: id + gap`, `below: id + gap` | ამდენით მეზობლის ბოლო კიდის იქით |
| `before: id + gap`, `above: id + gap` | ამდენით მეზობლის საწყის კიდემდე |
| საწყისი და ბოლო ერთ ღერძზე | გაჭიმვა მათ შორის |
| `fill: N` | ოთხივე დაშორება |
| `center: horizontal`, `vertical`, `both` | მშობელში ცენტრირებული |

მიმაგრებული მხარე თვისების სტრიქონადაც ვერ დაიწერება. განლაგების შვილებს განლაგება ათავსებს და ისინი anchors-ს არ
იღებენ.

## ბლოკები `when`

`when CONDITION:` შეიცავს თვისების სტრიქონებს (და არაუმეტეს ერთი `anchors:` ბლოკისა), რომლებიც ვიჯეტის საკუთარს
ცვლის, სანამ პირობა სრულდება. ყოველი სტრიქონი, რომელსაც იგი ცვლის, მის გარეთაც უნდა იყოს დაწერილი.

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

რამდენიმე `when` ბლოკი: იმარჯვებს პირველი, რომლის პირობაც სრულდება.

## დაცული სახელები

- `self`, `root`, `parent` და `event` ყოველ გამოსახულებაში რაღაცას ნიშნავს; ვერცერთი id, თვისება ან იმპორტი მათ
  ვერ დაიკავებს.
- `when` საკვანძო სიტყვაა; ვერცერთი თვისება ან id ასე ვერ დაერქმევა.
- ყველაფერი, რასაც გენერატორი თავისთვის წერს, `_`-ით იწყება, ამიტომ ნებისმიერი სხვა სახელი თავისუფალია.

## წარწერები ითარგმნება

სტრიქონული ლიტერალი, მიცემული `text`-ის, `title`-ის, `label_text`-ის, `items`-ის ან `prompt`-ისთვის, ავტომატურად
ითარგმნება და ენის ცვლილებას მიჰყვება. სხვა თვისებების სტრიქონები (`key:`, `history_id:`) სახელებია და ისე რჩება,
როგორც დაწერილია. იხ. [თარგმანი და მარჯვნიდან მარცხნივ ტექსტი](13-i18n.md).
