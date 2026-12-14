<!-- source: 89d12b181222 -->
# Logrīku vitrīna

Katrs logrīks, kas kopīgs navkit un navml, katram sava lapa: kā tas izskatās, kā to deklarēt `.nml`, kā to
uzbūvēt Python kodā, un tā īpašības, notikumi un taustiņi. Attēlus no katras lapas paša Python piemēra Navigator
noklusējuma tēmā zīmē `tools/widget_shots.py`.

Vispirms izlasiet [Dialogi un vadīklas](../09-dialogs-and-controls.md) un [Logrīki no Python](../11-widgets-from-python.md),
lai saprastu, kā tie sader kopā.

## Teksts un pogas

- [StaticText](static-text.md) -- teksts, kas nekad nesaņem fokusu, aplauzts vai ne
- [Label](label.md) -- paraksts, kura iezīmētais burts fokusē citu vadīklu
- [Button](button.md) -- spiežampoga: komanda vai klikšķis, ko apstrādāt
- [ButtonRow](button-row.md) -- dialoga paša pogas, centrētas rindā

## Ievade

- [InputLine](input-line.md) -- viena rediģējama teksta rinda
- [Field](field.md) -- paraksts, ievades rinda un vēstures poga vienā rindā
- [MaskedLine](masked-line.md) -- rinda, kas pieņem tikai to, ko atļauj tās maska
- [MaskedField](masked-field.md) -- maskēta rinda ar tās parakstu
- [HexLine](hex-line.md) -- baiti, rakstīti heksadecimāli

## Izvēles

- [CheckBoxes](check-boxes.md) -- vairāki ieslēgšanas/izslēgšanas slēdži, viena bitu vērtība
- [RadioButtons](radio-buttons.md) -- viena izvēle no vairākām
- [ChoiceLine](choice-line.md) -- viena izvēle no vairākām, parādīta vienā rindā
- [ChoiceField](choice-field.md) -- izvēles rinda ar tās parakstu
- [DropDown](drop-down.md) -- saraksts, kas nolaižas zem rindas
- [ColorSelector](color-selector.md) -- priekšplāna un fona krāsa, izvēlēta no sešpadsmit

## Saraksti un koki

- [ListViewer](list-viewer.md) -- ritināms saraksts ar kursoru
- [TreeView](tree-view.md) -- koks, kas atver un aizver savus zarus
- [HistoryList](history-list.md) -- iepriekš ierakstītās rindas un `History` aiz tām
- [FileList](file-list.md) -- direktorijas faili, failu dialogam
- [FileDialog](file-dialog.md) -- faila atvēršana vai saglabāšana

## Datumi un laiki

- [DateField](date-field.md) -- datums, rakstīts pa daļām, ar kalendāra pogu
- [DateButton](date-button.md) -- poga, kas nolaiž kalendāru, un `Calendar` tajā
- [TimeField](time-field.md) -- laiks, rakstīts pa daļām, ar izvēles pogu
- [TimeButton](time-button.md) -- poga, kas nolaiž laika izvēli

## Dialogi un grupēšana

- [Modal](modal.md) -- ierāmēts lodziņš, kas tur tastatūru, līdz tiek aizvērts
- [Dialog](dialog.md) -- modāls lodziņš ar pogu rindu un atbildi
- [GroupBox](group-box.md) -- rāmis ar parakstu ap saistītām vadīklām
- [ScrollBar](scroll-bar.md) -- josla ar bultiņām un slīdni
- [TabView](tab-view.md) -- lapas aiz cilnēm un `TabPage`, kas ir viena no tām
- [TabStrip](tab-strip.md) -- atsevišķa ciļņu rinda

## Izkārtojumi

- [HorizontalLayout](horizontal-layout.md) -- bērni blakus viens otram
- [VerticalLayout](vertical-layout.md) -- bērni viens zem otra
- [GridLayout](grid-layout.md) -- bērni rindās un kolonnās
- [DockLayout](dock-layout.md) -- bērni piestiprināti pie malām, viens aizpilda atlikušo
- [StackLayout](stack-layout.md) -- bērni cits virs cita, redzams viens
- [Spacer](spacer.md) -- tukša vieta, ko izkārtojums izstiepj

## Logi

- [Desktop](desktop.md) -- slānis, uz kura dzīvo logi
- [Window](window.md) -- ierāmēts logs, kas pārvietojas, maina izmēru un tiek izvērsts
- [WindowList](window-list.md) -- atvērtie logi kā saraksts
- [WindowStrip](window-strip.md) -- atvērtie logi kā ciļņu rinda
- [WindowManagerDialog](window-manager-dialog.md) -- dialogs, kas uzskaita, pārslēdz un aizver logus

## Izvēlnes

- [MenuBar](menu-bar.md) -- izvēlņu rinda ar `SubMenu`, `MenuItem` un `MenuLine`
- [MenuBox](menu-box.md) -- lodziņš, ko izvēlne nolaiž
- [PopupMenu](popup-menu.md) -- izvēlne, parādīta jebkur, kas atbild ar izvēlēto vienumu
- [ContextMenu](context-menu.md) -- labā klikšķa izvēlne

## Atgriezeniskā saite un laiks

- [ProgressBar](progress-bar.md) -- cik liela darba daļa ir paveikta
- [Spinner](spinner.md) -- notiekošs darbs, nezināma ilguma
- [Toast](toast.md) -- īss ziņojums, kas pazūd pats
- [Timer](timer.md) -- tikšķis ik pa laikam, deklarēts iezīmēšanā
- [OptionStrip](option-strip.md) -- slēdži gar rāmja malu

## Savu logrīku veidošana

- [Control](control.md) -- katras vadīklas bāze, ko sasniedz dialoga tastatūra
- [Cluster](cluster.md) -- izvēles rūtiņu un radiopogu bāze
- [Widget](widget.md) -- navkit bāze visam, kas ir uz ekrāna
- [Tooltip](tooltip.md) -- uzvedne, kas parādās virs logrīka
