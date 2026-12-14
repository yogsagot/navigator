<!-- source: 89d12b181222 -->
# Vidinate näitus

Iga vidin, mida navkit ja navml jagavad, igaüks oma lehel: kuidas see välja näeb, kuidas see `.nml`-is kirjeldada,
kuidas see Pythonis ehitada ning selle omadused, sündmused ja klahvid. Pildid joonistab `tools/widget_shots.py` iga
lehe enda Pythoni näitest, Navigatori vaiketeemas.

Kuidas need kokku sobivad, lugege esmalt juhenditest [Dialoogiaknad ja juhtelemendid](../09-dialogs-and-controls.md) ja
[Vidinad Pythonist](../11-widgets-from-python.md).

## Tekst ja nupud

- [StaticText](static-text.md) -- tekst, mis kunagi fookust ei saa, murtud või murdmata
- [Label](label.md) -- pealdis, mille märgitud täht viib fookuse teisele juhtelemendile
- [Button](button.md) -- surunupp: käsk või käsitletav klõps
- [ButtonRow](button-row.md) -- dialoogiakna enda nupud, reas keskele paigutatud

## Sisestus

- [InputLine](input-line.md) -- üks rida muudetavat teksti
- [Field](field.md) -- pealdis, sisestusrida ja ajaloo nupp ühes reas
- [MaskedLine](masked-line.md) -- rida, mis võtab vastu ainult seda, mida selle mask lubab
- [MaskedField](masked-field.md) -- maskiga rida koos pealdisega
- [HexLine](hex-line.md) -- kuueteistkümnendsüsteemis sisestatud baidid

## Valikud

- [CheckBoxes](check-boxes.md) -- mitu sisse-välja lülitit, üks bittidest väärtus
- [RadioButtons](radio-buttons.md) -- üks valik mitmest
- [ChoiceLine](choice-line.md) -- üks valik mitmest, näidatud ühel real
- [ChoiceField](choice-field.md) -- valikurida koos pealdisega
- [DropDown](drop-down.md) -- loend, mis avaneb rea alla
- [ColorSelector](color-selector.md) -- esiplaani- ja taustavärv, valitud kuueteistkümne seast

## Loendid ja puud

- [ListViewer](list-viewer.md) -- keritav loend kursoriga
- [TreeView](tree-view.md) -- puu, mis avab ja sulgeb oma harusid
- [HistoryList](history-list.md) -- varem sisestatud read ja nende taga olev `History`
- [FileList](file-list.md) -- kataloogi failid failidialoogi jaoks
- [FileDialog](file-dialog.md) -- faili avamine või salvestamine

## Kuupäevad ja kellaajad

- [DateField](date-field.md) -- osade kaupa sisestatav kuupäev kalendrinupuga
- [DateButton](date-button.md) -- nupp, mis avab kalendri, ja selles olev `Calendar`
- [TimeField](time-field.md) -- osade kaupa sisestatav kellaaeg valijanupuga
- [TimeButton](time-button.md) -- nupp, mis avab kellaajavalija

## Dialoogiaknad ja rühmitamine

- [Modal](modal.md) -- raamitud aken, mis hoiab klaviatuuri endal, kuni see suletakse
- [Dialog](dialog.md) -- modaalne aken nuppude rea ja vastusega
- [GroupBox](group-box.md) -- pealdisega raam seotud juhtelementide ümber
- [ScrollBar](scroll-bar.md) -- riba noolte ja liuguriga
- [TabView](tab-view.md) -- kaartide taga olevad lehed ja `TabPage`, mis on üks neist
- [TabStrip](tab-strip.md) -- kaartide rida omaette

## Paigutused

- [HorizontalLayout](horizontal-layout.md) -- lapsed kõrvuti
- [VerticalLayout](vertical-layout.md) -- lapsed üksteise all
- [GridLayout](grid-layout.md) -- lapsed ridades ja veergudes
- [DockLayout](dock-layout.md) -- lapsed servade külge kinnitatud, üks täidab ülejäänu
- [StackLayout](stack-layout.md) -- lapsed üksteise peal, üks näidatud
- [Spacer](spacer.md) -- tühi ruum, mida paigutus venitab

## Aknad

- [Desktop](desktop.md) -- kiht, millel aknad elavad
- [Window](window.md) -- raamitud aken, mis liigub, muudab suurust ja suureneb
- [WindowList](window-list.md) -- avatud aknad loendina
- [WindowStrip](window-strip.md) -- avatud aknad kaartide reana
- [WindowManagerDialog](window-manager-dialog.md) -- dialoogiaken, mis loetleb, vahetab ja sulgeb aknaid

## Menüüd

- [MenuBar](menu-bar.md) -- menüüde rida koos `SubMenu`, `MenuItem` ja `MenuLine`-iga
- [MenuBox](menu-box.md) -- kast, mille menüü avab
- [PopupMenu](popup-menu.md) -- kuskil näidatav menüü, mis vastab valitud kirjega
- [ContextMenu](context-menu.md) -- paremklõpsu menüü

## Tagasiside ja aeg

- [ProgressBar](progress-bar.md) -- kui suur osa tööst on tehtud
- [Spinner](spinner.md) -- käimasolev töö teadmata pikkusega
- [Toast](toast.md) -- lühike teade, mis kaob ise
- [Timer](timer.md) -- tiksatus iga natukese aja tagant, märgistuses kirjeldatud
- [OptionStrip](option-strip.md) -- lülitid raami serval

## Oma vidina ehitamine

- [Control](control.md) -- iga juhtelemendi alus, milleni dialoogiakna klaviatuur ulatub
- [Cluster](cluster.md) -- märkeruutude ja raadionuppude alus
- [Widget](widget.md) -- navkiti alus kõigele ekraanil
- [Tooltip](tooltip.md) -- vihje, mis näidatakse vidina kohal
