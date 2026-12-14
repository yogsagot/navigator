<!-- source: 89d12b181222 -->
# Valdiklių vitrina

Kiekvienas valdiklis, bendras navkit ir navml, po vieną puslapį: kaip jis atrodo, kaip jį aprašyti `.nml`, kaip jį
sukurti Python kalba, ir jo savybės, įvykiai bei klavišai. Paveikslėlius iš kiekvieno puslapio Python pavyzdžio
numatytąja Navigator tema piešia `tools/widget_shots.py`.

Pirmiausia perskaitykite [Dialogo langai ir valdymo elementai](../09-dialogs-and-controls.md) ir
[Valdikliai iš Python](../11-widgets-from-python.md), kad suprastumėte, kaip visa tai dera tarpusavyje.

## Tekstas ir mygtukai

- [StaticText](static-text.md) -- tekstas, kuris niekada negauna fokuso, laužomas į eilutes arba ne
- [Label](label.md) -- antraštė, kurios pažymėta raidė perkelia fokusą į kitą valdymo elementą
- [Button](button.md) -- paspaudžiamas mygtukas: komanda arba spustelėjimas, kurį reikia apdoroti
- [ButtonRow](button-row.md) -- dialogo lango mygtukai, sucentruoti vienoje eilutėje

## Įvestis

- [InputLine](input-line.md) -- viena redaguojamo teksto eilutė
- [Field](field.md) -- antraštė, įvesties eilutė ir istorijos mygtukas vienoje eilutėje
- [MaskedLine](masked-line.md) -- eilutė, priimanti tik tai, ką leidžia jos šablonas
- [MaskedField](masked-field.md) -- eilutė su šablonu ir jos antrašte
- [HexLine](hex-line.md) -- baitai, įvedami šešioliktainiu pavidalu

## Pasirinkimai

- [CheckBoxes](check-boxes.md) -- keli įjungimo / išjungimo jungikliai, viena bitų reikšmė
- [RadioButtons](radio-buttons.md) -- vienas pasirinkimas iš kelių
- [ChoiceLine](choice-line.md) -- vienas pasirinkimas iš kelių, rodomas vienoje eilutėje
- [ChoiceField](choice-field.md) -- pasirinkimo eilutė su antrašte
- [DropDown](drop-down.md) -- sąrašas, išsiskleidžiantis po eilute
- [ColorSelector](color-selector.md) -- teksto ir fono spalva, renkamos iš šešiolikos

## Sąrašai ir medžiai

- [ListViewer](list-viewer.md) -- slenkamas sąrašas su žymekliu
- [TreeView](tree-view.md) -- medis, kuris išskleidžia ir suskleidžia savo šakas
- [HistoryList](history-list.md) -- anksčiau įvestos eilutės ir už jų esantis `History`
- [FileList](file-list.md) -- katalogo failai, skirti failų dialogo langui
- [FileDialog](file-dialog.md) -- failo atidarymas arba įrašymas

## Datos ir laikas

- [DateField](date-field.md) -- data, įvedama dalimis, su kalendoriaus mygtuku
- [DateButton](date-button.md) -- mygtukas, išskleidžiantis kalendorių, ir jame esantis `Calendar`
- [TimeField](time-field.md) -- laikas, įvedamas dalimis, su laiko parinkiklio mygtuku
- [TimeButton](time-button.md) -- mygtukas, išskleidžiantis laiko parinkiklį

## Dialogo langai ir grupavimas

- [Modal](modal.md) -- įrėmintas langas, kuris valdo klaviatūrą, kol užsidaro
- [Dialog](dialog.md) -- modalinis langas su mygtukų eilute ir atsakymu
- [GroupBox](group-box.md) -- rėmelis su antrašte aplink susijusius valdymo elementus
- [ScrollBar](scroll-bar.md) -- juosta su rodyklėmis ir slankikliu
- [TabView](tab-view.md) -- puslapiai už kortelių ir `TabPage`, kuris yra vienas iš jų
- [TabStrip](tab-strip.md) -- atskira kortelių eilutė

## Išdėstymai

- [HorizontalLayout](horizontal-layout.md) -- vaikai vienas šalia kito
- [VerticalLayout](vertical-layout.md) -- vaikai vienas po kitu
- [GridLayout](grid-layout.md) -- vaikai eilutėse ir stulpeliuose
- [DockLayout](dock-layout.md) -- vaikai, prigludę prie kraštų, ir vienas, užpildantis likusią vietą
- [StackLayout](stack-layout.md) -- vaikai vienas ant kito, rodomas vienas
- [Spacer](spacer.md) -- tuščia vieta, kurią išdėstymas ištempia

## Langai

- [Desktop](desktop.md) -- sluoksnis, kuriame gyvena langai
- [Window](window.md) -- įrėmintas langas, kurį galima perkelti, keisti jo dydį ir išdidinti
- [WindowList](window-list.md) -- atverti langai kaip sąrašas
- [WindowStrip](window-strip.md) -- atverti langai kaip kortelių eilutė
- [WindowManagerDialog](window-manager-dialog.md) -- dialogo langas, kuris išvardija, perjungia ir uždaro langus

## Meniu

- [MenuBar](menu-bar.md) -- meniu eilutė su `SubMenu`, `MenuItem` ir `MenuLine`
- [MenuBox](menu-box.md) -- langelis, kurį išskleidžia meniu
- [PopupMenu](popup-menu.md) -- bet kur parodomas meniu, kuris atsako pasirinktu punktu
- [ContextMenu](context-menu.md) -- meniu, atveriamas spustelėjus dešiniuoju mygtuku

## Grįžtamasis ryšys ir laikas

- [ProgressBar](progress-bar.md) -- kokia darbo dalis atlikta
- [Spinner](spinner.md) -- vykstantis darbas, kurio trukmė nežinoma
- [Toast](toast.md) -- trumpas pranešimas, kuris dingsta pats
- [Timer](timer.md) -- tiksėjimas kas tam tikrą laiką, aprašomas žymėjime
- [OptionStrip](option-strip.md) -- jungikliai rėmelio krašte

## Savo valdiklio kūrimas

- [Control](control.md) -- kiekvieno valdymo elemento, kurį pasiekia dialogo lango klaviatūra, bazė
- [Cluster](cluster.md) -- žymimųjų langelių ir perjungiklių bazė
- [Widget](widget.md) -- navkit bazė visko, kas yra ekrane
- [Tooltip](tooltip.md) -- patarimas, rodomas virš valdiklio
