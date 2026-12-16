<!-- source: 89d12b181222 -->
# Widjetler sergisi

navkit we navml-yň umumy ulanýan her widjeti, her biri üçin bir sahypa: onuň nähili görünýändigi, ony `.nml`-de nädip yglan etmeli, Python-da nädip gurmaly, şeýle hem onuň häsiýetleri, wakalary we düwmeleri. Suratlar her sahypanyň öz Python mysalyndan, Navigator-yň adaty temasynda, `tools/widget_shots.py` arkaly çyzylýar.

Olaryň biri-biri bilen nähili utgaşýandygyny bilmek üçin ilki [Dialog penjireleri we dolandyryş elementleri](../09-dialogs-and-controls.md) we [Python-dan widjetler](../11-widgets-from-python.md) gollanmalaryny okaň.

## Tekst we düwmeler

- [StaticText](static-text.md) -- hiç haçan fokus almaýan tekst, setirden setire geçirilýän ýa-da geçirilmeýän
- [Label](label.md) -- bellenen harpy başga bir dolandyryş elementine fokus berýän ýazgy
- [Button](button.md) -- basylýan düwme: buýruk ýa-da işlenmeli basyş
- [ButtonRow](button-row.md) -- dialog penjiresiniň öz düwmeleri, bir hatarda ortada

## Girizme

- [InputLine](input-line.md) -- redaktirlenýän bir setir tekst
- [Field](field.md) -- bir hatarda ýazgy, girizme setiri we taryh düwmesi
- [MaskedLine](masked-line.md) -- diňe maskasynyň rugsat berýänini kabul edýän setir
- [MaskedField](masked-field.md) -- ýazgysy bilen maskaly setir
- [HexLine](hex-line.md) -- on altylyk görnüşde ýazylýan baýtlar

## Saýlawlar

- [CheckBoxes](check-boxes.md) -- birnäçe açyk/ýapyk geçirijisi, bitlerden ybarat bir baha
- [RadioButtons](radio-buttons.md) -- birnäçesinden bir saýlaw
- [ChoiceLine](choice-line.md) -- bir setirde görkezilýän, birnäçesinden bir saýlaw
- [ChoiceField](choice-field.md) -- ýazgysy bilen saýlaw setiri
- [DropDown](drop-down.md) -- setiriň aşagynda açylýan sanaw
- [ColorSelector](color-selector.md) -- on alty reňkden saýlanan tekst we fon reňki

## Sanawlar we agaçlar

- [ListViewer](list-viewer.md) -- kursorly, aýlanýan sanaw
- [TreeView](tree-view.md) -- şahalaryny açýan we ýapýan agaç
- [HistoryList](history-list.md) -- öň ýazylan setirler we olaryň aňyrsyndaky `History`
- [FileList](file-list.md) -- faýl dialog penjiresi üçin bukjanyň faýllary
- [FileDialog](file-dialog.md) -- faýly açmak ýa-da ýazmak

## Seneler we wagtlar

- [DateField](date-field.md) -- bölekleýin ýazylýan sene, senenama düwmesi bilen
- [DateButton](date-button.md) -- senenamany aşak açýan düwme we onuň içindäki `Calendar`
- [TimeField](time-field.md) -- bölekleýin ýazylýan wagt, saýlaýjy düwmesi bilen
- [TimeButton](time-button.md) -- wagt saýlaýjysyny aşak açýan düwme

## Dialog penjireleri we toparlamak

- [Modal](modal.md) -- ýapylýança klawiaturany özünde saklaýan çarçuwaly penjire
- [Dialog](dialog.md) -- düwmeler hatary we jogaby bolan modal
- [GroupBox](group-box.md) -- özara baglanyşykly dolandyryş elementleriniň daşyndaky ýazgyly çarçuwa
- [ScrollBar](scroll-bar.md) -- oklary we süýrgüji bolan zolak
- [TabView](tab-view.md) -- bölümleriň aňyrsyndaky sahypalar we olaryň birini aňladýan `TabPage`
- [TabStrip](tab-strip.md) -- özbaşdak bölümler hatary

## Ýerleşişler

- [HorizontalLayout](horizontal-layout.md) -- ýanaşyk duran çagalar
- [VerticalLayout](vertical-layout.md) -- biri-biriniň aşagynda duran çagalar
- [GridLayout](grid-layout.md) -- setirlerde we sütünlerde duran çagalar
- [DockLayout](dock-layout.md) -- gyralara berkidilen çagalar, biri galan ýeri doldurýar
- [StackLayout](stack-layout.md) -- biri-biriniň üstünde duran çagalar, biri görkezilýär
- [Spacer](spacer.md) -- ýerleşişiň uzaldýan boş ýeri

## Penjireler

- [Desktop](desktop.md) -- penjireleriň ýaşaýan gatlagy
- [Window](window.md) -- süýşýän, ölçegi üýtgeýän we ulalýan çarçuwaly penjire
- [WindowList](window-list.md) -- açyk penjireler sanaw görnüşinde
- [WindowStrip](window-strip.md) -- açyk penjireler bölümler hatary görnüşinde
- [WindowManagerDialog](window-manager-dialog.md) -- penjireleri sanawlaýan, çalyşýan we ýapýan dialog penjiresi

## Menýular

- [MenuBar](menu-bar.md) -- `SubMenu`, `MenuItem` we `MenuLine` bilen menýular hatary
- [MenuBox](menu-box.md) -- menýunyň aşak açýan gutusy
- [PopupMenu](popup-menu.md) -- islendik ýerde görkezilýän we saýlanan elementi jogap berýän menýu
- [ContextMenu](context-menu.md) -- sag basyş menýusy

## Jogap habarlary we wagt

- [ProgressBar](progress-bar.md) -- işiň näçesiniň edilendigi
- [Spinner](spinner.md) -- dowamlylygy belli däl, dowam edýän iş
- [Toast](toast.md) -- öz-özünden ýitýän gysga habar
- [Timer](timer.md) -- belgilemede yglan edilen, wagtal-wagtal gaýtalanýan urgy
- [OptionStrip](option-strip.md) -- çarçuwanyň gyrasyndaky geçirijiler

## Öz widjetiňizi gurmak

- [Control](control.md) -- dialog penjiresiniň klawiaturasy ýetýän her dolandyryş elementiniň esasy
- [Cluster](cluster.md) -- belgi gutularynyň we radio düwmeleriň esasy
- [Widget](widget.md) -- ekrandaky ähli zadyň navkit-daky esasy
- [Tooltip](tooltip.md) -- widjetiň üstünde görkezilýän maslahat
