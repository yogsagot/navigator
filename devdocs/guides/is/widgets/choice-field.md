<!-- source: 5cc31465d886 -->
# ChoiceField

Yfirskrift, [ChoiceLine](choice-line.md) og hnappurinn `▐↓▌` sem fellir niður valkosti hennar, í einni línu:
[Field](field.md) þar sem gildið getur aðeins verið eitt úr föstum lista. Eingöngu ívaf, `HorizontalLayout` úr
þremur hlutum.

![Tveir valreitir í svarglugga, eigandinn „root“ og hópurinn „staff“](../../en/widgets/shots/choice-field.svg)

## Í ívafi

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

## Í Python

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

`value` og `choices` eru samnefni (alias) gilda línunnar og hnappsins, svo að kallandi þarf aldrei að seilast inn:
`dialog.owner.value`. Samnefni nær markmiði sínu aðeins eftir að reiturinn hefur smíðað börn sín, svo stilltu þau
eftir að hann er smíðaður, ekki sem lykilorðsrök smiðsins.

## Eiginleikar

| Eiginleiki | Sjálfgefið | Hvað hann er |
|---|---|---|
| `label_text` | `""` | Yfirskriftin, með einum `~A~`-staf sem setur fókus á línuna. |
| `label_width` | `12` | Dálkarnir sem yfirskriftin tekur á undan línunni. |
| `value` | `""` | Textinn í línunni: einn af `choices`, eða það sem hún var frumstillt með. |
| `choices` | `[]` | Það sem hnappurinn fellir niður. |
| `key` | `""` | Það sem reiturinn breytir, eftir nafni, fyrir síðu sem frumstillir reiti sína og safnar þeim saman. |

Hann er ein lína á hæð; skrifaðu ekki `height: 1` undir hann. Börnin eru `caption`, `entry` og `history`.

## Lyklar

Eins og hjá [ChoiceLine](choice-line.md): allir lyklar nema Tab, Shift+Tab, Esc, Up, Down og Alt+stafur fella
listann niður, og prentanlegur lykill leitar í honum. Alt og stafur yfirskriftarinnar setja lyklaborðið í línuna.

## Sjá einnig

- [`ChoiceField` í uppflettiriti forritasafns](../../../reference/navml/widgets/dialog/choice_field/choice_field.md#choicefield)
- [ChoiceLine](choice-line.md), [Field](field.md), [DropDown](drop-down.md)
- [Svargluggar og stýringar](../09-dialogs-and-controls.md)
