<!-- source: 89d12b181222 -->
# Widget vitrini

navkit ile navml'in paylaştığı her widget, her biri bir sayfada: nasıl göründüğü, `.nml` içinde nasıl bildirildiği,
Python'da nasıl kurulduğu ve özellikleri, olayları ve tuşları. Resimler her sayfanın kendi Python örneğinden,
Navigator'ın varsayılan temasında, `tools/widget_shots.py` tarafından çizilir.

Bunların nasıl bir araya geldiği için önce [İletişim kutuları ve denetim öğeleri](../09-dialogs-and-controls.md) ile
[Python'dan widget'lar](../11-widgets-from-python.md) kılavuzlarını okuyun.

## Metin ve düğmeler

- [StaticText](static-text.md) -- hiç odak almayan, kaydırılan ya da kaydırılmayan metin
- [Label](label.md) -- işaretli harfi başka bir denetim öğesine odak veren başlık
- [Button](button.md) -- basmalı düğme: bir komut ya da işlenecek bir tıklama
- [ButtonRow](button-row.md) -- iletişim kutusunun kendi düğmeleri, bir satırda ortalanmış

## Giriş

- [InputLine](input-line.md) -- düzenlenebilir tek satır metin
- [Field](field.md) -- bir satırda başlık, giriş satırı ve geçmiş düğmesi
- [MaskedLine](masked-line.md) -- yalnızca maskesinin izin verdiğini alan satır
- [MaskedField](masked-field.md) -- başlığıyla birlikte maskeli satır
- [HexLine](hex-line.md) -- onaltılık olarak yazılan baytlar

## Seçimler

- [CheckBoxes](check-boxes.md) -- birkaç açık/kapalı anahtar, bitlerden oluşan tek değer
- [RadioButtons](radio-buttons.md) -- birkaç seçenekten biri
- [ChoiceLine](choice-line.md) -- tek satırda gösterilen, birkaç seçenekten biri
- [ChoiceField](choice-field.md) -- başlığıyla birlikte seçim satırı
- [DropDown](drop-down.md) -- bir satırın altına açılan liste
- [ColorSelector](color-selector.md) -- on altı renk arasından seçilen ön plan ve arka plan rengi

## Listeler ve ağaçlar

- [ListViewer](list-viewer.md) -- imleçli, kaydırılan liste
- [TreeView](tree-view.md) -- dallarını açıp kapatan ağaç
- [HistoryList](history-list.md) -- daha önce yazılan satırlar ve arkalarındaki `History`
- [FileList](file-list.md) -- bir dosya iletişim kutusu için bir dizinin dosyaları
- [FileDialog](file-dialog.md) -- dosya açmak ya da kaydetmek

## Tarihler ve saatler

- [DateField](date-field.md) -- parçaları halinde yazılan tarih, takvim düğmesiyle
- [DateButton](date-button.md) -- takvim açan düğme ve içindeki `Calendar`
- [TimeField](time-field.md) -- parçaları halinde yazılan saat, seçici düğmesiyle
- [TimeButton](time-button.md) -- saat seçici açan düğme

## İletişim kutuları ve gruplama

- [Modal](modal.md) -- kapanana kadar klavyeyi alan çerçeveli kutu
- [Dialog](dialog.md) -- bir düğme satırı ve bir yanıtı olan kipli (modal) kutu
- [GroupBox](group-box.md) -- ilişkili denetim öğelerinin çevresinde başlıklı çerçeve
- [ScrollBar](scroll-bar.md) -- okları ve kaydırma tutamacı olan çubuk
- [TabView](tab-view.md) -- sekmelerin arkasındaki sayfalar ve bunlardan biri olan `TabPage`
- [TabStrip](tab-strip.md) -- tek başına bir sekme satırı

## Yerleşimler

- [HorizontalLayout](horizontal-layout.md) -- yan yana alt öğeler
- [VerticalLayout](vertical-layout.md) -- alt alta alt öğeler
- [GridLayout](grid-layout.md) -- satırlar ve sütunlar halinde alt öğeler
- [DockLayout](dock-layout.md) -- kenarlara yerleştirilmiş alt öğeler, biri kalanı dolduruyor
- [StackLayout](stack-layout.md) -- üst üste alt öğeler, biri gösteriliyor
- [Spacer](spacer.md) -- bir yerleşimin esnettiği boş alan

## Pencereler

- [Desktop](desktop.md) -- pencerelerin üzerinde durduğu katman
- [Window](window.md) -- taşınan, yeniden boyutlanan ve büyütülen çerçeveli pencere
- [WindowList](window-list.md) -- liste olarak açık pencereler
- [WindowStrip](window-strip.md) -- bir sekme satırı olarak açık pencereler
- [WindowManagerDialog](window-manager-dialog.md) -- pencereleri listeleyen, aralarında geçiş yapan ve kapatan iletişim kutusu

## Menüler

- [MenuBar](menu-bar.md) -- `SubMenu`, `MenuItem` ve `MenuLine` ile menüler satırı
- [MenuBox](menu-box.md) -- bir menünün açtığı kutu
- [PopupMenu](popup-menu.md) -- herhangi bir yerde gösterilen ve seçilen öğeyi yanıt olarak veren menü
- [ContextMenu](context-menu.md) -- sağ tıklama menüsü

## Geri bildirim ve zaman

- [ProgressBar](progress-bar.md) -- bir işin ne kadarının bittiği
- [Spinner](spinner.md) -- uzunluğu bilinmeyen, süren bir iş
- [Toast](toast.md) -- kendiliğinden kaybolan kısa bir ileti
- [Timer](timer.md) -- işaretleme dilinde bildirilen, belirli aralıklarla bir tik
- [OptionStrip](option-strip.md) -- bir çerçevenin kenarı boyunca anahtarlar

## Kendinizinkini yazmak

- [Control](control.md) -- iletişim kutusunun klavyesinin ulaştığı her denetim öğesinin temeli
- [Cluster](cluster.md) -- onay kutularının ve seçenek düğmelerinin temeli
- [Widget](widget.md) -- navkit'in ekrandaki her şeyin temeli olan sınıfı
- [Tooltip](tooltip.md) -- bir widget'ın üzerinde gösterilen ipucu
