<!-- source: 89d12b181222 -->
# Изложба на виџети

Секој виџет што го делат navkit и navml, по една страница за секој: како изгледа, како се декларира во `.nml`, како се гради во Python, и неговите својства, настани и тастери. Сликите ги исцртува `tools/widget_shots.py` од примерот во Python на самата страница, во основната тема на Navigator.

Прво прочитајте [Дијалози и контроли](../09-dialogs-and-controls.md) и [Виџети од Python](../11-widgets-from-python.md) за тоа како сето ова се вклопува.

## Текст и копчиња

- [StaticText](static-text.md) -- текст што никогаш не добива фокус, прекршен во редови или не
- [Label](label.md) -- натпис чија означена буква дава фокус на друга контрола
- [Button](button.md) -- копче за притискање: команда, или клик со кој ракувате
- [ButtonRow](button-row.md) -- сопствените копчиња на дијалогот, центрирани во ред

## Внес

- [InputLine](input-line.md) -- еден ред текст што се уредува
- [Field](field.md) -- натпис, линија за внес и копче за историја во еден ред
- [MaskedLine](masked-line.md) -- линија што прима само она што ѝ го дозволува маската
- [MaskedField](masked-field.md) -- линија со маска, со својот натпис
- [HexLine](hex-line.md) -- бајти внесени хексадецимално

## Избор

- [CheckBoxes](check-boxes.md) -- неколку прекинувачи вклучено/исклучено, една вредност од битови
- [RadioButtons](radio-buttons.md) -- еден избор од неколку
- [ChoiceLine](choice-line.md) -- еден избор од неколку, прикажан во еден ред
- [ChoiceField](choice-field.md) -- линија за избор со својот натпис
- [DropDown](drop-down.md) -- листа што се спушта под линијата
- [ColorSelector](color-selector.md) -- боја на преден план и на позадина, избрани од шеснаесетте

## Листи и дрва

- [ListViewer](list-viewer.md) -- листа што се лизга, со курсор
- [TreeView](tree-view.md) -- дрво што ги отвора и затвора своите гранки
- [HistoryList](history-list.md) -- претходно внесените редови и `History` зад нив
- [FileList](file-list.md) -- датотеките на една папка, за дијалог за датотеки
- [FileDialog](file-dialog.md) -- отворање или зачувување датотека

## Датуми и време

- [DateField](date-field.md) -- датум внесен по делови, со копче за календар
- [DateButton](date-button.md) -- копче што спушта календар, и `Calendar` во него
- [TimeField](time-field.md) -- време внесено по делови, со копче за избирач
- [TimeButton](time-button.md) -- копче што спушта избирач на време

## Дијалози и групирање

- [Modal](modal.md) -- врамена кутија што ја зема тастатурата додека не се затвори
- [Dialog](dialog.md) -- модален прозорец со ред копчиња и одговор
- [GroupBox](group-box.md) -- рамка со натпис околу поврзани контроли
- [ScrollBar](scroll-bar.md) -- лента со стрелки и лизгач
- [TabView](tab-view.md) -- страници зад јазичиња, и `TabPage` што е една од нив
- [TabStrip](tab-strip.md) -- ред јазичиња сам за себе

## Распореди

- [HorizontalLayout](horizontal-layout.md) -- деца едно до друго
- [VerticalLayout](vertical-layout.md) -- деца едно под друго
- [GridLayout](grid-layout.md) -- деца во редови и колони
- [DockLayout](dock-layout.md) -- деца прикачени на рабовите, едно што го пополнува остатокот
- [StackLayout](stack-layout.md) -- деца едно врз друго, од кои се прикажува едно
- [Spacer](spacer.md) -- празен простор што распоредот го растегнува

## Прозорци

- [Desktop](desktop.md) -- слојот на кој живеат прозорците
- [Window](window.md) -- врамен прозорец што се поместува, му се менува големината и се зголемува
- [WindowList](window-list.md) -- отворените прозорци како листа
- [WindowStrip](window-strip.md) -- отворените прозорци како ред јазичиња
- [WindowManagerDialog](window-manager-dialog.md) -- дијалогот што ги наведува, менува и затвора прозорците

## Менија

- [MenuBar](menu-bar.md) -- редот менија, со `SubMenu`, `MenuItem` и `MenuLine`
- [MenuBox](menu-box.md) -- кутијата што ја спушта менито
- [PopupMenu](popup-menu.md) -- мени прикажано каде било, што како одговор ја дава избраната ставка
- [ContextMenu](context-menu.md) -- менито на десниот клик

## Повратна информација и време

- [ProgressBar](progress-bar.md) -- колку од една работа е завршено
- [Spinner](spinner.md) -- работа во тек, со непознато траење
- [Toast](toast.md) -- кратка порака што исчезнува сама
- [Timer](timer.md) -- отчукување на секое одредено време, декларирано во јазикот за означување
- [OptionStrip](option-strip.md) -- прекинувачи долж работ на рамката

## Како да направите свој

- [Control](control.md) -- основата на секоја контрола до која стига тастатурата на дијалогот
- [Cluster](cluster.md) -- основата на полињата за избор и радио копчињата
- [Widget](widget.md) -- основата на navkit за сè што е на екранот
- [Tooltip](tooltip.md) -- советот прикажан над виџетот
