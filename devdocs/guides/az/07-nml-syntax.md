<!-- source: a4f4642c6a46 -->
# `.nml` dili

`.nml` sənədi bir vidcet sinfini elan edir: onun xassələrini, uşaq vidcetlərini və onların necə yerləşdirildiyini, həmçinin hadisələrə birsətirlik reaksiyaları. Yığma (build) onu Python-a çevirir (bax: [Komponentlər](08-components.md)). Sintaksis Kivy-dəki kimi abzaslara əsaslanır; model isə QML-inkidir: xassə qiymətləri daim aktual qalan ifadələr olan vidcetlər ağacı.

## Tam sənəd

```nml
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.field import Field

#: Ask for a file's new name.
RenameDialog(Dialog):
    #: The name before the rename.
    property old_name: ""

    modal_width: 52
    modal_height: 10
    title: "Rename"

    Field:
        id: entry
        y: 2
        anchors:
            left: 2
            right: 14
        label_text: "~N~ew name"
        label_width: 10

    Button:
        id: browse
        y: 2
        width: 11
        height: 2
        anchors:
            right: 2
        text: "~B~rowse"

    CheckBoxes:
        id: options
        y: 4
        height: 1
        anchors:
            left: 2
            right: 2
        items: ["~K~eep the extension"]
        visible: "." in root.old_name
```

Yuxarıdan aşağı: Python idxalları, `#:` sənədləşdirmə şərhi, sinfi və onun baza sinfini adlandıran kök blok, elan olunmuş xassə, baza sinfin elan etdiyi xassələri təyin edən üç sətir, sonra isə hər biri ayrıca blok olan üç uşaq vidcet.

## Leksik qaydalar

- Bloklar boşluqlarla abzas vasitəsilə yaradılır. Tab simvolu xətadır.
- `:` ilə bitən və ondan sonra heç nə olmayan sətir blok açır.
- Məntiqi sətir, Python-da olduğu kimi, yalnız mötərizə açıq qaldıqca davam edir.
- `#` yalnız ondan sonra boşluq, sətrin sonu və ya `:` gəldikdə şərhə başlayır, buna görə `style:` blokundakı `#1e1e2e` rəngdir.
- Elanın, xassə sətrinin və ya uşaq vidcetin birbaşa üstündəki `#:` sətirləri onun sənədləşdirməsidir. Generator onları yazdığı Python koduna köçürür.

```nml
from navml.widgets.dialog.static_text import StaticText

Banner:
    # An ordinary comment: dropped.
    #: The text shown.  Kept: it documents the property.
    property message: ""

    StaticText:
        x: 1
        width: max(0, parent.width - 2)
        text: parent.message
        style:
            bg: #1e1e2e
```

## İdxallar və kök blok

Sənəd öz tiplərini adi Python `from ... import ...` sətirləri ilə adlandırır; bu sətirlər generasiya olunmuş modula olduğu kimi köçürülür. `import *` və `from __future__` rədd edilir.

