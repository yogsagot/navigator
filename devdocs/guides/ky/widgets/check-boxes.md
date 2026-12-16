<!-- source: ab11515117ab -->
# CheckBoxes

Бири-биринен көз карандысыз күйгүзүлүп-өчүрүлүүчү желекчелердин тилкеси: Turbo Vision'дун `TCheckBoxes`'у. Анын `value`'су
бир сан, ар бир пунктка бир бит, ошондуктан биринчиси жана акыркысы белгиленген үч желекче `0b101` деп окулат.
[RadioButtons](radio-buttons.md) сыяктуу эле, [Cluster](cluster.md).

![Диалогдогу үч желекче: биринчиси жана акыркысы белгиленген, ортоңкусу аралаш](../../en/widgets/shots/check-boxes.svg)

## Белгилөөдө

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

Белгилерди Python'дон сан катары коюңуз: `dialog.options.value = 0b101`.

## Python'до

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

Аны бит боюнча же аталыш боюнча кайра окуңуз:

```python
from navml.widgets.dialog.check_boxes import CheckBoxes

options = CheckBoxes(items=["Copy ~a~ccess rights", "Follow ~l~inks"], value=0b01)
assert options.chosen(0) and not options.chosen(1)
assert options.checked == ("Copy access rights",)
```

`mixed` желекчени `[?]` деп көрсөтөт, ал күйгүзүлгөн да, өчүрүлгөн да эмес: бири-бирине дал келбеген бир нече нерсенин
үстүндөгү бир диалог. Мындай бит `value`'до өчүк. Басуу аны күйгүзөт; `tristate`'теги бит кайра `[?]` абалына кайтып
келе алат.

## Касиеттер

| Касиет | Демейки | Эмне |
|---|---|---|
| `items` | `[]` | Аталыштар, ар биринде милдеттүү эмес `~A~` тамгасы бар. |
| `value` | `0` | Белгиленген желекчелер, *i* пункту үчүн *i* бити. |
| `mixed` | `0` | `[?]` деп көрсөтүлгөн желекчелер. |
| `tristate` | `0` | Басуу кайра `[?]` абалына келтире ала турган желекчелер. |
| `sel` | `0` | Баскычтар турган пункт; аны жылдыруу эч нерсени белгилебейт. |
| `enable_mask` | `-1` | Өзгөртүүгө боло турган пункттар, ар бирине бир бит; тазаланган бит пунктту боз кылат. |
| `tooltips` | `[]` | Ар бир пункттун кеңеши, `items` менен катар. |
| `checked` | | Белгиленген аталыштар, `~` белгилерисиз (окуу үчүн гана). |

`height` батыра алгандан көп саптар кийинки мамычага өтөт. Белгилер тиркеменин `--marks`'ына (`[X]`,
`[■]`...) же `look` стиль касиетине ылайык болот.

## Баскычтар

| Баскыч | Эмне кылат |
|---|---|
| Up, Down, Home, End | Пункттардын ортосунда жылуу |
| Left, Right | Бир нече мамыча болгондо, кийинки мамыча |
| Space | Пунктту белгилөө же белгисин алуу |
| Alt+тамга, тамга | Аталышы ошол тамганы белгилеген пунктту белгилөө же белгисин алуу |

Чыкылдатуу көрсөткүчтүн астындагы пунктту белгилейт.

## Ошондой эле караңыз

- [`CheckBoxes` китепкананын маалымдамасында](../../../reference/navml/widgets/dialog/check_boxes/check_boxes.md#checkboxes)
- [RadioButtons](radio-buttons.md), [Cluster](cluster.md), [GroupBox](group-box.md)
- [Диалогдор жана башкаруу элементтери](../09-dialogs-and-controls.md)
