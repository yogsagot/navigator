<!-- source: 89d12b181222 -->
# Вітрына віджэтаў

Кожны віджэт, агульны для navkit і navml, па старонцы на кожны: як ён выглядае, як абвясціць яго ў `.nml`, як
пабудаваць яго ў Python, і яго ўласцівасці, падзеі і клавішы. Малюнкі намаляваныя з уласнага прыкладу на Python
кожнай старонкі, у тэме Navigator па змаўчанні, скрыптам `tools/widget_shots.py`.

Каб зразумець, як усё гэта складаецца разам, спачатку прачытайце
[Дыялогі і элементы кіравання](../09-dialogs-and-controls.md) і [Віджэты з Python](../11-widgets-from-python.md).

## Тэкст і кнопкі

- [StaticText](static-text.md) -- тэкст, які ніколі не атрымлівае фокус, з пераносам радкоў або без
- [Label](label.md) -- подпіс, вылучаная літара якога перадае фокус іншаму элементу кіравання
- [Button](button.md) -- кнопка: каманда або пстрычка, якую трэба апрацаваць
- [ButtonRow](button-row.md) -- уласныя кнопкі дыялогу, выраўнаваныя па цэнтры ў радзе

## Увод

- [InputLine](input-line.md) -- адзін радок тэксту, які можна рэдагаваць
- [Field](field.md) -- подпіс, радок уводу і кнопка гісторыі ў адным радзе
- [MaskedLine](masked-line.md) -- радок, які прымае толькі тое, што дазваляе яго маска
- [MaskedField](masked-field.md) -- радок з маскай разам з подпісам
- [HexLine](hex-line.md) -- байты, якія ўводзяцца шаснаццатковымі лічбамі

## Выбар

- [CheckBoxes](check-boxes.md) -- некалькі пераключэнняў «уключана/выключана», адно значэнне з бітаў
- [RadioButtons](radio-buttons.md) -- адзін выбар з некалькіх
- [ChoiceLine](choice-line.md) -- адзін выбар з некалькіх, паказаны ў адным радку
- [ChoiceField](choice-field.md) -- радок выбару разам з подпісам
- [DropDown](drop-down.md) -- спіс, які разгортваецца пад радком
- [ColorSelector](color-selector.md) -- колер тэксту і фону, выбраныя з шаснаццаці

## Спісы і дрэвы

- [ListViewer](list-viewer.md) -- спіс з пракруткай і курсорам
- [TreeView](tree-view.md) -- дрэва, якое адкрывае і закрывае свае галіны
- [HistoryList](history-list.md) -- радкі, уведзеныя раней, і `History` за імі
- [FileList](file-list.md) -- файлы тэчкі для файлавага дыялогу
- [FileDialog](file-dialog.md) -- адкрыць або захаваць файл

## Даты і час

- [DateField](date-field.md) -- дата, якая ўводзіцца па частках, з кнопкай календара
- [DateButton](date-button.md) -- кнопка, якая разгортвае каляндар, і `Calendar` у ёй
- [TimeField](time-field.md) -- час, які ўводзіцца па частках, з кнопкай выбаршчыка
- [TimeButton](time-button.md) -- кнопка, якая разгортвае выбаршчык часу

## Дыялогі і групаванне

- [Modal](modal.md) -- акно ў рамцы, якое забірае клавіятуру, пакуль не закрыецца
- [Dialog](dialog.md) -- мадальнае акно з радам кнопак і адказам
- [GroupBox](group-box.md) -- рамка з подпісам вакол звязаных элементаў кіравання
- [ScrollBar](scroll-bar.md) -- паласа са стрэлкамі і паўзунком
- [TabView](tab-view.md) -- старонкі за ўкладкамі, і `TabPage`, якая з'яўляецца адной з іх
- [TabStrip](tab-strip.md) -- асобны рад укладак

## Кампаноўкі

- [HorizontalLayout](horizontal-layout.md) -- даччыныя віджэты побач
- [VerticalLayout](vertical-layout.md) -- даччыныя віджэты адзін пад адным
- [GridLayout](grid-layout.md) -- даччыныя віджэты ў радках і слупках
- [DockLayout](dock-layout.md) -- даччыныя віджэты, прыстыкаваныя да краёў, адзін запаўняе астатняе
- [StackLayout](stack-layout.md) -- даччыныя віджэты адзін над адным, паказаны адзін
- [Spacer](spacer.md) -- пустое месца, якое расцягвае кампаноўка

## Вокны

- [Desktop](desktop.md) -- пласт, на якім жывуць вокны
- [Window](window.md) -- акно ў рамцы, якое перамяшчаецца, змяняе памер і разгортваецца
- [WindowList](window-list.md) -- адкрытыя вокны спісам
- [WindowStrip](window-strip.md) -- адкрытыя вокны радам укладак
- [WindowManagerDialog](window-manager-dialog.md) -- дыялог, які пералічвае, пераключае і закрывае вокны

## Меню

- [MenuBar](menu-bar.md) -- радок меню, з `SubMenu`, `MenuItem` і `MenuLine`
- [MenuBox](menu-box.md) -- скрынка, якую расчыняе меню
- [PopupMenu](popup-menu.md) -- меню, паказанае дзе заўгодна, якое адказвае выбраным пунктам
- [ContextMenu](context-menu.md) -- меню правай пстрычкі

## Зваротная сувязь і час

- [ProgressBar](progress-bar.md) -- якая частка працы зроблена
- [Spinner](spinner.md) -- ідзе праца невядомай працягласці
- [Toast](toast.md) -- кароткае паведамленне, якое знікае само
- [Timer](timer.md) -- такт праз пэўны час, абвешчаны ў разметцы
- [OptionStrip](option-strip.md) -- пераключэнні ўздоўж краю рамкі

## Як зрабіць свой

- [Control](control.md) -- база кожнага элемента кіравання, да якога даходзіць клавіятура дыялогу
- [Cluster](cluster.md) -- база сцяжкоў і пераключальнікаў
- [Widget](widget.md) -- база navkit для ўсяго, што ёсць на экране
- [Tooltip](tooltip.md) -- падказка, паказаная над віджэтам
