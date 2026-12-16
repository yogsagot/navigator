<!-- source: 89d12b181222 -->
# Vitrina e widget-eve

Çdo widget që ndajnë navkit dhe navml, një faqe secili: si duket, si deklarohet në `.nml`, si ndërtohet në Python,
dhe vetitë, ngjarjet e tastet e tij. Figurat vizatohen nga shembulli në Python i vetë faqes, në temën e parazgjedhur
të Navigator-it, nga `tools/widget_shots.py`.

Lexoni më parë [Kutitë e dialogut dhe kontrollet](../09-dialogs-and-controls.md) dhe
[Widget-et nga Python](../11-widgets-from-python.md) për të parë si lidhen këto me njëra-tjetrën.

## Teksti dhe butonat

- [StaticText](static-text.md) -- tekst që nuk merr kurrë fokusin, i mbështjellë ose jo
- [Label](label.md) -- një titull, shkronja e shënuar e të cilit i jep fokusin një kontrolli tjetër
- [Button](button.md) -- një buton shtypjeje: një komandë, ose një klikim për t'u trajtuar
- [ButtonRow](button-row.md) -- butonat e vetë kutisë së dialogut, në qendër të një rreshti

## Futja e të dhënave

- [InputLine](input-line.md) -- një rresht teksti që mund të redaktohet
- [Field](field.md) -- një titull, një rresht futjeje dhe një buton historiku në një rresht
- [MaskedLine](masked-line.md) -- një rresht që pranon vetëm atë që lejon maska e tij
- [MaskedField](masked-field.md) -- një rresht me maskë bashkë me titullin e tij
- [HexLine](hex-line.md) -- bajte të shtypura në heksadecimal

## Zgjedhjet

- [CheckBoxes](check-boxes.md) -- disa çelësa ndezur/fikur, një vlerë bitësh
- [RadioButtons](radio-buttons.md) -- një zgjedhje nga disa
- [ChoiceLine](choice-line.md) -- një zgjedhje nga disa, e shfaqur në një rresht
- [ChoiceField](choice-field.md) -- një rresht zgjedhjeje bashkë me titullin e tij
- [DropDown](drop-down.md) -- një listë që hapet poshtë një rreshti
- [ColorSelector](color-selector.md) -- një ngjyrë e përparme dhe një e sfondit, të zgjedhura nga të gjashtëmbëdhjetat

## Listat dhe pemët

- [ListViewer](list-viewer.md) -- një listë që lëviz, me kursor
- [TreeView](tree-view.md) -- një pemë që hap dhe mbyll degët e saj
- [HistoryList](history-list.md) -- rreshtat e shtypur më parë, dhe `History` pas tyre
- [FileList](file-list.md) -- skedarët e një dosjeje, për një kuti dialogu skedarësh
- [FileDialog](file-dialog.md) -- hapja ose ruajtja e një skedari

## Datat dhe orët

- [DateField](date-field.md) -- një datë e shtypur pjesë-pjesë, me një buton kalendari
- [DateButton](date-button.md) -- një buton që hap poshtë një kalendar, dhe `Calendar` brenda tij
- [TimeField](time-field.md) -- një orë e shtypur pjesë-pjesë, me një buton zgjedhësi
- [TimeButton](time-button.md) -- një buton që hap poshtë një zgjedhës ore

## Kutitë e dialogut dhe grupimi

- [Modal](modal.md) -- një kuti me kornizë që merr tastierën derisa të mbyllet
- [Dialog](dialog.md) -- një kuti modale me një rresht butonash dhe një përgjigje
- [GroupBox](group-box.md) -- një kornizë me titull rreth kontrolleve që lidhen me njëri-tjetrin
- [ScrollBar](scroll-bar.md) -- një shirit me shigjeta dhe një rrëshqitës
- [TabView](tab-view.md) -- faqe pas skedash, dhe `TabPage` që është njëra prej tyre
- [TabStrip](tab-strip.md) -- një rresht skedash më vete

## Paraqitjet

- [HorizontalLayout](horizontal-layout.md) -- fëmijët njëri pranë tjetrit
- [VerticalLayout](vertical-layout.md) -- fëmijët njëri nën tjetrin
- [GridLayout](grid-layout.md) -- fëmijët në rreshta dhe kolona
- [DockLayout](dock-layout.md) -- fëmijët të ngjitur pas skajeve, njëri duke mbushur pjesën tjetër
- [StackLayout](stack-layout.md) -- fëmijët njëri mbi tjetrin, njëri i shfaqur
- [Spacer](spacer.md) -- hapësirë bosh që e zgjat një paraqitje

## Dritaret

- [Desktop](desktop.md) -- shtresa ku jetojnë dritaret
- [Window](window.md) -- një dritare me kornizë që lëviz, ndryshon madhësi dhe zmadhohet
- [WindowList](window-list.md) -- dritaret e hapura si listë
- [WindowStrip](window-strip.md) -- dritaret e hapura si një rresht skedash
- [WindowManagerDialog](window-manager-dialog.md) -- kutia e dialogut që liston, ndërron dhe mbyll dritaret

## Menytë

- [MenuBar](menu-bar.md) -- rreshti i menyve, me `SubMenu`, `MenuItem` dhe `MenuLine`
- [MenuBox](menu-box.md) -- kutia që hap poshtë një meny
- [PopupMenu](popup-menu.md) -- një meny e shfaqur kudo, që përgjigjet me zërin e zgjedhur
- [ContextMenu](context-menu.md) -- menyja e klikimit të djathtë

## Njoftimi i përdoruesit dhe koha

- [ProgressBar](progress-bar.md) -- sa është kryer nga një punë
- [Spinner](spinner.md) -- punë në vazhdim, me gjatësi të panjohur
- [Toast](toast.md) -- një mesazh i shkurtër që ikën vetë
- [Timer](timer.md) -- një tik herë pas here, i deklaruar në shënjim
- [OptionStrip](option-strip.md) -- çelësa përgjatë skajit të një kornize

## Ndërtimi i një të vetit

- [Control](control.md) -- baza e çdo kontrolli që arrin tastiera e një kutie dialogu
- [Cluster](cluster.md) -- baza e kutive të zgjedhjes dhe e butonave radio
- [Widget](widget.md) -- baza e navkit-it për gjithçka në ekran
- [Tooltip](tooltip.md) -- këshilla (tooltip) që shfaqet mbi një widget
