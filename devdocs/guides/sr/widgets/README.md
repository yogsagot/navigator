<!-- source: 89d12b181222 -->
# Излог виџета

Сваки виџет који navkit и navml деле, сваки на својој страници: како изгледа, како се декларише у `.nml`, како се
гради у Python-у и која су његова својства, догађаји и тастери. Слике се исцртавају из сопственог Python примера
сваке странице, у подразумеваној теми програма Navigator, помоћу `tools/widget_shots.py`.

Најпре прочитајте [Дијалози и контроле](../09-dialogs-and-controls.md) и [Виџети из Python-а](../11-widgets-from-python.md)
да бисте видели како се ови делови уклапају.

## Текст и дугмад

- [StaticText](static-text.md) -- текст који никада не добија фокус, преломљен или не
- [Label](label.md) -- натпис чије означено слово даје фокус другој контроли
- [Button](button.md) -- дугме за притискање: наредба или клик који се обрађује
- [ButtonRow](button-row.md) -- сопствена дугмад дијалога, центрирана у реду

## Унос

- [InputLine](input-line.md) -- један ред текста који се може уређивати
- [Field](field.md) -- натпис, ред за унос и дугме историје у једном реду
- [MaskedLine](masked-line.md) -- ред који прихвата само оно што његова маска дозвољава
- [MaskedField](masked-field.md) -- ред са маском и његов натпис
- [HexLine](hex-line.md) -- бајтови откуцани хексадецимално

## Избор

- [CheckBoxes](check-boxes.md) -- неколико прекидача укључено/искључено, једна вредност од битова
- [RadioButtons](radio-buttons.md) -- један избор од неколико
- [ChoiceLine](choice-line.md) -- један избор од неколико, приказан у једном реду
- [ChoiceField](choice-field.md) -- ред избора са својим натписом
- [DropDown](drop-down.md) -- списак који се отвара испод реда
- [ColorSelector](color-selector.md) -- боја слова и боја позадине изабране између шеснаест

## Спискови и стабла

- [ListViewer](list-viewer.md) -- списак који се помера, са курсором
- [TreeView](tree-view.md) -- стабло које отвара и затвара своје гране
- [HistoryList](history-list.md) -- раније откуцани редови и `History` иза њих
- [FileList](file-list.md) -- датотеке једне фасцикле, за дијалог датотека
- [FileDialog](file-dialog.md) -- отварање или чување датотеке

## Датуми и времена

- [DateField](date-field.md) -- датум откуцан по деловима, са дугметом календара
- [DateButton](date-button.md) -- дугме које отвара календар, и `Calendar` у њему
- [TimeField](time-field.md) -- време откуцано по деловима, са дугметом бирача
- [TimeButton](time-button.md) -- дугме које отвара бирач времена

## Дијалози и груписање

- [Modal](modal.md) -- уоквирен оквир који држи тастатуру док се не затвори
- [Dialog](dialog.md) -- модални оквир са редом дугмади и одговором
- [GroupBox](group-box.md) -- оквир са натписом око повезаних контрола
- [ScrollBar](scroll-bar.md) -- трака са стрелицама и ручицом клизача
- [TabView](tab-view.md) -- странице иза језичака, и `TabPage` који је једна од њих
- [TabStrip](tab-strip.md) -- ред језичака сам за себе

## Распореди

- [HorizontalLayout](horizontal-layout.md) -- деца једно поред другог
- [VerticalLayout](vertical-layout.md) -- деца једно испод другог
- [GridLayout](grid-layout.md) -- деца у редовима и колонама
- [DockLayout](dock-layout.md) -- деца прикачена уз ивице, једно испуњава остатак
- [StackLayout](stack-layout.md) -- деца једно преко другог, приказано је једно
- [Spacer](spacer.md) -- празан простор који распоред растеже

## Прозори

- [Desktop](desktop.md) -- слој на коме живе прозори
- [Window](window.md) -- уоквирен прозор који се помера, мења величину и увећава
- [WindowList](window-list.md) -- отворени прозори као списак
- [WindowStrip](window-strip.md) -- отворени прозори као ред језичака
- [WindowManagerDialog](window-manager-dialog.md) -- дијалог који набраја, смењује и затвара прозоре

## Менији

- [MenuBar](menu-bar.md) -- ред менија, са `SubMenu`, `MenuItem` и `MenuLine`
- [MenuBox](menu-box.md) -- оквир који мени спушта
- [PopupMenu](popup-menu.md) -- мени приказан било где који одговара изабраном ставком
- [ContextMenu](context-menu.md) -- мени десног клика

## Повратна информација и време

- [ProgressBar](progress-bar.md) -- колики је део посла урађен
- [Spinner](spinner.md) -- рад у току, непознатог трајања
- [Toast](toast.md) -- кратка порука која сама нестаје
- [Timer](timer.md) -- откуцај с времена на време, декларисан у означавању
- [OptionStrip](option-strip.md) -- прекидачи дуж ивице оквира

## Прављење сопственог виџета

- [Control](control.md) -- основа сваке контроле до које стиже тастатура дијалога
- [Cluster](cluster.md) -- основа поља за потврду и радио дугмади
- [Widget](widget.md) -- основа свега на екрану у navkit-у
- [Tooltip](tooltip.md) -- савет приказан изнад виџета
