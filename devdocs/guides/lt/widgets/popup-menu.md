<!-- source: 2dc25dfcc489 -->
# PopupMenu

Meniu langelis, atveriamas atskirai, bet kur, ir atsakantis pasirinktu įrašu: Turbo Vision `TMenuPopup` – tai, ką
DOS Navigator paleisdavo, kad virš skydelio pasiūlytų diskų raides. Jis veikia kaip dialogo langas: `execute()`
grąžina pasirinktą `MenuItem` arba None, jei paspausta Esc.

![Iškylantysis meniu pavadinimu „Go to“ su šalia atvertu pomeniu Recent](../../en/widgets/shots/popup-menu.svg)

Jo įrašams komandos nereikia: iškylantysis meniu atsako elementu, o iškvietėjas pagal jį veikia. Elementas, kuris
vis dėlto nurodo komandą, papilkinamas, kol niekas negali jos vykdyti.

## Žymėjime

Įrašai yra `SubMenu`, deklaruojamas kaip bet kuris meniu; iškylantysis meniu sukuriamas ir paleidžiamas iš Python:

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

## Python kalba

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

Paleiskite jį iš užduoties, kurią pradeda apdorojimo funkcija, niekada nelaukdami (await) jo pačioje apdorojimo
funkcijoje, ir nuskaitykite atsakymą:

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

## Savybės

Visos jos yra konstruktoriaus: `PopupMenu(menu, x, y, *, ...)`.

| Argumentas | Numatytoji reikšmė | Kas tai yra |
|---|---|---|
| `menu` | tuščias `SubMenu` | Įrašai. |
| `x`, `y` | `0`, `0` | Langelio viršutinis kairysis kampas ekrane; jei netelpa, perkeliamas atgal į ekraną. |
| `current` | `-1` | Įrašas, pažymimas atvėrus; -1 – pirmasis, kurį galima pažymėti. |
| `title`, `footer` | `""` | Antraštės langelio viršutiniame ir apatiniame rėmelyje. |
| `behind` | `None` | Valdiklis, kurio požiūriu sprendžiama, ar įrašo komanda įjungta. |
| `keys` | `()` | Klavišai, uždarantys langelį ties pažymėtu įrašu; `pressed` sako, kuris klavišas, `selected` – kur. |
| `buttons` | `("left",)` | Pelės mygtukai, kuriais pasirenkama; kontekstinis meniu prideda `"right"`. |
| `submenu` | `None` | `(index, current)`: pirmojo langelio pomeniu, atveriamas iš karto, ir jame pažymimas įrašas. |
| `hints` | `()` | Ką rodo klavišų juosta, kol jis atvertas, kaip poros `(label, caption)`. |
| `help_topic` | `""` | Ką rodo F1, kai pažymėtas įrašas nenurodo jokios temos. |

Jam užsidarius, `selected` yra pažymėto įrašo indeksas, o `pressed` – jį uždaręs klavišas iš `keys` arba None.
Už ekraną aukštesnis langelis apkerpamas iki ekrano aukščio ir slenka.

## Klavišai

| Klavišas | Ką jis daro |
|---|---|
| Up, Down, Home, End | Juda, praleisdamas skirtukus ir pereidamas ratu |
| PgUp, PgDn | Per langelio aukštį, kai jis slenka |
| Enter, pažymėta raidė | Pasirenka; pomeniu atsiveria šalia savo įrašo |
| Right, Left | Atveria pažymėtą pomeniu; uždaro viršutinį langelį |
| Esc | Uždaro viršutinį langelį; paskutinis atsako None |
| F1 | Pagalba: pažymėto įrašo `help_topic` |

Spustelėjimas pasirenka tai, ant ko mygtukas atleidžiamas; paspaudimas už visų langelių ribų uždaro iškylantįjį
meniu.

## Taip pat žr.

- [`PopupMenu` bibliotekos žinyne](../../../reference/navml/widgets/menu/popup_menu/popup_menu.md#popupmenu)
- [MenuBox](menu-box.md), [ContextMenu](context-menu.md), [MenuBar](menu-bar.md)
- [Langai ir meniu](../10-windows-and-menus.md)
