<!-- source: ca7062c22550 -->
# MenuBox

ერთი ღია მენიუ: ჩანაწერების ჩარჩოში ჩასმული სვეტი, რომლის ერთ-ერთი ჩანაწერი არჩეულია, დახატული ისე, როგორც მას Turbo Vision-ის `TMenuBox.Draw` ხატავს. [MenuBar](menu-bar.md) მას თავისი წარწერის ქვეშ ჩამოშლის, [PopupMenu](popup-menu.md) კი ნებისმიერ ადგილას ხსნის; `MenuBox` ის არის, რასაც ისინი ხატავენ, და საკუთარ ღილაკებს არ იღებს.

![მენიუს ყუთი სათაურით „Edit“, არჩეულია მეორე ჩანაწერი, ერთი კი ნაცრისფერია](../../en/widgets/shots/menu-box.svg)

აპლიკაცია ყუთს იშვიათად ქმნის თავად: ის წერს [SubMenu](menu-bar.md#submenu-menuitem-და-menuline)-ს და მის გახსნას ზოლს ან ამომხტარ მენიუს ანდობს. პირდაპირ შექმენით, როცა გსურთ დახატოთ მენიუ, რომელიც კლავიატურას არ იღებს, მაგალითად გადახედვისთვის.

## მარკირებაში

რასაც ყუთი აჩვენებს, `SubMenu`-ის ჩანაწერებია; თავად ყუთს ის ქმნის, ვინც მას ხსნის:

```nml
from navml.widgets.dialog.commands import ClipboardCopy, ClipboardCut, ClipboardPaste
from navml.widgets.menu.menu_item import MenuItem
from navml.widgets.menu.menu_line import MenuLine
from navml.widgets.menu.sub_menu import SubMenu

#: The entries an Edit box shows.
EditMenu(SubMenu):
    text: "~E~dit"
    MenuItem: text='Cu~t~', command=ClipboardCut
    MenuItem: text='~C~opy', command=ClipboardCopy
    MenuItem: text='~P~aste', command=ClipboardPaste
```

## Python-ში

<!-- shot: 32x10 -->
```python
from navml.widgets.dialog.commands import ClipboardCopy, ClipboardCut, ClipboardPaste, SelectAll
from navml.widgets.menu.menu_box import MenuBox
from navml.widgets.menu.sub_menu import SubMenu


def example() -> MenuBox:
    menu = SubMenu(text="~E~dit")
    menu.add_item("Cu~t~", ClipboardCut, key="Shift-Del")
    menu.add_item("~C~opy", ClipboardCopy, key="Ctrl-Ins")
    menu.add_item("~P~aste", ClipboardPaste, key="Shift-Ins").disabled = True
    menu.add_line()
    menu.add_item("Select ~a~ll", SelectAll)
    box = MenuBox(menu, title="Edit")
    width, height = MenuBox.measure(menu, title="Edit")
    box.pin_rect(2, 1, width, height)    # a box keeps the size it is opened with
    box.current = 1
    return box
```

`MenuBox.measure(menu)` არის `(width, height)`, რომელსაც *menu*-ს ყუთი იკავებს: ყველაზე განიერი ჩანაწერი პლუს ექვსი, მისი ღილაკი და ორი ჰარი, არასოდეს ათზე ნაკლები; თითო სტრიქონი ყოველ ჩანაწერზე და ორი ჩარჩოსთვის. ამაზე დაბლა გახსნილი ყუთი გადაიხვევა, ჩარჩოზე `▲` და `▼` ნიშნებით იქ, სადაც ჩანაწერები დამალულია.

## თვისებები

| სახელი | ნაგულისხმევი | რა არის |
|---|---|---|
| `menu` | `None` | ნაჩვენები `SubMenu`; კონსტრუქტორის პირველი არგუმენტი. |
| `current` | `-1` | არჩეული ჩანაწერი, ინდექსი `entries()`-ში; -1, თუ არცერთი. |
| `title` | `""` | ზედა ჩარჩოში ცენტრირებული წარწერა; ყუთი მის დასატევად ფართოვდება. |
| `footer` | `""` | ქვედა ჩარჩოში ცენტრირებული წარწერა. |
| `behind` | `None` | ვიჯეტი, რომლის თვალსაზრისიც წყვეტს, რომელი ჩანაწერებია ჩართული. |
| `shadow` | `True` | აგდებს Turbo Vision-ის ჩრდილს. |

ჩანაწერი ნაცრისფერია, როცა ის `disabled`-ია ან `behind`-იდან მის ბრძანებას ვერაფერი ასრულებს; ჩართულ გადამრთველ პუნქტს `√` ნიშანი აქვს. მისი ნაწილები სტილების ცხრილისთვის: `MenuBox::item` და `MenuBox::hotkey`, თითოეული `:selected`-ით და `:disabled`-ით.

## ღილაკები

არცერთი: ზოლი ან ამომხტარი მენიუ, რომელმაც ის გახსნა, ამოძრავებს `current`-ს და ირჩევს. `step(delta)`, `move(delta)` და `page(delta)` ის მეთოდებია, რომლებითაც ისინი მას ამოძრავებენ, გამყოფების გამოტოვებით.

## იხილეთ აგრეთვე

- [`MenuBox` ბიბლიოთეკის ცნობარში](../../../reference/navml/widgets/menu/menu_box/menu_box.md#menubox)
- [MenuBar](menu-bar.md), [PopupMenu](popup-menu.md), [ContextMenu](context-menu.md)
- [ფანჯრები და მენიუები](../10-windows-and-menus.md)
