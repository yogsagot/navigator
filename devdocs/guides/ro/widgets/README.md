<!-- source: 89d12b181222 -->
# Galeria de widgeturi

Fiecare widget comun pentru navkit și navml, câte o pagină: cum arată, cum se declară în `.nml`, cum se construiește
în Python și care îi sunt proprietățile, evenimentele și tastele. Imaginile sunt desenate din exemplul Python al
fiecărei pagini, în tema implicită a lui Navigator, de `tools/widget_shots.py`.

Citiți mai întâi [Casete de dialog și controale](../09-dialogs-and-controls.md) și
[Widgeturi din Python](../11-widgets-from-python.md) pentru a vedea cum se îmbină acestea.

## Text și butoane

- [StaticText](static-text.md) -- text care nu primește niciodată focusul, încadrat pe rânduri sau nu
- [Label](label.md) -- un titlu a cărui literă marcată mută focusul pe alt control
- [Button](button.md) -- un buton de apăsat: o comandă sau un clic de tratat
- [ButtonRow](button-row.md) -- butoanele proprii ale unei casete de dialog, centrate pe un rând

## Introducere

- [InputLine](input-line.md) -- o linie de text editabil
- [Field](field.md) -- un titlu, o linie de introducere și un buton de istoric pe un rând
- [MaskedLine](masked-line.md) -- o linie care acceptă doar ce îi permite masca
- [MaskedField](masked-field.md) -- o linie cu mască împreună cu titlul ei
- [HexLine](hex-line.md) -- octeți tastați în hexazecimal

## Alegeri

- [CheckBoxes](check-boxes.md) -- mai multe comutatoare pornit/oprit, o singură valoare de biți
- [RadioButtons](radio-buttons.md) -- o alegere din mai multe
- [ChoiceLine](choice-line.md) -- o alegere din mai multe, afișată pe un rând
- [ChoiceField](choice-field.md) -- o linie de alegere cu titlul ei
- [DropDown](drop-down.md) -- o listă care se desfășoară sub o linie
- [ColorSelector](color-selector.md) -- o culoare de prim-plan și una de fundal, alese dintre cele șaisprezece

## Liste și arbori

- [ListViewer](list-viewer.md) -- o listă derulantă cu un cursor
- [TreeView](tree-view.md) -- un arbore care își deschide și își închide ramurile
- [HistoryList](history-list.md) -- liniile tastate înainte și `History` din spatele lor
- [FileList](file-list.md) -- fișierele unui director, pentru o casetă de dialog de fișiere
- [FileDialog](file-dialog.md) -- deschiderea sau salvarea unui fișier

## Date și ore

- [DateField](date-field.md) -- o dată tastată pe părți, cu un buton de calendar
- [DateButton](date-button.md) -- un buton care desfășoară un calendar, și `Calendar` din el
- [TimeField](time-field.md) -- o oră tastată pe părți, cu un buton de selector
- [TimeButton](time-button.md) -- un buton care desfășoară un selector de oră

## Casete de dialog și grupare

- [Modal](modal.md) -- o casetă încadrată care preia tastatura până se închide
- [Dialog](dialog.md) -- o casetă modală cu un rând de butoane și un răspuns
- [GroupBox](group-box.md) -- un cadru cu titlu în jurul unor controale înrudite
- [ScrollBar](scroll-bar.md) -- o bară cu săgeți și un cursor al barei
- [TabView](tab-view.md) -- pagini în spatele unor file, și `TabPage`, care este una dintre ele
- [TabStrip](tab-strip.md) -- un rând de file de sine stătător

## Aranjări

- [HorizontalLayout](horizontal-layout.md) -- copii unul lângă altul
- [VerticalLayout](vertical-layout.md) -- copii unul sub altul
- [GridLayout](grid-layout.md) -- copii pe rânduri și coloane
- [DockLayout](dock-layout.md) -- copii lipiți de margini, unul umplând restul
- [StackLayout](stack-layout.md) -- copii unul peste altul, unul singur afișat
- [Spacer](spacer.md) -- spațiu gol pe care o aranjare îl întinde

## Ferestre

- [Desktop](desktop.md) -- stratul pe care trăiesc ferestrele
- [Window](window.md) -- o fereastră încadrată care se mută, se redimensionează și se mărește
- [WindowList](window-list.md) -- ferestrele deschise ca listă
- [WindowStrip](window-strip.md) -- ferestrele deschise ca rând de file
- [WindowManagerDialog](window-manager-dialog.md) -- caseta de dialog care listează, comută și închide ferestre

## Meniuri

- [MenuBar](menu-bar.md) -- rândul de meniuri, cu `SubMenu`, `MenuItem` și `MenuLine`
- [MenuBox](menu-box.md) -- caseta pe care o deschide un meniu
- [PopupMenu](popup-menu.md) -- un meniu afișat oriunde, care răspunde cu elementul ales
- [ContextMenu](context-menu.md) -- meniul de la clic dreapta

## Semnalare și timp

- [ProgressBar](progress-bar.md) -- cât dintr-o lucrare este gata
- [Spinner](spinner.md) -- o lucrare în desfășurare, de durată necunoscută
- [Toast](toast.md) -- un mesaj scurt care dispare singur
- [Timer](timer.md) -- un tic la anumite intervale, declarat în marcaj
- [OptionStrip](option-strip.md) -- comutatoare de-a lungul marginii unui cadru

## Construirea unuia propriu

- [Control](control.md) -- baza fiecărui control la care ajunge tastatura unei casete de dialog
- [Cluster](cluster.md) -- baza casetelor de bifare și a butoanelor radio
- [Widget](widget.md) -- baza din navkit a tot ce se află pe ecran
- [Tooltip](tooltip.md) -- indiciul afișat deasupra unui widget
