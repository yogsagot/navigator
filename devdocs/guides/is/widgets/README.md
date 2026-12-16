<!-- source: 89d12b181222 -->
# Sýningarsalur viðmótshluta

Allir viðmótshlutar sem navkit og navml deila, ein síða fyrir hvern: hvernig hann lítur út, hvernig hann er skilgreindur í `.nml`, hvernig hann er smíðaður í Python, og eiginleikar hans, atburðir og lyklar. Myndirnar eru teiknaðar eftir Python-dæmi hverrar síðu, í sjálfgefna þema Navigator, af `tools/widget_shots.py`.

Lestu fyrst [Svargluggar og stýringar](../09-dialogs-and-controls.md) og [Viðmótshlutar úr Python](../11-widgets-from-python.md) til að sjá hvernig þessir hlutar spila saman.

## Texti og hnappar

- [StaticText](static-text.md) -- texti sem fær aldrei fókus, línubrotinn eða ekki
- [Label](label.md) -- yfirskrift þar sem merktur stafur færir fókus á aðra stýringu
- [Button](button.md) -- þrýstihnappur: skipun, eða smellur til að meðhöndla
- [ButtonRow](button-row.md) -- eigin hnappar svarglugga, miðjaðir í röð

## Innsláttur

- [InputLine](input-line.md) -- ein lína af breytanlegum texta
- [Field](field.md) -- yfirskrift, innsláttarlína og ferilshnappur í röð
- [MaskedLine](masked-line.md) -- lína sem tekur aðeins við því sem gríma hennar leyfir
- [MaskedField](masked-field.md) -- grímulína með yfirskrift sinni
- [HexLine](hex-line.md) -- bæti slegin inn sem sextándakerfistölur

## Val

- [CheckBoxes](check-boxes.md) -- nokkrir kveikt/slökkt-rofar, eitt gildi úr bitum
- [RadioButtons](radio-buttons.md) -- einn kostur af nokkrum
- [ChoiceLine](choice-line.md) -- einn kostur af nokkrum, sýndur á einni línu
- [ChoiceField](choice-field.md) -- vallína með yfirskrift sinni
- [DropDown](drop-down.md) -- listi sem fellur niður undir línu
- [ColorSelector](color-selector.md) -- forgrunns- og bakgrunnslitur valinn úr þeim sextán

## Listar og tré

- [ListViewer](list-viewer.md) -- skrunanlegur listi með bendli
- [TreeView](tree-view.md) -- tré sem opnar og lokar greinum sínum
- [HistoryList](history-list.md) -- línurnar sem áður voru slegnar inn, og `History` að baki þeim
- [FileList](file-list.md) -- skrár möppu, fyrir skráarglugga
- [FileDialog](file-dialog.md) -- opna eða vista skrá

## Dagsetningar og tímar

- [DateField](date-field.md) -- dagsetning slegin inn í hlutum, með dagatalshnappi
- [DateButton](date-button.md) -- hnappur sem fellir niður dagatal, og `Calendar` í því
- [TimeField](time-field.md) -- tími sleginn inn í hlutum, með hnappi fyrir tímaval
- [TimeButton](time-button.md) -- hnappur sem fellir niður tímaval

## Svargluggar og flokkun

- [Modal](modal.md) -- innrammaður kassi sem tekur lyklaborðið þar til honum er lokað
- [Dialog](dialog.md) -- einráður gluggi með röð hnappa og svari
- [GroupBox](group-box.md) -- rammi með yfirskrift utan um skyldar stýringar
- [ScrollBar](scroll-bar.md) -- stika með örvum og sleða
- [TabView](tab-view.md) -- síður á bak við flipa, og `TabPage` sem er ein þeirra
- [TabStrip](tab-strip.md) -- röð flipa ein og sér

## Uppraðanir

- [HorizontalLayout](horizontal-layout.md) -- börn hlið við hlið
- [VerticalLayout](vertical-layout.md) -- börn hvert undir öðru
- [GridLayout](grid-layout.md) -- börn í röðum og dálkum
- [DockLayout](dock-layout.md) -- börn fest við jaðrana, eitt fyllir afganginn
- [StackLayout](stack-layout.md) -- börn hvert ofan á öðru, eitt sýnt
- [Spacer](spacer.md) -- autt rými sem uppröðun teygir

## Gluggar

- [Desktop](desktop.md) -- lagið sem gluggarnir búa á
- [Window](window.md) -- innrammaður gluggi sem hreyfist, breytir stærð og stækkar
- [WindowList](window-list.md) -- opnu gluggarnir sem listi
- [WindowStrip](window-strip.md) -- opnu gluggarnir sem röð flipa
- [WindowManagerDialog](window-manager-dialog.md) -- svarglugginn sem listar, skiptir á milli og lokar gluggum

## Valmyndir

- [MenuBar](menu-bar.md) -- röð valmynda, með `SubMenu`, `MenuItem` og `MenuLine`
- [MenuBox](menu-box.md) -- kassinn sem valmynd fellir niður
- [PopupMenu](popup-menu.md) -- valmynd sýnd hvar sem er sem svarar með valda atriðinu
- [ContextMenu](context-menu.md) -- hægrismellsvalmyndin

## Endurgjöf og tími

- [ProgressBar](progress-bar.md) -- hve mikið af verki er lokið
- [Spinner](spinner.md) -- vinna í gangi, af óþekktri lengd
- [Toast](toast.md) -- stutt skilaboð sem hverfa af sjálfu sér
- [Timer](timer.md) -- tif öðru hverju, skilgreint í ívafi
- [OptionStrip](option-strip.md) -- rofar meðfram brún ramma

## Að smíða sinn eigin

- [Control](control.md) -- grunnur allra stýringa sem lyklaborð svarglugga nær til
- [Cluster](cluster.md) -- grunnur gátreita og valhnappa
- [Widget](widget.md) -- grunnur navkit að öllu á skjánum
- [Tooltip](tooltip.md) -- ábendingin sem sýnd er yfir viðmótshluta
