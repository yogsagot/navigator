<!-- source: 2dc25dfcc489 -->
# PopupMenu

მენიუს ყუთი, რომელიც დამოუკიდებლად, ნებისმიერ ადგილას იხსნება და არჩეული ჩანაწერით პასუხობს: Turbo Vision-ის `TMenuPopup`, ის, რასაც DOS Navigator პანელზე დისკების ასოების შესათავაზებლად უშვებდა. ის ისე მუშაობს, როგორც დიალოგი: `execute()` აბრუნებს არჩეულ `MenuItem`-ს, ან None-ს Esc-ზე.

![ამომხტარი მენიუ სათაურით „Go to“, მის გვერდით გახსნილი ქვემენიუთი Recent](../../en/widgets/shots/popup-menu.svg)

მის ჩანაწერებს ბრძანება არ სჭირდებათ: ამომხტარი მენიუ პუნქტით პასუხობს, გამომძახებელი კი მის მიხედვით მოქმედებს. პუნქტი, რომელიც ბრძანებას მაინც ასახელებს, ნაცრისფერია, სანამ მას ვერაფერი ასრულებს.

## მარკირებაში

ჩანაწერები `SubMenu`-ია, რომელიც ნებისმიერი მენიუს მსგავსად ცხადდება; ამომხტარი მენიუ Python-იდან იქმნება და ეშვება:

```nml
from navml.widgets.menu.menu_item import MenuItem
from navml.widgets.menu.menu_line import MenuLine
from navml.widgets.menu.sub_menu import SubMenu

#: Where Go to can take a panel.
GoToMenu(SubMenu):
    text: "Go to"
    footer: "Ins add"
    MenuItem: text='~1~ /home/user'
    MenuItem: text='~2~ /etc'
    MenuItem: text='~3~ /var/log'
    MenuLine:
    SubMenu: text='~R~ecent'
        id: recent
        MenuItem: text='/srv/backup'
        MenuItem: text='/tmp'
```

## Python-ში

<!-- shot: 50x12 -->
```python
from navml.widgets.menu.popup_menu import PopupMenu
from navml.widgets.menu.sub_menu import SubMenu


def example() -> PopupMenu:
    menu = SubMenu()
    for key, path in enumerate(("/home/user", "/etc", "/var/log"), 1):
        menu.add_item(f"~{key}~ {path}")
    menu.add_line()
    recent = menu.add_submenu("~R~ecent")
    recent.add_item("/srv/backup")
    recent.add_item("/tmp")
    # The box's corner at 4, 1; Recent (entry 4) opened, its first entry selected.
    return PopupMenu(menu, 4, 1, title="Go to", submenu=(4, 0))
```

გაუშვით ის ამოცანიდან, რომელსაც დამმუშავებელი იწყებს, არასოდეს დამმუშავებლის შიგნით მოლოდინით (await), და წაიკითხეთ პასუხი:

```python
from navml.widgets.menu.popup_menu import PopupMenu


async def go_to(app, menu, panel) -> None:
    popup = PopupMenu(menu, 4, 1, title="Go to", keys=("insert",))
    chosen = await popup.execute(app)
    if popup.pressed == "insert":
        ...                                    # Ins closed it on popup.selected
    elif chosen is not None:
        panel.path = chosen.text.split(" ", 1)[-1]
```

## თვისებები

ყველა კონსტრუქტორისაა: `PopupMenu(menu, x, y, *, ...)`.

| არგუმენტი | ნაგულისხმევი | რა არის |
|---|---|---|
| `menu` | ცარიელი `SubMenu` | ჩანაწერები. |
| `x`, `y` | `0`, `0` | ყუთის ზედა მარცხენა კუთხე ეკრანზე; თუ ყუთი არ დაეტევა, უკან ეკრანზე გადაიწევს. |
| `current` | `-1` | გახსნისას არჩეული ჩანაწერი; -1 პირველისთვის, რომელიც შეიძლება არჩეული იყოს. |
| `title`, `footer` | `""` | წარწერები ყუთის ზედა და ქვედა ჩარჩოში. |
| `behind` | `None` | ვიჯეტი, რომლის თვალსაზრისიც წყვეტს, ჩართულია თუ არა ჩანაწერის ბრძანება. |
| `keys` | `()` | ღილაკები, რომლებიც ყუთს არჩეულ ჩანაწერზე ხურავენ; `pressed` ამბობს რომელმა, `selected` კი სად. |
| `buttons` | `("left",)` | მაუსის ღილაკები, რომლებიც ირჩევენ; კონტექსტური მენიუ ამატებს `"right"`-ს. |
| `submenu` | `None` | `(index, current)`: პირველი ყუთის ქვემენიუ, რომელიც მაშინვე გაიხსნება, და მისი ასარჩევი ჩანაწერი. |
| `hints` | `()` | რას ამბობს ღილაკების ზოლი, სანამ ის ღიაა, `(label, caption)` წყვილების სახით. |
| `help_topic` | `""` | რას აჩვენებს F1, როცა არჩეული ჩანაწერი თემას არ ასახელებს. |

დახურვის შემდეგ `selected` არის იმ ჩანაწერის ინდექსი, რომელიც არჩეული იყო, ხოლო `pressed` -- `keys`-ის ის ღილაკი, რომელმაც ის დახურა, ან None. ეკრანზე მაღალი ყუთი ეკრანის ზომამდე იჭრება და გადაიხვევა.

## ღილაკები

| ღილაკი | რას აკეთებს |
|---|---|
| Up, Down, Home, End | გადაადგილება, გამყოფების გამოტოვებითა და წრიულად |
| PgUp, PgDn | ყუთის სიმაღლით, როცა ის გადაიხვევა |
| Enter, მონიშნული ასო | არჩევა; ქვემენიუ თავისი ჩანაწერის გვერდით იხსნება |
| Right, Left | არჩეული ქვემენიუს გახსნა; ზედა ყუთის დახურვა |
| Esc | ზედა ყუთის დახურვა; უკანასკნელი None-ით პასუხობს |
| F1 | ცნობარი: არჩეული ჩანაწერის `help_topic` |

დაწკაპუნება ირჩევს იმას, რაზეც ღილაკი აეშვება; ყველა ყუთის გარეთ დაჭერა ამომხტარ მენიუს ხურავს.

## იხილეთ აგრეთვე

- [`PopupMenu` ბიბლიოთეკის ცნობარში](../../../reference/navml/widgets/menu/popup_menu/popup_menu.md#popupmenu)
- [MenuBox](menu-box.md), [ContextMenu](context-menu.md), [MenuBar](menu-bar.md)
- [ფანჯრები და მენიუები](../10-windows-and-menus.md)
