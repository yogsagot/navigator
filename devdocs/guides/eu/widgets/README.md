<!-- source: 89d12b181222 -->
# Widget-erakusleihoa

navkit-ek eta navml-k partekatzen dituzten widget guztiak, orri bana: nolako itxura duen, nola erazagutu `.nml`
fitxategian, nola eraiki Pythonen, eta haren propietateak, gertaerak eta teklak. Irudiak orri bakoitzaren Python
adibidetik margotzen ditu `tools/widget_shots.py` scriptak, Navigator-en gai lehenetsian.

Irakurri lehenik [Elkarrizketa-koadroak eta kontrolak](../09-dialogs-and-controls.md) eta
[Widgetak Pythonetik](../11-widgets-from-python.md), hauek nola uztartzen diren jakiteko.

## Testua eta botoiak

- [StaticText](static-text.md) -- inoiz fokua hartzen ez duen testua, egokituta edo ez
- [Label](label.md) -- etiketa bat, zeinaren letra markatuak beste kontrol bati ematen dion fokua
- [Button](button.md) -- sakatzeko botoia: komando bat, edo kudeatu beharreko klik bat
- [ButtonRow](button-row.md) -- elkarrizketa-koadroaren beraren botoiak, errenkada batean erdiratuta

## Sarrera

- [InputLine](input-line.md) -- testu editagarriko lerro bat
- [Field](field.md) -- etiketa bat, sarrera-lerro bat eta historia-botoi bat errenkada batean
- [MaskedLine](masked-line.md) -- bere maskarak onartzen duena soilik hartzen duen lerroa
- [MaskedField](masked-field.md) -- maskaradun lerro bat bere etiketarekin
- [HexLine](hex-line.md) -- hamaseitarrean idatzitako byteak

## Aukerak

- [CheckBoxes](check-boxes.md) -- piztu/itzali etengailu batzuk, bitez osatutako balio bakarra
- [RadioButtons](radio-buttons.md) -- hainbaten artean aukera bat
- [ChoiceLine](choice-line.md) -- hainbaten artean aukera bat, lerro bakarrean erakutsita
- [ChoiceField](choice-field.md) -- aukera-lerro bat bere etiketarekin
- [DropDown](drop-down.md) -- lerro baten azpian zabaltzen den zerrenda
- [ColorSelector](color-selector.md) -- hamaseietatik aukeratutako aurreko planoko eta atzeko planoko kolore bat

## Zerrendak eta zuhaitzak

- [ListViewer](list-viewer.md) -- kurtsoredun zerrenda korrigarria
- [TreeView](tree-view.md) -- bere adarrak ireki eta ixten dituen zuhaitza
- [HistoryList](history-list.md) -- lehenago idatzitako lerroak, eta haien atzeko `History`
- [FileList](file-list.md) -- karpeta bateko fitxategiak, fitxategi-elkarrizketa-koadro baterako
- [FileDialog](file-dialog.md) -- fitxategi bat ireki edo gorde

## Datak eta orduak

- [DateField](date-field.md) -- zatika idatzitako data, egutegi-botoi batekin
- [DateButton](date-button.md) -- egutegi bat zabaltzen duen botoia, eta haren barruko `Calendar`
- [TimeField](time-field.md) -- zatika idatzitako ordua, hautatzaile-botoi batekin
- [TimeButton](time-button.md) -- ordu-hautatzaile bat zabaltzen duen botoia

## Elkarrizketa-koadroak eta taldekatzea

- [Modal](modal.md) -- itxi arte teklatua hartzen duen koadro markoduna
- [Dialog](dialog.md) -- botoi-errenkada bat eta erantzun bat dituen modal bat
- [GroupBox](group-box.md) -- erlazionatutako kontrolen inguruko marko bat, etiketa batekin
- [ScrollBar](scroll-bar.md) -- geziak eta korritze-botoi bat dituen barra
- [TabView](tab-view.md) -- fitxen atzeko orriak, eta horietako bat den `TabPage`
- [TabStrip](tab-strip.md) -- fitxa-errenkada bat, bere kabuz

## Antolamenduak

- [HorizontalLayout](horizontal-layout.md) -- haurrak bata bestearen ondoan
- [VerticalLayout](vertical-layout.md) -- haurrak bata bestearen azpian
- [GridLayout](grid-layout.md) -- haurrak errenkada eta zutabetan
- [DockLayout](dock-layout.md) -- haurrak ertzetara atrakatuta, bat gainerakoa betetzen
- [StackLayout](stack-layout.md) -- haurrak bata bestearen gainean, bat erakutsita
- [Spacer](spacer.md) -- antolamendu batek luzatzen duen leku hutsa

## Leihoak

- [Desktop](desktop.md) -- leihoak bizi diren geruza
- [Window](window.md) -- mugitu, tamainaz aldatu eta handitzen den leiho markoduna
- [WindowList](window-list.md) -- leiho irekiak zerrenda gisa
- [WindowStrip](window-strip.md) -- leiho irekiak fitxa-errenkada gisa
- [WindowManagerDialog](window-manager-dialog.md) -- leihoak zerrendatu, aldatu eta ixten dituen elkarrizketa-koadroa

## Menuak

- [MenuBar](menu-bar.md) -- menuen errenkada, `SubMenu`, `MenuItem` eta `MenuLine` klaseekin
- [MenuBox](menu-box.md) -- menu batek zabaltzen duen koadroa
- [PopupMenu](popup-menu.md) -- edonon erakusten den menua, aukeratutako elementua erantzuten duena
- [ContextMenu](context-menu.md) -- eskuineko klikaren menua

## Erabiltzaileari erantzuna eta denbora

- [ProgressBar](progress-bar.md) -- lan baten zenbat egin den
- [Spinner](spinner.md) -- abian den lana, iraupen ezezagunekoa
- [Toast](toast.md) -- bere kabuz desagertzen den mezu laburra
- [Timer](timer.md) -- tarteka tic bat, markaketan erazagututa
- [OptionStrip](option-strip.md) -- marko baten ertzean zehar dauden etengailuak

## Zurea eraikitzea

- [Control](control.md) -- elkarrizketa-koadro baten teklatuak iristen duen kontrol ororen oinarria
- [Cluster](cluster.md) -- kontrol-laukien eta aukera-botoien oinarria
- [Widget](widget.md) -- pantailako guztiaren navkit-en oinarria
- [Tooltip](tooltip.md) -- widget baten gainean erakusten den aholkua
