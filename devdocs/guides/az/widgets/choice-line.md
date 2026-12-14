<!-- source: ff1567019586 -->
# ChoiceLine

İçinə yazılmayan, yalnız seçilən sətir: onun mətni ancaq sabit siyahıdan gələ bilər, bu siyahını yanındakı `▐↓▌`
düyməsi açır. Görünüşü və fokus alması [InputLine](input-line.md) kimidir, buna görə də yazı səhvi mümkün deyil.
Əksər dialoqlar onu başlığı və düyməni əlavə edən [ChoiceField](choice-field.md) vasitəsilə istifadə edir.

![İçində "root" olan seçim sətri və onun açma düyməsi](../../en/widgets/shots/choice-line.svg)

## Nişanlamada

Siyahı düyməyə məxsusdur: `choices` verilmiş və sətirlə əlaqələndirilmiş `History`:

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

`owner.drop()` siyahını koddan açır; `owner.value` seçimdir.

## Xassələr

`ChoiceLine` [InputLine](input-line.md)-ın xassələrinə heç bir xassə əlavə etmir: `value` mətndir, düymənin
`choices`-indən biri və ya ona başlanğıcda verilmiş qiymət. Siyahı əlaqələndirilmiş `History`-nin `choices`-idir.

## Düymələr

| Düymə | Nə edir |
|---|---|
| Aşağıdakılardan başqa istənilən düymə, Enter də daxil olmaqla | Siyahını açır; çap olunan düymə həm də onda axtarışa başlayır, belə ki, `ro` `root`-a düşür |
| Tab, Shift+Tab, Esc, Alt+letter | Dialoqa ötürülür |
| Up, Down | Dialoqa ötürülür |

Klik də siyahını açır; yapışdırma rədd edilir. Açılmış siyahıda Enter və ya cüt klik elementi götürür, Esc isə sətri
olduğu kimi saxlayır.

## Həmçinin baxın

- [`ChoiceLine` kitabxana arayışında](../../../reference/navml/widgets/dialog/choice_line/choice_line.md#choiceline)
- [ChoiceField](choice-field.md), [HistoryList](history-list.md), [DropDown](drop-down.md)
- [Dialoqlar və idarəetmə elementləri](../09-dialogs-and-controls.md)
