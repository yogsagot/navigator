<!-- source: c47ab470ac06 -->
# DockLayout

Lapset telakoituina reunoja vasten, ja keskelle jäävä tila täytettynä. Kukin lapsi kertoo paikkansa
`dock`-tyylivihjeellään ja paksuutensa `basis`-vihjeellään. Se ei itse piirrä mitään; tässä se pitää sisällään
kaksi luetteloa ja kaksi tekstiriviä valintaikkunassa.

![Valintaikkuna, jossa on rivi telakoituna ylös, toinen alas, luettelo vasemmalla ja luettelo, joka täyttää loput](../../en/widgets/shots/dock-layout.svg)

## Merkintäkielellä

Vihjeet kirjoitetaan lapsen `style:`-lohkoon. Reunoille telakoidut lapset leikkaavat kaistaleensa jäljellä olevasta
tilasta siinä järjestyksessä, jossa ne tulevat, joten ensimmäinen `top` on ylimpänä ja sen jälkeen tuleva `left`
alkaa sen alapuolelta.

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.list_viewer import ListViewer
from navml.widgets.dialog.static_text import StaticText
from navml.widgets.layout.dock_layout import DockLayout

#: A browser: folders on the left, their files filling the rest.
BrowseDialog(Dialog):
    modal_width: 50
    modal_height: 15
    title: "Browse"
    buttons: "ok"

    DockLayout:
        x: 2
        y: 2
        width: 46
        height: 8

        StaticText:
            text: "/home/user"
            style:
                dock: top
                basis: 1

        StaticText:
            text: "3 folders, 4 files"
            style:
                dock: bottom
                basis: 1

        ListViewer:
            id: folders
            items: ["bin", "docs", "src"]
            style:
                dock: left
                basis: 14

        ListViewer:
            id: files
            items: ["LICENSE", "Makefile", "README.md", "setup.cfg"]
```

## Pythonilla

Samat vihjeet annetaan `merge_style`-metodilla, joko mappauksena tai määrittelymerkkijonona:

<!-- shot: 56x17 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.list_viewer import ListViewer
from navml.widgets.dialog.static_text import StaticText
from navml.widgets.layout.dock_layout import DockLayout


def example() -> Dialog:
    dialog = Dialog(title="Browse", buttons="ok", modal_width=50, modal_height=15)
    dock = DockLayout(parent=dialog, x=2, y=2, width=46, height=8)
    path = StaticText(parent=dock, text="/home/user")
    path.merge_style({"dock": "top", "basis": 1})
    count = StaticText(parent=dock, text="3 folders, 4 files")
    count.merge_style("dock: bottom; basis: 1")
    folders = ListViewer(parent=dock, items=["bin", "docs", "src"])
    folders.merge_style({"dock": "left", "basis": 14})
    ListViewer(parent=dock, items=["LICENSE", "Makefile", "README.md", "setup.cfg"])  # fills the rest
    return dialog
```

## Vihjeet, luettuina kustakin lapsesta

| Vihje | Oletus | Mikä se on |
|---|---|---|
| `dock` | `fill` | `top`, `bottom`, `left`, `right`, `fill` tai `none`. |
| `basis` | `0` | Lapsen paksuus reunaansa vasten: rivejä, kun `top` ja `bottom`, sarakkeita, kun `left` ja `right`. |

- Jokainen `fill`-lapsi saa **saman** jäljelle jääneen suorakulmion, joten useampi niistä on kerroksia, myöhempi
  piirrettynä aiemman päälle; ne sijoitetaan kaikkien reunojen jälkeen, missä kohtaa lapsia ne tulevatkin.
- `none` jättää lapsen geometrian ennalleen: johonkin, joka leijuu muiden päällä.
- Piilotettu lapsi ei saa kaistaletta, ja muut ottavat sen tilan.

Asettelulla ei ole omia ominaisuuksia.

## Katso myös

- [`DockLayout` kirjastoviitteessä](../../../reference/navml/widgets/layout/dock_layout/dock_layout.md#docklayout)
- [StackLayout](stack-layout.md), [HorizontalLayout](horizontal-layout.md), [VerticalLayout](vertical-layout.md),
  [GridLayout](grid-layout.md)
- [Valintaikkunat ja ohjausobjektit](../09-dialogs-and-controls.md#asettelut)
