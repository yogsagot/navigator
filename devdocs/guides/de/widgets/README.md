<!-- source: 89d12b181222 -->
# Widget-Vitrine

Jedes Widget, das navkit und navml gemeinsam nutzen, mit einer Seite für jedes: wie es aussieht, wie man es in `.nml`
deklariert, wie man es in Python baut, und seine Eigenschaften, Ereignisse und Tasten. Die Bilder zeichnet
`tools/widget_shots.py` aus dem Python-Beispiel der jeweiligen Seite, im Standardthema von Navigator.

Lesen Sie zuerst [Dialoge und Steuerelemente](../09-dialogs-and-controls.md) und
[Widgets aus Python](../11-widgets-from-python.md), um zu sehen, wie diese zusammenpassen.

## Text und Schaltflächen

- [StaticText](static-text.md) -- Text, der nie den Fokus erhält, umbrochen oder nicht
- [Label](label.md) -- eine Beschriftung, deren markierter Buchstabe ein anderes Steuerelement fokussiert
- [Button](button.md) -- eine Schaltfläche: ein Befehl oder ein Klick, den man behandelt
- [ButtonRow](button-row.md) -- die eigenen Schaltflächen eines Dialogs, zentriert in einer Reihe

## Eingabe

- [InputLine](input-line.md) -- eine Zeile bearbeitbaren Texts
- [Field](field.md) -- eine Beschriftung, eine Eingabezeile und eine Verlaufsschaltfläche in einer Reihe
- [MaskedLine](masked-line.md) -- eine Zeile, die nur annimmt, was ihre Maske erlaubt
- [MaskedField](masked-field.md) -- eine maskierte Zeile mit ihrer Beschriftung
- [HexLine](hex-line.md) -- Bytes, hexadezimal eingegeben

## Auswahlen

- [CheckBoxes](check-boxes.md) -- mehrere Ein/Aus-Schalter, ein Wert aus Bits
- [RadioButtons](radio-buttons.md) -- eine Wahl aus mehreren
- [ChoiceLine](choice-line.md) -- eine Wahl aus mehreren, auf einer Zeile gezeigt
- [ChoiceField](choice-field.md) -- eine Auswahlzeile mit ihrer Beschriftung
- [DropDown](drop-down.md) -- eine Liste, die sich unter einer Zeile aufklappt
- [ColorSelector](color-selector.md) -- eine Vorder- und Hintergrundfarbe, aus den sechzehn gewählt

## Listen und Bäume

- [ListViewer](list-viewer.md) -- eine scrollende Liste mit Cursor
- [TreeView](tree-view.md) -- ein Baum, der seine Zweige öffnet und schließt
- [HistoryList](history-list.md) -- die zuvor eingegebenen Zeilen und die `History` dahinter
- [FileList](file-list.md) -- die Dateien eines Verzeichnisses, für einen Dateidialog
- [FileDialog](file-dialog.md) -- eine Datei öffnen oder speichern

## Datum und Uhrzeit

- [DateField](date-field.md) -- ein Datum, in seinen Teilen eingegeben, mit Kalenderschaltfläche
- [DateButton](date-button.md) -- eine Schaltfläche, die einen Kalender aufklappt, und der `Calendar` darin
- [TimeField](time-field.md) -- eine Uhrzeit, in ihren Teilen eingegeben, mit Auswahlschaltfläche
- [TimeButton](time-button.md) -- eine Schaltfläche, die eine Uhrzeitauswahl aufklappt

## Dialoge und Gruppierung

- [Modal](modal.md) -- ein gerahmter Kasten, der die Tastatur behält, bis er sich schließt
- [Dialog](dialog.md) -- ein Modal mit einer Reihe von Schaltflächen und einer Antwort
- [GroupBox](group-box.md) -- ein Rahmen mit Beschriftung um zusammengehörige Steuerelemente
- [ScrollBar](scroll-bar.md) -- eine Leiste mit Pfeilen und einem Schieber
- [TabView](tab-view.md) -- Seiten hinter Reitern, und die `TabPage`, die eine davon ist
- [TabStrip](tab-strip.md) -- eine Reihe von Reitern für sich allein

## Layouts

- [HorizontalLayout](horizontal-layout.md) -- Kinder nebeneinander
- [VerticalLayout](vertical-layout.md) -- Kinder untereinander
- [GridLayout](grid-layout.md) -- Kinder in Zeilen und Spalten
- [DockLayout](dock-layout.md) -- Kinder an die Ränder angedockt, eines füllt den Rest
- [StackLayout](stack-layout.md) -- Kinder übereinander, eines davon gezeigt
- [Spacer](spacer.md) -- leerer Raum, den ein Layout dehnt

## Fenster

- [Desktop](desktop.md) -- die Ebene, auf der die Fenster leben
- [Window](window.md) -- ein gerahmtes Fenster, das sich verschieben, in der Größe ändern und zoomen lässt
- [WindowList](window-list.md) -- die offenen Fenster als Liste
- [WindowStrip](window-strip.md) -- die offenen Fenster als Reihe von Reitern
- [WindowManagerDialog](window-manager-dialog.md) -- der Dialog, der Fenster auflistet, wechselt und schließt

## Menüs

- [MenuBar](menu-bar.md) -- die Reihe der Menüs, mit `SubMenu`, `MenuItem` und `MenuLine`
- [MenuBox](menu-box.md) -- der Kasten, den ein Menü aufklappt
- [PopupMenu](popup-menu.md) -- ein Menü, überall gezeigt, das den gewählten Eintrag als Antwort gibt
- [ContextMenu](context-menu.md) -- das Menü der rechten Maustaste

## Rückmeldung und Zeit

- [ProgressBar](progress-bar.md) -- wie viel einer Arbeit erledigt ist
- [Spinner](spinner.md) -- laufende Arbeit unbekannter Dauer
- [Toast](toast.md) -- eine kurze Meldung, die von selbst verschwindet
- [Timer](timer.md) -- ein Takt in regelmäßigen Abständen, im Markup deklariert
- [OptionStrip](option-strip.md) -- Schalter entlang der Kante eines Rahmens

## Eigene bauen

- [Control](control.md) -- die Basis jedes Steuerelements, das die Tastatur eines Dialogs erreicht
- [Cluster](cluster.md) -- die Basis von Kontrollkästchen und Optionsfeldern
- [Widget](widget.md) -- navkits Basis von allem auf dem Bildschirm
- [Tooltip](tooltip.md) -- der Hinweis, der über einem Widget gezeigt wird
