<!-- source: ab11515117ab -->
# CheckBoxes

Egymástól független, be- és kikapcsolható négyzetek oszlopa: a Turbo Vision `TCheckBoxes` osztálya. A `value`
egyetlen szám, elemenként egy bittel, így az a három négyzet, amelyből az első és az utolsó be van jelölve, `0b101`
értéket ad. Egy [Cluster](cluster.md), ahogy a [RadioButtons](radio-buttons.md) is.

![Három jelölőnégyzet egy párbeszédablakban, az első és az utolsó bejelölve, a középső vegyes állapotban](../../en/widgets/shots/check-boxes.svg)

## A jelölőnyelvben

```nml
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog

#: How to copy.
CopyOptions(Dialog):
    modal_width: 40
    modal_height: 10
    title: "Copy"

    CheckBoxes:
        id: options
        x: 2
        y: 2
        height: 3
        anchors:
            right: 2
        items: ["Copy ~a~ccess rights", "Follow ~l~inks", "~V~erify the copy"]
        tooltips: ["Keep the files' modes and owners", "", "Read each file back after writing it"]
```

A jelöléseket Pythonból, számként állítsa be: `dialog.options.value = 0b101`.

## Pythonban

<!-- shot: 46x12 -->
```python
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog


def example() -> Dialog:
    dialog = Dialog(title="Copy", modal_width=40, modal_height=10)
    CheckBoxes(parent=dialog, x=2, y=2, width=36, height=3,
               items=["Copy ~a~ccess rights", "Follow ~l~inks", "~V~erify the copy"],
               value=0b101, mixed=0b010)
    return dialog
```

Kiolvasni bitenként vagy felirat szerint lehet:

```python
from navml.widgets.dialog.check_boxes import CheckBoxes

options = CheckBoxes(items=["Copy ~a~ccess rights", "Follow ~l~inks"], value=0b01)
assert options.chosen(0) and not options.chosen(1)
assert options.checked == ("Copy access rights",)
```

A `mixed` egy négyzetet `[?]` alakban mutat, se be, se ki: egyetlen párbeszédablak több olyan dolog fölött, amelyek
nem egyeznek. Az ilyen bit a `value` értékben ki van kapcsolva. Egy lenyomás bekapcsolja; a `tristate` egy bitje
ismét visszatérhet `[?]` állapotba.

## Tulajdonságok

| Tulajdonság | Alapérték | Mi ez |
|---|---|---|
| `items` | `[]` | A feliratok, mindegyik egy opcionális `~A~` betűvel. |
| `value` | `0` | A bejelölt négyzetek, az *i*. elemhez az *i*. bit. |
| `mixed` | `0` | A `[?]` alakban mutatott négyzetek. |
| `tristate` | `0` | Azok a négyzetek, amelyeket egy lenyomás visszavihet `[?]` állapotba. |
| `sel` | `0` | Az elem, amelyen a billentyűzet áll; mozgatása semmit sem jelöl be. |
| `enable_mask` | `-1` | A módosítható elemek, elemenként egy bit; a törölt bit kiszürkíti az elemet. |
| `tooltips` | `[]` | Minden elem tippje, az `items` sorrendjében. |
| `checked` | | A bejelölt feliratok a `~` jelek nélkül (csak olvasható). |

A `height` által befogadottnál több sor egy újabb oszlopban folytatódik. A jelek az alkalmazás `--marks` kapcsolóját
követik (`[X]`, `[■]`...), vagy a `look` stílustulajdonságot.

## Billentyűk

| Billentyű | Mit csinál |
|---|---|
| Up, Down, Home, End | Mozgás az elemek között |
| Left, Right | A következő oszlop, ha több van |
| Space | Az elem bejelölése vagy a jelölés törlése |
| Alt+betű, betű | Annak az elemnek a bejelölése vagy a jelölés törlése, amelynek felirata ezt a betűt jelöli |

Egy kattintás a mutató alatti elemet jelöli be.

## Lásd még

- [`CheckBoxes` a könyvtári referenciában](../../../reference/navml/widgets/dialog/check_boxes/check_boxes.md#checkboxes)
- [RadioButtons](radio-buttons.md), [Cluster](cluster.md), [GroupBox](group-box.md)
- [Párbeszédablakok és vezérlőelemek](../09-dialogs-and-controls.md)
