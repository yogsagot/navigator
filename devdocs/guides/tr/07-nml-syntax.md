<!-- source: a4f4642c6a46 -->
# `.nml` dili

Bir `.nml` belgesi tek bir widget sınıfı bildirir: özelliklerini, alt öğelerini ve bunların nasıl yerleştirildiğini,
ve olaylara verilen tek satırlık tepkileri. Derleme bunu Python'a dönüştürür (bkz. [Bileşenler](08-components.md)).
Sözdizimi Kivy'ninki gibi girintiye dayalıdır; model ise QML'inkidir: özellik değerleri güncel kalan ifadeler olan
bir widget ağacı.

## Eksiksiz bir belge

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

Yukarıdan aşağıya: Python içe aktarmaları, bir `#:` belge yorumu, sınıfı ve temelini adlandıran kök blok, bildirilmiş
bir özellik, temel sınıfın bildirdiği özellikleri ayarlayan üç satır, ardından her biri kendi bloğu olan üç alt öğe.

## Sözcüksel kurallar

- Bloklar boşluklarla yapılan girintiyle oluşturulur. Sekme karakteri bir hatadır.
- Sonunda `:` olan ve ondan sonra hiçbir şey bulunmayan bir satır bir blok açar.
- Mantıksal bir satır, Python'daki gibi, yalnızca bir parantez açıkken devam eder.
- `#` yalnızca ardından bir boşluk, satır sonu ya da `:` geldiğinde bir yorum başlatır; bu yüzden bir `style:`
  bloğundaki `#1e1e2e` bir renktir.
- Bir bildirimin, bir özellik satırının ya da bir alt öğenin hemen üstündeki `#:` satırları onun belgelemesidir.
  Üreteç bunları yazdığı Python koduna kopyalar.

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

## İçe aktarmalar ve kök blok

Bir belge türlerini sıradan Python `from ... import ...` satırlarıyla adlandırır; bunlar üretilmiş modüle olduğu gibi
kopyalanır. `import *` ve `from __future__` reddedilir.

Kök bloğun başlığı sınıfı adlandırır. `Name(Base):` içe aktarılmış bir sınıftan türer; yalın bir `Name:` ise
[`Widget`](../../reference/navkit/widget.md#widget)'tan türer.

```nml
from navml.widgets.window import Window

#: A window on the desktop.
NotesWindow(Window):
    title: "Notes"
```

- Kök blok `id` almaz: her ifadede o `root`'tur.
- Yalın `Banner:` yazın, asla `Banner(Widget):` değil; adı verilen bir temel sınıf içe aktarılmış olmalıdır.
- Bir alt öğenin türü argümansız oluşturulabilmelidir: bir alt öğe bloğu `Type(parent=self)` olarak derlenir.

## Alt öğeler ve kimlikler

Bir blok içinde büyük harfle başlayan bir başlık, bir alt widget'tır. Bir `id` onu kökün bir özniteliği yapar;
böylece belgedeki her ifadeden ve Python yarısından ona ulaşılabilir.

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

- Bir kimlik belgede benzersizdir ve kökün bir özelliğini gölgelememelidir (`name`, `Widget.name`'dir; bu yüzden
  reddedilir).
- Python'da alt öğe `prompt.query`'dir.

## Özellik satırları

`name: expression` bir özelliği ayarlar. Reaktif herhangi bir şeyi okuyan bir ifade bir **bağlama** olur: okuduğu
şey değiştiğinde yeniden değerlendirilir.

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

Bir ifadedeki adlar şu sırayla çözülür:

| Ad | Anlamı |
|---|---|
| `self` | satırın bulunduğu widget |
| `parent` | o widget'ın üst öğesi |
| `root` | belgenin bildirdiği bileşen |
| widget'ın kendi bir özelliği (`width`, `text`) | o özellik |
| bir `id` | kökün o alt öğesi |
| başka her şey | bir global ad: yerleşik bir ad ya da bir içe aktarma |

Yalın bir ad önce widget'ın kendi özelliği anlamına gelir: bir `Label` altında `text`, bir `id: text` bulunsa bile
etiketin yazısıdır. Alt öğeye ulaşmak için `root.text` yazın.

Reaktif hiçbir şey okumayan bir satır düz bir atamadır (`width: 11`). İçe aktarılmış bir modülü ya da nesneyi okuyan
bir satır (`SETTINGS.interface.clock`) bağlanır, çünkü o değişebilir.

## Bir kez ayarlamak: `name = expression`

`:` yerine `=`, ifadeyi widget oluşturulurken bir kez değerlendirir ve sonucu atar. Bunu, widget'ın daha sonra
kendisinin değiştirdiği bir özellik için kullanın (bir panelin yolu, bir pencerenin dikdörtgeni); bir bağlama bunu
yasaklardı.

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

Canlı bir bağlamanın üzerine değer atamak istisna fırlatır; bu yüzden bir özelliği dolaşan hiçbir şey onu
bağlamamalıdır.

## Bildirimler

Beş yönerge satırı kökün sınıfında bir şeyler bildirir. Hepsi kök bloğun satırlarıdır.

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

- `property` değerleri ifadelerdir; tür varsayılan değerden çıkarılır.
- `style_property` değerleri Python değil, stil sayfası değerleridir: `auto | none`, `0`, `true`.
- `alias` hedefleri `id.attribute` biçimindedir, bir düzey derinlikte. Bir takma ad üzerinden atanan bir bağlama,
  takma adı tanımlayan widget'a göre değerlendirilir.
- `class`, temel sınıfta zaten bulunan bir özniteliği adlandırmalıdır ve değeri yalnızca içe aktarmaları
  kullanabilir.
- `event Submitted` sınıfa bir `emits` girdisi ve bir işleyici adı, `on_submitted`, verir. Python yarısının yaydığı
  bir olay bunun yerine Python'da bildirilir, asla ikisinde birden değil.

## İşleyiciler

Bir widget üzerindeki `on_<event>: statement` tek satırlık bir işleyicidir. Tek argümanı `event`'tir; olayı her zaman
tüketir. `await` kullanılabilir.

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

- Bir satır yalnızca widget'ın sınıfının yaydığı bir olayı işleyebilir (`Button`, `ClickEvent` yayar; bu yüzden
  `on_click`).
