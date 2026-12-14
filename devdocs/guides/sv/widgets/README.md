<!-- source: 89d12b181222 -->
# Widgetutställningen

Varje widget som navkit och navml delar, en sida var: hur den ser ut, hur du deklarerar den i `.nml`, hur du bygger
den i Python, samt dess egenskaper, händelser och tangenter. Bilderna ritas från varje sidas eget Python-exempel, i
Navigators standardtema, av `tools/widget_shots.py`.

Läs först [Dialogrutor och kontroller](../09-dialogs-and-controls.md) och [Widgetar från Python](../11-widgets-from-python.md)
för att se hur de hänger ihop.

## Text och knappar

- [StaticText](static-text.md) -- text som aldrig får fokus, radbruten eller inte
- [Label](label.md) -- en rubrik vars markerade bokstav ger fokus åt en annan kontroll
- [Button](button.md) -- en tryckknapp: ett kommando, eller ett klick att hantera
- [ButtonRow](button-row.md) -- en dialogrutas egna knappar, centrerade i en rad

## Inmatning

- [InputLine](input-line.md) -- en rad redigerbar text
- [Field](field.md) -- en rubrik, en inmatningsrad och en historikknapp i en rad
- [MaskedLine](masked-line.md) -- en rad som bara tar emot det dess mask tillåter
- [MaskedField](masked-field.md) -- en maskerad rad med sin rubrik
- [HexLine](hex-line.md) -- byte inskrivna hexadecimalt

## Val

- [CheckBoxes](check-boxes.md) -- flera på/av-omkopplare, ett värde av bitar
- [RadioButtons](radio-buttons.md) -- ett val av flera
- [ChoiceLine](choice-line.md) -- ett val av flera, visat på en rad
- [ChoiceField](choice-field.md) -- en valrad med sin rubrik
- [DropDown](drop-down.md) -- en lista som fälls ut under en rad
- [ColorSelector](color-selector.md) -- en förgrunds- och bakgrundsfärg vald bland de sexton

## Listor och träd

- [ListViewer](list-viewer.md) -- en rullande lista med en markör
- [TreeView](tree-view.md) -- ett träd som öppnar och stänger sina grenar
- [HistoryList](history-list.md) -- raderna som skrivits tidigare, och `History` bakom dem
- [FileList](file-list.md) -- en katalogs filer, för en fildialogruta
- [FileDialog](file-dialog.md) -- öppna eller spara en fil

## Datum och tider

- [DateField](date-field.md) -- ett datum som skrivs in i sina delar, med en kalenderknapp
- [DateButton](date-button.md) -- en knapp som fäller ut en kalender, och `Calendar` i den
- [TimeField](time-field.md) -- en tid som skrivs in i sina delar, med en tidsväljarknapp
- [TimeButton](time-button.md) -- en knapp som fäller ut en tidsväljare

## Dialogrutor och gruppering

- [Modal](modal.md) -- en ram som tar tangentbordet tills den stängs
- [Dialog](dialog.md) -- en modal med en rad knappar och ett svar
- [GroupBox](group-box.md) -- en ram med en rubrik runt kontroller som hör ihop
- [ScrollBar](scroll-bar.md) -- en list med pilar och ett reglage
- [TabView](tab-view.md) -- sidor bakom flikar, och `TabPage` som är en av dem
- [TabStrip](tab-strip.md) -- en rad flikar för sig själv

## Layouter

- [HorizontalLayout](horizontal-layout.md) -- barn sida vid sida
- [VerticalLayout](vertical-layout.md) -- barn under varandra
- [GridLayout](grid-layout.md) -- barn i rader och kolumner
- [DockLayout](dock-layout.md) -- barn dockade mot kanterna, ett som fyller resten
- [StackLayout](stack-layout.md) -- barn ovanpå varandra, ett visas
- [Spacer](spacer.md) -- tomt utrymme som en layout sträcker ut

## Fönster

- [Desktop](desktop.md) -- lagret som fönstren lever på
- [Window](window.md) -- ett fönster med ram som flyttas, ändrar storlek och zoomas
- [WindowList](window-list.md) -- de öppna fönstren som en lista
- [WindowStrip](window-strip.md) -- de öppna fönstren som en rad flikar
- [WindowManagerDialog](window-manager-dialog.md) -- dialogrutan som listar, växlar mellan och stänger fönster

## Menyer

- [MenuBar](menu-bar.md) -- raden av menyer, med `SubMenu`, `MenuItem` och `MenuLine`
- [MenuBox](menu-box.md) -- rutan som en meny fäller ned
- [PopupMenu](popup-menu.md) -- en meny som visas var som helst och svarar med det valda alternativet
- [ContextMenu](context-menu.md) -- högerklicksmenyn

## Återkoppling och tid

- [ProgressBar](progress-bar.md) -- hur mycket av ett jobb som är klart
- [Spinner](spinner.md) -- arbete som pågår, av okänd längd
- [Toast](toast.md) -- ett kort meddelande som försvinner av sig självt
- [Timer](timer.md) -- ett tick då och då, deklarerat i märkspråket
- [OptionStrip](option-strip.md) -- omkopplare längs en rams kant

## Bygga en egen

- [Control](control.md) -- basen för varje kontroll som en dialogrutas tangentbord når
- [Cluster](cluster.md) -- basen för kryssrutor och alternativknappar
- [Widget](widget.md) -- navkits bas för allt på skärmen
- [Tooltip](tooltip.md) -- tipset som visas över en widget
