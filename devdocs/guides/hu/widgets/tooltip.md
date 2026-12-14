<!-- source: 9c2100ae9b4a -->
# Tooltip

A doboz, amelyben egy widget `tooltip` értéke megjelenik: a navkit a mutató mellé teszi ki, amikor az egér egy
olyan widgeten pihen, amelynek van tippje, és a következő bevitelnél eltünteti. A Shift+F11 annak a helynek a tippjét
mutatja, ahol a billentyűzet áll, olyan terminálhoz, amely nem jelzi a pihenő mutatót, és annak, aki nem nyúl az
egérhez. A szöveget Ön adja; a dobozt az alkalmazás készíti.

![Egy párbeszédablak, a második jelölőnégyzete fókuszban, alatta a tippje](../../en/widgets/shots/tooltip.svg)

## A jelölőnyelvben

A `tooltip` minden widget tulajdonsága, így egyetlen sor ott, ahol a widgetet deklarálják:

```nml
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog

#: Copy's options, each explained by a tooltip.
CopyOptions(Dialog):
    modal_width: 40
    modal_height: 9
    title: "Copy"
    buttons: "ok"

    CheckBoxes:
        x: 3
        y: 2
        width: 34
        height: 2
        items: ["~K~eep dates", "Copy ~a~ccess rights"]
        tooltips: ["The copy gets the original's times", "Owner, group and mode as the original's"]
        tooltip: "How the copies are made"
```

Egy csoport (cluster) elemenként egy tippet fogad (`tooltips`); az az elem, amelynek nincs, a csoport saját
`tooltip` értékét mutatja. A tipp nélküli widget azt mutatja, amit a legközelebbi, tippel rendelkező őse mond.

## Pythonban

<!-- shot: 60x11 -->
```python
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog


def example() -> Dialog:
    dialog = Dialog(title="Copy", buttons="ok", modal_width=40, modal_height=9)
    options = CheckBoxes(parent=dialog, x=3, y=2, width=34, height=2,
                         items=["~K~eep dates", "Copy ~a~ccess rights"])
    options.tooltips = ["The copy gets the original's times", "Owner, group and mode as the original's"]
    options.tooltip = "How the copies are made"
    return dialog
```

A kép a második jelölőnégyzeten lenyomott Shift+F11-et mutatja: az `app.show_focus_tooltip()` ugyanezt teszi
kódból. Egy több dolgot rajzoló widget hely szerint válaszol, a `tooltip_at(x, y)` felülírásával, és a
`tooltip_anchor()` segítségével mondja meg, hol áll köztük a billentyűzet:

```python
from navkit.widget import Widget


class Ruler(Widget):
    def tooltip_at(self, x: int, y: int) -> str:
        return f"Column {x + 1}"

    def tooltip_anchor(self) -> tuple[int, int]:
        return (0, 0)
```

## Billentyűk egy tippben

Egy egyszerű karakterlánc úgy jelenik meg, ahogy van, a tildékkel együtt, így egy elérési utat soha nem kell
escape-elni. Ha egy billentyűt a tipp `key` színével akar kiemelni, a szöveget a `with_keys` segítségével építse fel,
amely `Markup` értéket készít belőle:

```python
from navkit.tooltip import lines, plain, with_keys

text = with_keys("Close the window", "Ctrl-F4")
assert plain(text) == "Close the window (Ctrl-F4)"
both = lines(text, "Nothing to close")      # a line each
assert plain(both) == "Close the window (Ctrl-F4)\nNothing to close"
```

## Tulajdonságok

| Bármely widgeten | Mi ez |
|---|---|
| `tooltip` | Amit az egér rajta pihenve mutat; `""`, ha semmit. |
| `tooltip_passes` | Saját tipp híján hagyja-e válaszolni az őseit. Egy lista görgetősávján `False`. |
| `tooltip_at(x, y)` | A tipp egy pontban, a saját koordinátáiban: a `tooltip`, hacsak felül nem írják. |
| `tooltip_anchor()` | Hol áll benne a billentyűzet, a Shift+F11 számára: a beszúrási jel, különben a sarok. |

| Az alkalmazáson | Mi ez |
|---|---|
| `tooltip_delay` | Hány ezredmásodpercig pihenjen a mutató, mielőtt a doboz megjelenik. |
| `show_focus_tooltip()` | Azonnal megmutatja a billentyűzet helyének tippjét; `False`, ha nincs ilyen. |

Maga a `Tooltip` widget `text` (soronként egy `\n`) és `anchor`, a mutató cellája tulajdonsággal rendelkezik. Az
anchortól egy cellával lejjebb és jobbra helyezi el magát, vagy tőle balra, illetve fölötte, ahol a szélen túlnyúlna,
és a képernyőnél szélesebb sorokat tördeli. A `::key` része a `Markup` értékben megnevezett billentyűket színezi.

## Lásd még

- [`Tooltip` a könyvtári referenciában](../../../reference/navkit/tooltip.md#tooltip)
- [Toast](toast.md), egy doboz, amely magától eltűnik
- [Widget](widget.md), ahol a `tooltip` deklarálva van
