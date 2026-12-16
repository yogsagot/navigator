<!-- source: ff1567019586 -->
# ChoiceLine

Içine ýazylman, diňe saýlanyp doldurylýan setir: onuň teksti diňe üýtgemeýän sanawdan gelip biler, ony ýanyndaky `▐↓▌` düwmesi aşak açýar. Ol [InputLine](input-line.md) ýaly görünýär we fokusy hem onuň ýaly alýar, şonuň üçin ýalňyş ýazmak mümkin däl. Dialog penjireleriniň köpüsi ony ýazgyny we düwmäni goşýan [ChoiceField](choice-field.md) arkaly ulanýar.

!["root" saklaýan saýlaw setiri, sanawy açýan düwmesi bilen](../../en/widgets/shots/choice-line.svg)

## Belgilemede

Sanaw düwmä degişli: `choices` berlen we setir bilen baglanyşdyrylan `History`:

```nml
from navml.widgets.dialog.choice_line import ChoiceLine
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.history import History
from navml.widgets.dialog.label import Label

#: Give a file to another user.
OwnerDialog(Dialog):
    modal_width: 40
    modal_height: 8
    title: "Owner"

    Label:
        x: 2
        y: 2
        width: 8
        text: "~O~wner"
        link: owner

    ChoiceLine:
        id: owner
        x: 11
        y: 2
        width: 24

    History:
        x: 35
        y: 2
        width: 3
        height: 1
        link: owner
        choices: ["root", "daemon", "www-data", "nobody"]
```

## Python-da

<!-- shot: 46x10 -->
```python
from navml.widgets.dialog.choice_line import ChoiceLine
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.history import History
from navml.widgets.dialog.label import Label


def example() -> Dialog:
    dialog = Dialog(title="Owner", modal_width=40, modal_height=8)
    owner = ChoiceLine(parent=dialog, x=11, y=2, width=24, value="root")
    History(parent=dialog, x=35, y=2, width=3, height=1, link=owner,
            choices=["root", "daemon", "www-data", "nobody"])
    Label(parent=dialog, x=2, y=2, width=8, text="~O~wner", link=owner)
    return dialog
```

`owner.drop()` sanawy koddan açýar; `owner.value` saýlawdyr.

## Häsiýetler

`ChoiceLine` [InputLine](input-line.md)-yňkylara hiç hili häsiýet goşmaýar: `value` tekstdir, düwmäniň `choices`-larynyň biri ýa-da oňa başlangyç baha hökmünde berlen zat. Sanaw baglanyşykly `History`-niň `choices`-ydyr.

## Düwmeler

| Düwme | Näme edýär |
|---|---|
| Aşakdakylardan başga islendik düwme, Enter hem | Sanawy açýar; çap edilýän düwme onuň gözlegini hem başlaýar, şonuň üçin `ro` `root`-a düşýär |
| Tab, Shift+Tab, Esc, Alt+harp | Dialog penjiresine goýberilýär |
| Up, Down | Dialog penjiresine goýberilýär |

Basmak hem sanawy açýar; goýmak (paste) ret edilýär. Açylan sanawda Enter ýa-da iki gezek basmak ýazgyny alýar, Esc bolsa setiri öňki ýagdaýynda galdyrýar.

## Şeýle hem serediň

- [`ChoiceLine` kitaphana salgylanmasynda](../../../reference/navml/widgets/dialog/choice_line/choice_line.md#choiceline)
- [ChoiceField](choice-field.md), [HistoryList](history-list.md), [DropDown](drop-down.md)
- [Dialog penjireleri we dolandyryş elementleri](../09-dialogs-and-controls.md)