Kök blokun başlığı sinfi adlandırır. `Name(Base):` idxal olunmuş sinifdən törəyir; sadəcə `Name:` isə [`Widget`](../../reference/navkit/widget.md#widget) sinfindən törəyir.

```nml
from navml.widgets.window import Window

#: A window on the desktop.
NotesWindow(Window):
    title: "Notes"
```

- Kök blok `id` qəbul etmir: hər ifadədə o `root`-dur.
- Sadəcə `Banner:` yazın, heç vaxt `Banner(Widget):` yox; adı çəkilən baza sinfi idxal olunmalıdır.
- Uşaq vidcetin tipi arqumentsiz yaradıla bilməlidir: uşaq blok `Type(parent=self)` şəklində kompilyasiya olunur.

## Uşaq vidcetlər və id-lər

Blok daxilində böyük hərflə başlayan başlıq uşaq vidcetdir. `id` onu kökün atributuna çevirir və sənəddəki hər ifadədən, həmçinin Python yarısından əlçatan edir.

```nml
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label

Prompt:
    Label:
        x: 0
        width: 8
        text: "~Q~uery"
        link: query

    InputLine:
        id: query
        x: 9
        width: max(0, parent.width - 9)
```

- id sənəddə unikaldır və kökün xassəsini kölgədə qoymamalıdır (`name` `Widget.name`-dir, buna görə rədd edilir).
- Python-da uşaq vidcet `prompt.query`-dir.

## Xassə sətirləri

`name: expression` xassəni təyin edir. Reaktiv bir şey oxuyan ifadə **bağlamaya** (binding) çevrilir: oxuduğu şey dəyişdikcə yenidən hesablanır.

```nml
from navml.widgets.dialog.static_text import StaticText

Status:
    property count: 0

    StaticText:
        id: line
        width: parent.width
        text: "Nothing" if root.count == 0 else str(root.count)
        visible: parent.height > 0
```

İfadədəki adlar bu ardıcıllıqla həll olunur:

| Ad | Mənası |
|---|---|
| `self` | sətrin aid olduğu vidcet |
| `parent` | həmin vidcetin valideyni |
| `root` | sənədin elan etdiyi komponent |
| vidcetin öz xassəsi (`width`, `text`) | həmin xassə |
| `id` | kökün həmin uşaq vidceti |
| qalan hər şey | qlobal ad: daxili funksiya (builtin) və ya idxal |

Sadə ad əvvəlcə vidcetin öz xassəsi deməkdir: `Label` altında `text`, hətta `id: text` olsa belə, nişanın yazısıdır. Uşaq vidcetə çatmaq üçün `root.text` yazın.

Reaktiv heç nə oxumayan sətir adi mənimsətmədir (`width: 11`). İdxal olunmuş modulu və ya obyekti oxuyan sətir (`SETTINGS.interface.clock`) bağlanır, çünki o dəyişə bilər.

## Bir dəfə təyin etmək: `name = expression`

`:` əvəzinə `=` ifadəni vidcet qurularkən bir dəfə hesablayır və nəticəni mənimsədir. Bunu vidcetin özünün sonradan dəyişdiyi xassə üçün istifadə edin (panelin yolu, pəncərənin düzbucaqlısı); bağlama buna icazə verməzdi.

```nml
from navml.widgets.window import Window

#: Opens at a fixed place; the user moves it afterwards.
ToolWindow(Window):
    x = 4
    y = 2
    width = 40
    height = 12
    title: "Tools"
```

Canlı bağlamanın üzərinə qiymət mənimsətmək istisna atır, buna görə xassəni dəyişərək gəzən heç nə onu bağlamamalıdır.

## Elanlar

Beş direktiv sətri kökün sinfində nəsə elan edir. Hamısı kök blokun sətirləridir.

```nml
from navml.widgets.dialog.input_line import InputLine

Search:
    #: A new reactive property, with its default.
    property case_sensitive: False

    #: A property a stylesheet sets: its default, then the other values allowed.
    style_property icons: auto | none

    #: Another name for a child's property, read and written through.
    alias query: entry.value

    #: Override a plain class attribute the base already has.
    class default_height: 1

    #: An event class this component emits, created in the generated module.
    event Submitted

    InputLine:
        id: entry
        width: parent.width
```

- `property` qiymətləri ifadələrdir; tip standart qiymətdən çıxarılır.
- `style_property` qiymətləri Python deyil, üslub cədvəli qiymətləridir: `auto | none`, `0`, `true`.
- `alias` hədəfləri bir səviyyə dərinlikdə `id.attribute` şəklindədir. Ləqəb (alias) vasitəsilə mənimsədilən bağlama ləqəbi təyin edən vidcetə nisbətən hesablanır.
- `class` baza sinfində artıq olan atributu adlandırmalıdır və onun qiyməti yalnız idxallardan istifadə edə bilər.
- `event Submitted` sinfə `emits` elementi və `on_submitted` emaledici adını verir. Python yarısının göndərdiyi hadisə isə Python-da elan olunur, heç vaxt hər ikisində yox.

## Emaledicilər

Vidcetdəki `on_<event>: statement` birsətirlik emaledicidir. Onun yeganə arqumenti `event`-dir; hadisəni həmişə emal edilmiş sayır. `await` icazəlidir.

```nml
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog

AskDialog(Dialog):
    buttons: "none"
    event Picked

    Button:
        id: pick
        x: 2
        y: 2
        width: 11
        height: 2
        text: "~P~ick"
        on_click: await root.emit(Picked())

    Button:
        id: later
        x: 15
        y: 2
        width: 11
        height: 2
        text: "~L~ater"
        on_click: root.close("later")
```

- Sətir yalnız vidcetin sinfinin göndərdiyi hadisəni emal edə bilər (`Button` `ClickEvent` göndərir, deməli `on_click`).
- Bir operatordan uzun olan hər şey Python yarısında metoddur və sətir onu çağırır.
- Emaledicidən dialoq açmaq üçün onu `spawn`-a ötürün: `on_click: root.spawn(root.edit_link())`. Heç vaxt emaledici daxilində dialoqu gözləməyin (await).

`id`-si olan hər uşaq vidcet həmçinin öz sinfinin göndərdiyi hər hadisə üçün `on_<id>_<event>` metodu alır. Generasiya olunmuş metod heç nə etmir; onu Python yarısında yenidən təyin edin:

```nml
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog

PathDialog(Dialog):
    Button:
        id: browse
        x: 2
        y: 2
        width: 11
        height: 2
        text: "~B~rowse"
```

```python
# path_dialog.py
from navkit.events import Event
from navml.widgets.dialog.dialog import Dialog


class PathDialog(Dialog):
    async def on_browse_click(self, event: Event) -> bool:
        self.spawn(self.browse())
        return True

    async def browse(self) -> None:
        ...
```

Həmin uşaq vidcetdəki açıq `on_click:` sətri `on_browse_click` marşrutunu əvəz edir.

## Uşaq vidcetin sətirdaxili forması

Uşaq vidcetin başlığı öz xassələrini açar söz arqumentləri kimi daşıya bilər. Hər biri əvəz etdiyi xassə sətrinə çevrilir, buna görə nəticə blok forması ilə eynidir. Ardınca yenə də gövdə gələ bilər.

```nml
from navml.commands import CloseWindow, ZoomWindow
from navml.widgets.menu.menu_item import MenuItem
from navml.widgets.menu.menu_line import MenuLine
from navml.widgets.menu.sub_menu import SubMenu
from navml.widgets.window import Window

ViewerWindow(Window):
    SubMenu: text='~V~iew', after='File'
        id: view_menu
        tooltip: "What the viewer shows"
        MenuItem: text='~Z~oom', command=ZoomWindow, key='Alt-Z'
        MenuLine:
        MenuItem: text='~C~lose', command=CloseWindow
            tooltip: "Close this window"
```

Başlıqda icazə verilmir: `id=`, `on_*=` və bloklar (`style`, `keys`, `anchors`, `when`). Kök blokun sətirdaxili forması yoxdur.

## `style:`

İstənilən vidcetdəki `style:` bloku yalnız həmin vidcet üçün üslub cədvəli bəyannamələri dəstidir. O, yığma zamanı yoxlanılır; `$variables` isə proqram işləyərkən həll olunur. Bax: [Üslub cədvəlləri](06-stylesheets.md).

```nml
from navml.widgets.dialog.static_text import StaticText

Footer:
    style:
        bg: $dialog-bg

    StaticText:
        width: parent.width
        text: "Ready"
        style:
            fg: yellow
            bold: true
```

## `keys:`

Yalnız kökdə: komponentin düymə cədvəli, düymə spesifikasiyasından əmrə.

```nml
from navml.commands import CloseWindow, ZoomWindow
from navml.widgets.window import Window

LogWindow(Window):
    keys:
        escape: CloseWindow
        f5: ZoomWindow
        ctrl+k z: ZoomWindow
```

`ctrl+k z` akkorddur: növbə ilə iki düymə. Bax: [Hadisələr, əmrlər və düymələr](05-events-commands-keys.md).

## `commands:`

Yalnız kökdə: bu komponentin emal etdiyi əmrlər, hər biri bir operatorla. Əmrin altındakı `enabled:` və `checked:` sətirləri onun nə vaxt icra oluna biləcəyini və menyunun onu işarələyib-işarələmədiyini deyir.

```nml
from navml.commands import ZoomWindow
from navml.widgets.dialog.commands import Clear
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.window import Window

EditorWindow(Window):
    commands:
        ZoomWindow: root.toggle_zoom()
            checked: root.zoomed
        Clear: root.entry.value = ""
            enabled: root.entry.value != ""

    InputLine:
        id: entry
        x: 1
        y: 1
        width: max(0, parent.width - 2)
```

Hər sətir əmrin çatdırıldığı metoda kompilyasiya olunur (`on_zoom_window`, `on_clear`). Bir operatordan çoxuna ehtiyacı olan və ya əmri rədd etməli olan emaledici Python-da qalır.

## `anchors:`

Vidcetin harada yerləşdiyi, kənarlarla ifadə olunur. Yığma onları `x`/`y`/`width`/`height` bağlamalarına çevirir.

```nml
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.list_viewer import ListViewer
from navml.widgets.dialog.static_text import StaticText

Picker:
    StaticText:
        id: heading
        anchors:
            left: 1
            right: 1
            top: 0
        text: "Pick one"

    ListViewer:
        id: list
        anchors:
            left: 1
            right: 1
            below: heading + 1
            bottom: 3

    Button:
        id: ok
        width: 11
        height: 2
        anchors:
            center: horizontal
            bottom: 0
        text: "O~K~"
```

| Açar | Mənası |
|---|---|
| `left`, `top` | valideynin başlanğıc kənarından içəri məsafə |
| `right`, `bottom` | valideynin son kənarından içəri məsafə; tək olduqda vidcet öz ölçüsünü saxlayır |
| `after: id + gap`, `below: id + gap` | qonşu vidcetin son kənarından o qədər o tərəfə |
| `before: id + gap`, `above: id + gap` | qonşu vidcetin başlanğıc kənarına o qədər çatmadan |
| bir oxda başlanğıc və son | onların arasında uzanır |
| `fill: N` | dörd məsafənin hamısı |
| `center: horizontal`, `vertical`, `both` | valideynin mərkəzində |

Lövbərlənmiş tərəf həm də xassə sətri kimi yazıla bilməz. Yerləşmənin (layout) uşaq vidcetlərini yerləşmə özü yerləşdirir və onlar lövbər qəbul etmir.

## `when` blokları

`when CONDITION:` şərt ödəndikcə vidcetin öz sətirlərini əvəz edən xassə sətirlərini (və ən çoxu bir `anchors:` blokunu) saxlayır. Əvəz etdiyi hər sətir onun xaricində də yazılmalıdır.

```nml
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.radio_buttons import RadioButtons

Choice:
    Label:
        x: 2
        y: 1
        width: 14
        when parent.width < 60:
            y: 2
        text: "~M~ode"
        link: mode

    RadioButtons:
        id: mode
        x: 18
        y: 1
        width: max(0, parent.width - 20)
        height: 1
        when parent.width < 60:
            x: 2
            y: 3
            width: max(0, parent.width - 4)
            height: 2
        items: ["~F~ast", "~S~afe"]
```

Bir neçə `when` bloku olduqda şərti ödənən birincisi qalib gəlir.

## Rezerv olunmuş adlar

- `self`, `root`, `parent` və `event` hər ifadədə müəyyən məna daşıyır; heç bir id, xassə və ya idxal bu adları ala bilməz.
- `when` açar sözdür; heç bir xassə və ya id belə adlana bilməz.
- Generatorun özü üçün yazdığı hər şey `_` ilə başlayır, buna görə qalan bütün adlar sərbəstdir.

## Yazılar tərcümə olunur

`text`, `title`, `label_text`, `items` və ya `prompt` xassəsinə verilən sətir literalı avtomatik tərcümə olunur və dil dəyişikliyinə uyğunlaşır. Digər xassələrin sətirləri (`key:`, `history_id:`) addır və yazıldığı kimi qalır. Bax: [Tərcümə və sağdan sola mətn](13-i18n.md).