- Tek bir deyimden uzun olan her şey, satırın çağırdığı, Python yarısındaki bir metottur.
- Bir işleyiciden bir iletişim kutusu başlatmak için onu `spawn`'a verin: `on_click: root.spawn(root.edit_link())`.
  Bir işleyici içinde bir iletişim kutusunu asla await etmeyin.

`id`'si olan her alt öğe, sınıfının yaydığı her olay için ayrıca bir `on_<id>_<event>` metodu alır. Üretilen metot
hiçbir şey yapmaz; onu Python yarısında geçersiz kılın:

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

O alt öğe üzerindeki açık bir `on_click:` satırı, `on_browse_click` yolunun yerini alır.

## Satır içi alt öğe biçimi

Bir alt öğenin başlığı özelliklerini anahtar sözcüklü argümanlar olarak taşıyabilir. Her biri temsil ettiği özellik
satırına dönüşür; bu yüzden sonuç blok biçimiyle aynıdır. Ardından yine bir gövde gelebilir.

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

Başlıkta izin verilmeyenler: `id=`, `on_*=` ve bloklar (`style`, `keys`, `anchors`, `when`). Kök bloğun satır içi
biçimi yoktur.

## `style:`

Herhangi bir widget üzerindeki bir `style:` bloğu, yalnızca o widget için ayarlanmış bir stil sayfası bildirimidir.
Derleme sırasında denetlenir; `$variables` program çalışırken çözülür. Bkz. [Stil sayfaları](06-stylesheets.md).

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

Yalnızca kökte: bileşenin tuş tablosu, tuş tanımından komuta.

```nml
from navml.commands import CloseWindow, ZoomWindow
from navml.widgets.window import Window

LogWindow(Window):
    keys:
        escape: CloseWindow
        f5: ZoomWindow
        ctrl+k z: ZoomWindow
```

`ctrl+k z` bir akordur: sırayla iki tuş. Bkz. [Olaylar, komutlar ve tuşlar](05-events-commands-keys.md).

## `commands:`

Yalnızca kökte: bu bileşenin işlediği komutlar, her biri tek bir deyim. Bir komutun altındaki `enabled:` ve
`checked:` satırları ne zaman çalışabileceğini ve bir menünün onu işaretleyip işaretlemeyeceğini söyler.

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

Her satır, komutun teslim edildiği metoda derlenir (`on_zoom_window`, `on_clear`). Birden fazla deyim gerektiren ya da
komutu geri çevirmesi gereken bir işleyici Python'da kalır.

## `anchors:`

Bir widget'ın nerede durduğu, kenarlar olarak söylenir. Derleme bunları `x`/`y`/`width`/`height` bağlamalarına
dönüştürür.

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

| Anahtar | Anlamı |
|---|---|
| `left`, `top` | üst öğenin başlangıç kenarından içe uzaklık |
| `right`, `bottom` | üst öğenin bitiş kenarından içe uzaklık; tek başına verildiğinde widget boyutunu korur |
| `after: id + gap`, `below: id + gap` | bir kardeşin bitiş kenarının o kadar ötesinde |
| `before: id + gap`, `above: id + gap` | bir kardeşin başlangıç kenarının o kadar berisinde |
| tek eksende bir başlangıç ve bir bitiş | ikisinin arasında uzanır |
| `fill: N` | dört içe uzaklığın hepsi |
| `center: horizontal`, `vertical`, `both` | üst öğede ortalanmış |

Çapalanmış bir kenar ayrıca bir özellik satırı olarak yazılamaz. Bir yerleşimin alt öğelerini yerleşim yerleştirir;
bunlar çapa almaz.

## `when` blokları

`when CONDITION:`, koşul sağlandığı sürece widget'ın kendi satırlarının yerini alan özellik satırlarını (ve en fazla
bir `anchors:` bloğunu) tutar. Yerini aldığı her satır onun dışında da yazılmalıdır.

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

Birden fazla `when` bloğu varsa: koşulu sağlanan ilki kazanır.

## Ayrılmış adlar

- `self`, `root`, `parent` ve `event` her ifadede bir anlam taşır; hiçbir kimlik, özellik ya da içe aktarma bu adları
  alamaz.
- `when` bir anahtar sözcüktür; hiçbir özellik ya da kimlik bu adı taşıyamaz.
- Üretecin kendisi için yazdığı her şey `_` ile başlar; bu yüzden başka her ad serbesttir.

## Başlıklar çevrilir

`text`, `title`, `label_text`, `items` ya da `prompt`'a verilen bir dize sabiti otomatik olarak çevrilir ve dil
değişikliğini izler. Diğer özelliklerin dizeleri (`key:`, `history_id:`) addır ve yazıldığı gibi kalır. Bkz.
[Çeviri ve sağdan sola metin](13-i18n.md).
