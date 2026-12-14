<!-- source: 5cc31465d886 -->
# ChoiceField

Bir sətirdə başlıq, [ChoiceLine](choice-line.md) və onun seçimlərini açan `▐↓▌` düyməsi: dəyəri yalnız sabit siyahıdakılardan biri ola bilən [Field](field.md). Yalnız nişanlamadır, üç elementdən ibarət `HorizontalLayout`.

![Dialoqda iki seçim sahəsi: sahibi "root" və qrupu "staff"](../../en/widgets/shots/choice-field.svg)

## Nişanlamada

```nml
from navml.widgets.dialog.choice_field import ChoiceField
from navml.widgets.dialog.dialog import Dialog

#: Give a file to another user and group.
OwnerDialog(Dialog):
    modal_width: 44
    modal_height: 10
    title: "Owner"

    ChoiceField:
        id: owner
        y: 2
        anchors:
            left: 2
            right: 2
        label_text: "~O~wner"
        label_width: 8
        choices: ["root", "daemon", "www-data", "nobody"]

    ChoiceField:
        id: group
        y: 4
        anchors:
            left: 2
            right: 2
        label_text: "~G~roup"
        label_width: 8
        choices: ["root", "staff", "users"]
```

## Python-da

<!-- shot: 50x12 -->
```python
from navml.widgets.dialog.choice_field import ChoiceField
from navml.widgets.dialog.dialog import Dialog


def example() -> Dialog:
    dialog = Dialog(title="Owner", modal_width=44, modal_height=10)
    owner = ChoiceField(parent=dialog, x=2, y=2, width=40, label_text="~O~wner", label_width=8)
    owner.choices = ["root", "daemon", "www-data", "nobody"]
    owner.value = "root"
    group = ChoiceField(parent=dialog, x=2, y=4, width=40, label_text="~G~roup", label_width=8)
    group.choices = ["root", "staff", "users"]
    group.value = "staff"
    return dialog
```

`value` və `choices` sətrin və düymənin xassələrinin ləqəbləridir (alias), ona görə çağıran heç vaxt içəri əl atmır: `dialog.owner.value`. Ləqəb hədəfinə yalnız sahə öz uşaq elementlərini qurduqdan sonra çatır, ona görə onları konstruktorun açar sözlü arqumentləri kimi deyil, sahəni yaratdıqdan sonra təyin edin.

## Xassələr

| Xassə | Standart | Nədir |
|---|---|---|
| `label_text` | `""` | Başlıq; içindəki bir `~A~` hərfi fokusu sətrə keçirir. |
| `label_width` | `12` | Başlığın sətirdən əvvəl tutduğu sütunlar. |
| `value` | `""` | Sətirdəki mətn: `choices`-dan biri və ya ilkin verilən qiymət. |
| `choices` | `[]` | Düymənin açdığı siyahı. |
| `key` | `""` | Sahələrini dolduran və toplayan səhifə üçün, nəyi redaktə etdiyinin adı. |

O, bir sətir hündürlüyündədir; altına `height: 1` yazmayın. Uşaq elementləri `caption`, `entry` və `history`-dir.

## Düymələr

[ChoiceLine](choice-line.md)-ınkı kimi: Tab, Shift+Tab, Esc, Up, Down və Alt+hərfdən başqa hər düymə siyahını açır, çap olunan düymə isə onda axtarır. Alt və başlığın hərfi klaviaturanı sətrə keçirir.

## Həmçinin baxın

- [`ChoiceField` kitabxana arayışında](../../../reference/navml/widgets/dialog/choice_field/choice_field.md#choicefield)
- [ChoiceLine](choice-line.md), [Field](field.md), [DropDown](drop-down.md)
- [Dialoqlar və idarəetmə elementləri](../09-dialogs-and-controls.md)
