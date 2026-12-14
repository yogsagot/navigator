<!-- source: 89d12b181222 -->
# Vidjetlar vitrinasi

navkit va navml umumiy foydalanadigan har bir vidjet, har biriga bitta sahifa: uning koʻrinishi, uni `.nml` da
qanday eʼlon qilish, Python da qanday qurish, hamda uning xususiyatlari, hodisalari va tugmalari. Rasmlarni
`tools/widget_shots.py` har bir sahifaning oʻz Python misolidan Navigator ning standart mavzusida chizadi.

Bularning bir-biriga qanday mos kelishini bilish uchun avval
[Muloqot oynalari va boshqaruv elementlari](../09-dialogs-and-controls.md) va
[Python dan vidjetlar](../11-widgets-from-python.md) ni oʻqing.

## Matn va tugmalar

- [StaticText](static-text.md) -- hech qachon fokus olmaydigan matn, qatorlarga boʻlingan yoki boʻlinmagan
- [Label](label.md) -- belgilangan harfi boshqa boshqaruv elementiga fokus beradigan sarlavha
- [Button](button.md) -- bosiladigan tugma: buyruq yoki ishlov beriladigan bosish
- [ButtonRow](button-row.md) -- muloqot oynasining oʻz tugmalari, qatorda markazlashtirilgan

## Kiritish

- [InputLine](input-line.md) -- tahrirlanadigan bir qator matn
- [Field](field.md) -- bir qatorda sarlavha, kiritish satri va tarix tugmasi
- [MaskedLine](masked-line.md) -- faqat niqobi ruxsat bergan narsani qabul qiladigan satr
- [MaskedField](masked-field.md) -- sarlavhasi bilan niqobli satr
- [HexLine](hex-line.md) -- oʻn oltilik koʻrinishda teriladigan baytlar

## Tanlovlar

- [CheckBoxes](check-boxes.md) -- bir nechta yoqish/oʻchirish kaliti, bitlardan iborat bitta qiymat
- [RadioButtons](radio-buttons.md) -- bir nechtadan bitta tanlov
- [ChoiceLine](choice-line.md) -- bir nechtadan bitta tanlov, bir qatorda koʻrsatiladi
- [ChoiceField](choice-field.md) -- sarlavhasi bilan tanlov satri
- [DropDown](drop-down.md) -- satr ostida ochiladigan roʻyxat
- [ColorSelector](color-selector.md) -- oʻn oltita rangdan tanlanadigan matn va fon rangi

## Roʻyxatlar va daraxtlar

- [ListViewer](list-viewer.md) -- kursorli aylantiriladigan roʻyxat
- [TreeView](tree-view.md) -- shoxlarini ochadigan va yopadigan daraxt
- [HistoryList](history-list.md) -- avval terilgan qatorlar va ularning ortidagi `History`
- [FileList](file-list.md) -- fayl muloqot oynasi uchun jilddagi fayllar
- [FileDialog](file-dialog.md) -- faylni ochish yoki saqlash

## Sanalar va vaqtlar

- [DateField](date-field.md) -- qismlab teriladigan sana, taqvim tugmasi bilan
- [DateButton](date-button.md) -- taqvimni ochadigan tugma va undagi `Calendar`
- [TimeField](time-field.md) -- qismlab teriladigan vaqt, tanlash tugmasi bilan
- [TimeButton](time-button.md) -- vaqt tanlagichni ochadigan tugma

## Muloqot oynalari va guruhlash

- [Modal](modal.md) -- yopilguncha klaviaturani egallaydigan ramkali quti
- [Dialog](dialog.md) -- tugmalar qatori va javobi bor modal oyna
- [GroupBox](group-box.md) -- oʻzaro bogʻliq boshqaruv elementlari atrofidagi sarlavhali ramka
- [ScrollBar](scroll-bar.md) -- strelkalari va surgichi bor satr
- [TabView](tab-view.md) -- varaqlar ortidagi sahifalar va ulardan biri boʻlgan `TabPage`
- [TabStrip](tab-strip.md) -- alohida varaqlar qatori

## Joylashuvlar

- [HorizontalLayout](horizontal-layout.md) -- yonma-yon turgan bola vidjetlar
- [VerticalLayout](vertical-layout.md) -- biri ostida biri turgan bola vidjetlar
- [GridLayout](grid-layout.md) -- qatorlar va ustunlardagi bola vidjetlar
- [DockLayout](dock-layout.md) -- chetlarga biriktirilgan bola vidjetlar, biri qolgan joyni toʻldiradi
- [StackLayout](stack-layout.md) -- bir-birining ustidagi bola vidjetlar, biri koʻrsatiladi
- [Spacer](spacer.md) -- joylashuv choʻzadigan boʻsh joy

## Oynalar

- [Desktop](desktop.md) -- oynalar joylashadigan qatlam
- [Window](window.md) -- suriladigan, oʻlchami oʻzgaradigan va kattalashtiriladigan ramkali oyna
- [WindowList](window-list.md) -- ochiq oynalar roʻyxat koʻrinishida
- [WindowStrip](window-strip.md) -- ochiq oynalar varaqlar qatori koʻrinishida
- [WindowManagerDialog](window-manager-dialog.md) -- oynalarni sanab chiqadigan, almashtiradigan va yopadigan
  muloqot oynasi

## Menyular

- [MenuBar](menu-bar.md) -- `SubMenu`, `MenuItem` va `MenuLine` bilan menyular qatori
- [MenuBox](menu-box.md) -- menyu pastga ochadigan quti
- [PopupMenu](popup-menu.md) -- istalgan joyda koʻrsatiladigan va tanlangan band bilan javob beradigan menyu
- [ContextMenu](context-menu.md) -- oʻng tugma bilan bosganda chiqadigan menyu

## Javob signali va vaqt

- [ProgressBar](progress-bar.md) -- ishning qancha qismi bajarilgani
- [Spinner](spinner.md) -- davomiyligi nomaʼlum, davom etayotgan ish
- [Toast](toast.md) -- oʻz-oʻzidan yoʻqoladigan qisqa xabar
- [Timer](timer.md) -- belgilashda eʼlon qilinadigan, vaqti-vaqti bilan keladigan signal (tick)
- [OptionStrip](option-strip.md) -- ramka cheti boʻylab joylashgan kalitlar

## Oʻzingiznikini qurish

- [Control](control.md) -- muloqot oynasining klaviaturasi yetib boradigan har bir boshqaruv elementining asosi
- [Cluster](cluster.md) -- bayroqchalar va radio tugmalarning asosi
- [Widget](widget.md) -- navkit dagi ekrandagi hamma narsaning asosi
- [Tooltip](tooltip.md) -- vidjet ustida koʻrsatiladigan maslahat
