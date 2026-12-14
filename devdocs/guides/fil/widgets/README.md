<!-- source: 89d12b181222 -->
# Showroom ng mga widget

Bawat widget na pinagsasaluhan ng navkit at navml, tig-iisang pahina: ang itsura nito, kung paano ito idedeklara sa
`.nml`, kung paano ito bubuuin sa Python, at ang mga property, event at key nito. Iginuguhit ng `tools/widget_shots.py`
ang mga larawan mula sa sariling halimbawa sa Python ng bawat pahina, sa default na tema ng Navigator.

Basahin muna ang [Mga dialog at control](../09-dialogs-and-controls.md) at ang
[Mga widget mula sa Python](../11-widgets-from-python.md) para malaman kung paano nagkakabit-kabit ang mga ito.

## Teksto at mga button

- [StaticText](static-text.md) -- tekstong hindi kailanman nagkakaroon ng focus, naka-wrap man o hindi
- [Label](label.md) -- caption na ang markadong titik ay nagbibigay ng focus sa ibang control
- [Button](button.md) -- push button: isang utos, o isang click na hahawakan
- [ButtonRow](button-row.md) -- ang sariling mga button ng dialog box, nakagitna sa isang hilera

## Input

- [InputLine](input-line.md) -- isang linya ng teksto na mae-edit
- [Field](field.md) -- caption, input line at button ng kasaysayan sa iisang hilera
- [MaskedLine](masked-line.md) -- linyang tumatanggap lamang ng pinapayagan ng mask nito
- [MaskedField](masked-field.md) -- masked line kasama ang caption nito
- [HexLine](hex-line.md) -- mga byte na tina-type bilang hexadecimal

## Mga pagpipilian

- [CheckBoxes](check-boxes.md) -- ilang on/off na switch, iisang value ng mga bit
- [RadioButtons](radio-buttons.md) -- isang pagpipilian sa marami
- [ChoiceLine](choice-line.md) -- isang pagpipilian sa marami, ipinapakita sa iisang linya
- [ChoiceField](choice-field.md) -- choice line kasama ang caption nito
- [DropDown](drop-down.md) -- listahang ibinababa sa ilalim ng isang linya
- [ColorSelector](color-selector.md) -- kulay ng foreground at background na pinipili mula sa labing-anim

## Mga listahan at puno

- [ListViewer](list-viewer.md) -- listahang nag-i-scroll, may cursor
- [TreeView](tree-view.md) -- punong nagbubukas at nagsasara ng mga sanga nito
- [HistoryList](history-list.md) -- ang mga linyang na-type dati, at ang `History` sa likod nila
- [FileList](file-list.md) -- ang mga file ng isang direktoryo, para sa file dialog
- [FileDialog](file-dialog.md) -- magbukas o mag-save ng file

## Mga petsa at oras

- [DateField](date-field.md) -- petsang tina-type nang bahagi-bahagi, may button ng kalendaryo
- [DateButton](date-button.md) -- button na nagbababa ng kalendaryo, at ang `Calendar` sa loob nito
- [TimeField](time-field.md) -- oras na tina-type nang bahagi-bahagi, may button ng picker
- [TimeButton](time-button.md) -- button na nagbababa ng time picker

## Mga dialog box at pagpapangkat

- [Modal](modal.md) -- kahong may frame na humahawak sa keyboard hanggang sa magsara ito
- [Dialog](dialog.md) -- modal na may hilera ng mga button at isang sagot
- [GroupBox](group-box.md) -- frame na may caption sa paligid ng magkakaugnay na mga control
- [ScrollBar](scroll-bar.md) -- bar na may mga arrow at thumb
- [TabView](tab-view.md) -- mga pahina sa likod ng mga tab, at ang `TabPage` na isa sa mga ito
- [TabStrip](tab-strip.md) -- hilera ng mga tab nang mag-isa

## Mga layout

- [HorizontalLayout](horizontal-layout.md) -- mga child na magkatabi
- [VerticalLayout](vertical-layout.md) -- mga child na magkakapatong pababa
- [GridLayout](grid-layout.md) -- mga child sa mga hilera at column
- [DockLayout](dock-layout.md) -- mga child na naka-dock sa mga gilid, isa ang pumupuno sa natitira
- [StackLayout](stack-layout.md) -- mga child na nakapatong sa isa't isa, isa ang ipinapakita
- [Spacer](spacer.md) -- bakanteng espasyo na binabanat ng layout

## Mga window

- [Desktop](desktop.md) -- ang layer na kinalalagyan ng mga window
- [Window](window.md) -- window na may frame na gumagalaw, nagbabago ng laki at nag-zo-zoom
- [WindowList](window-list.md) -- ang mga bukas na window bilang listahan
- [WindowStrip](window-strip.md) -- ang mga bukas na window bilang hilera ng mga tab
- [WindowManagerDialog](window-manager-dialog.md) -- ang dialog box na naglilista, nagpapalit at nagsasara ng mga window

## Mga menu

- [MenuBar](menu-bar.md) -- ang hilera ng mga menu, kasama ang `SubMenu`, `MenuItem` at `MenuLine`
- [MenuBox](menu-box.md) -- ang kahong ibinababa ng menu
- [PopupMenu](popup-menu.md) -- menu na ipinapakita kahit saan at isinasagot ang item na pinili
- [ContextMenu](context-menu.md) -- ang menu ng right-click

## Feedback at oras

- [ProgressBar](progress-bar.md) -- kung gaano na kalaki ang tapos sa isang trabaho
- [Spinner](spinner.md) -- trabahong nagpapatuloy, hindi alam ang haba
- [Toast](toast.md) -- maikling abiso na kusang nawawala
- [Timer](timer.md) -- isang tick paminsan-minsan, idinedeklara sa markup
- [OptionStrip](option-strip.md) -- mga switch sa gilid ng frame

## Paggawa ng sarili mo

- [Control](control.md) -- ang base ng bawat control na naaabot ng keyboard ng dialog box
- [Cluster](cluster.md) -- ang base ng mga check box at radio button
- [Widget](widget.md) -- ang base ng navkit para sa lahat ng nasa screen
- [Tooltip](tooltip.md) -- ang hint na ipinapakita sa ibabaw ng widget
