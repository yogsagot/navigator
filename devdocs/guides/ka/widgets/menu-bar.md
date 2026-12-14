<!-- source: ca34f140d756 -->
# MenuBar

მენიუების რიგი ეკრანის ზედა კიდეზე: Turbo Vision-ის `TMenuBar`. F10 ან Alt+ასო მენიუს ჩამოშლის. მისი მენიუები [SubMenu-ებია](#submenu-menuitem-და-menuline); თითოეული შეიცავს პუნქტებს, გამყოფებს და შემდგომ ქვემენიუებს.

![მენიუს ზოლი ჩამოშლილი მენიუთი File](../../en/widgets/shots/menu-bar.svg)

## მარკირებაში

მენიუები ხის სახით იწერება. ჩაშენებული ფორმა ყოველ ჩანაწერს ერთ ხაზზე ტოვებს:

```nml
from navml.commands import CascadeWindows, CloseWindow, NextWindow, TileWindows, ZoomWindow
from navml.widgets.menu.menu_bar import MenuBar
from navml.widgets.menu.menu_item import MenuItem
from navml.widgets.menu.menu_line import MenuLine
from navml.widgets.menu.sub_menu import SubMenu

#: The application's menu.
MainMenu(MenuBar):
    SubMenu: text='~F~ile'
        id: file
        MenuItem: text='~O~pen...', key='F3'
        MenuItem: text='~S~ave', key='F2'
        MenuLine:
        MenuItem: text='E~x~it', key='Alt-X'
    SubMenu: text='~W~indow'
        id: window
        tooltip: "Arrange and switch windows"
        MenuItem: text='~Z~oom', command=ZoomWindow
        MenuItem: text='~N~ext', command=NextWindow
        MenuLine:
        MenuItem: text='~T~ile', command=TileWindows
        MenuItem: text='C~a~scade', command=CascadeWindows
        MenuLine:
        MenuItem: text='~C~lose', command=CloseWindow
```

ყოველ ქვემენიუს მიეცით `id`: ასე პოულობს მას Python (`main_menu.window`). File-ის პუნქტები ჯერ არცერთ ბრძანებას არ ასახელებენ, ამიტომ ნაცრისფრად ჩანან: თითოეულს მიეცით `command=` ისეთი ბრძანებისა, რომელსაც თქვენი აპლიკაცია ამუშავებს, როგორც ქვემოთ Python-ის მაგალითშია.

## Python-ში

`MenuBar` და `SubMenu` მენიუების აგებისა და შეცვლის ერთსა და იმავე მეთოდებს იზიარებენ. ღუზა (`before=`, `after=`) არის ჩანაწერი, მისი ინგლისური წარწერა ტილდების გარეშე, ან ბრძანება.

<!-- shot: 60x10 -->
```python
from navkit.commands import Command
from navml.commands import NextWindow, ZoomWindow
from navml.widgets.menu.menu_bar import MenuBar


class Open(Command):
    title = "Open"


class Save(Command):
    title = "Save"


class SaveAs(Command):
    title = "Save as"


class Exit(Command):
    title = "Exit"


def example() -> MenuBar:
    bar = MenuBar(width=60, height=1)
    file = bar.add_submenu("~F~ile")
    file.add_item("~O~pen...", Open, key="F3")
    file.add_item("~S~ave", Save, key="F2")
    file.add_line()
    file.add_item("E~x~it", Exit, key="Alt-X")
    file.add_item("Save ~a~s...", SaveAs, after="Save")
    window = bar.add_submenu("~W~indow")
    window.add_item("~Z~oom", ZoomWindow)
    window.add_item("~N~ext", NextWindow)
    return bar
```

პუნქტი ჩართულია, სანამ აპლიკაციაში რაიმეს შეუძლია მისი ბრძანების შესრულება: ბლოკს `commands:` ან დამმუშავებელს `on_<command>` ფოკუსირებულ ვიჯეტზე ან მის რომელიმე მშობელზე.

ჩანაწერების შეცვლა აპლიკაციის მუშაობის დროს შეიძლება:

```python
from navml.widgets.menu.menu_bar import MenuBar

bar = MenuBar()
file = bar.add_submenu("~F~ile")
file.add_item("~O~pen", key="F3")
file.add_item("~Q~uit")
file.entry("Open").disabled = True    # greyed whatever its command says
file.entry("Quit").hidden = True      # left out of the box
file.remove_entry("Open")
```

## SubMenu, MenuItem და MenuLine

| ვიჯეტი | რა არის | მისი ხაზები |
|---|---|---|
| `SubMenu` | მენიუს ყუთი, ზოლზე ან სხვა მენიუს შიგნით | `text`, `id`, `tooltip`, `help_topic`; `after`/`before`, როცა მას ფანჯარა ზოლს უმატებს |
| `MenuItem` | ერთი ჩანაწერი, რომელიც ბრძანებას ითხოვს | `text`, `command`, `key`, `tooltip`, `help_topic`, `ticked` |
| `MenuLine` | გამყოფი | არცერთი |

- პუნქტი, რომლის ბრძანებასაც ამჟამად ვერაფერი ასრულებს, ნაცრისფერია; პუნქტი `command`-ის გარეშე მენიუს ზოლში ყოველთვის ნაცრისფერია (სამაგიეროდ [PopupMenu](popup-menu.md) პასუხობს მას).
- `key` მხოლოდ მაშინ ჩანს, როცა ბრძანებას არცერთი ღილაკების ცხრილი არ ანიჭებს ღილაკს; მინიჭებული ღილაკი მინიჭებიდან იკითხება.
- ✓ პუნქტის გვერდით ბრძანების `checks()`-ია; `ticked: True` მას ყოველ შემთხვევაში მონიშნავს.

## ღილაკები

| ღილაკი | რას აკეთებს |
|---|---|
| F10 | პირველი მენიუს ჩამოშლა |
| Alt+ასო | იმ მენიუს ჩამოშლა, რომლის წარწერაც ამ ასოს გამოყოფს |
| Left, Right | მეზობელი მენიუ |
| Up, Down, Home, End | გადაადგილება ღია მენიუში |
| Enter, ასო | გამოყოფილი ან ასოთი მონიშნული პუნქტის შესრულება |
| Esc | მენიუს დახურვა |

## იხილეთ აგრეთვე

- [`MenuBar` ბიბლიოთეკის ცნობარში](../../../reference/navml/widgets/menu/menu_bar/menu_bar.md#menubar)
- [MenuBox](menu-box.md), [PopupMenu](popup-menu.md), [ContextMenu](context-menu.md)
- [ფანჯრები და მენიუები](../10-windows-and-menus.md)
