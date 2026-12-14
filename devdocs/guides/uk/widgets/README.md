<!-- source: 89d12b181222 -->
# Вітрина віджетів

Кожен віджет, спільний для navkit і navml, по сторінці на кожен: як він виглядає, як оголосити його в `.nml`, як
побудувати його на Python, а також його властивості, події та клавіші. Зображення малює `tools/widget_shots.py` з
власного прикладу на Python кожної сторінки, у типовій темі Navigator.

Спершу прочитайте [Діалоги та елементи керування](../09-dialogs-and-controls.md) і
[Віджети з Python](../11-widgets-from-python.md), щоб зрозуміти, як усе це поєднується.

## Текст і кнопки

- [StaticText](static-text.md) -- текст, який ніколи не отримує фокус, з перенесенням рядків чи без
- [Label](label.md) -- надпис, позначена літера якого передає фокус іншому елементу керування
- [Button](button.md) -- кнопка: команда або клацання, яке треба обробити
- [ButtonRow](button-row.md) -- власні кнопки діалогу, вирівняні по центру в ряд

## Введення

- [InputLine](input-line.md) -- один рядок тексту, який можна редагувати
- [Field](field.md) -- надпис, рядок введення і кнопка історії в один ряд
- [MaskedLine](masked-line.md) -- рядок, що приймає лише те, що дозволяє його маска
- [MaskedField](masked-field.md) -- рядок із маскою разом із надписом
- [HexLine](hex-line.md) -- байти, що вводяться в шістнадцятковому вигляді

## Вибір

- [CheckBoxes](check-boxes.md) -- кілька перемикачів увімк./вимк., одне значення з бітів
- [RadioButtons](radio-buttons.md) -- один варіант із кількох
- [ChoiceLine](choice-line.md) -- один варіант із кількох, показаний в одному рядку
- [ChoiceField](choice-field.md) -- рядок вибору разом із надписом
- [DropDown](drop-down.md) -- список, що розгортається під рядком
- [ColorSelector](color-selector.md) -- колір тексту й колір тла, вибрані із шістнадцяти

## Списки й дерева

- [ListViewer](list-viewer.md) -- список, що прокручується, з курсором
- [TreeView](tree-view.md) -- дерево, що розгортає й згортає свої гілки
- [HistoryList](history-list.md) -- рядки, введені раніше, і `History` за ними
- [FileList](file-list.md) -- файли каталогу для файлового діалогу
- [FileDialog](file-dialog.md) -- відкриття або збереження файлу

## Дати й час

- [DateField](date-field.md) -- дата, що вводиться частинами, із кнопкою календаря
- [DateButton](date-button.md) -- кнопка, що розгортає календар, і `Calendar` у ньому
- [TimeField](time-field.md) -- час, що вводиться частинами, із кнопкою вибору
- [TimeButton](time-button.md) -- кнопка, що розгортає вибір часу

## Діалоги та групування

- [Modal](modal.md) -- рамка, що забирає клавіатуру, доки не закриється
- [Dialog](dialog.md) -- модальне вікно з рядом кнопок і відповіддю
- [GroupBox](group-box.md) -- рамка з надписом навколо пов'язаних елементів керування
- [ScrollBar](scroll-bar.md) -- смуга зі стрілками й повзунком
- [TabView](tab-view.md) -- сторінки за вкладками і `TabPage`, що є однією з них
- [TabStrip](tab-strip.md) -- ряд вкладок сам по собі

## Компонування

- [HorizontalLayout](horizontal-layout.md) -- дочірні віджети поруч
- [VerticalLayout](vertical-layout.md) -- дочірні віджети один під одним
- [GridLayout](grid-layout.md) -- дочірні віджети в рядках і стовпцях
- [DockLayout](dock-layout.md) -- дочірні віджети, пристиковані до країв, і один, що заповнює решту
- [StackLayout](stack-layout.md) -- дочірні віджети один над одним, показано один
- [Spacer](spacer.md) -- порожнє місце, яке розтягує компонування

## Вікна

- [Desktop](desktop.md) -- шар, на якому живуть вікна
- [Window](window.md) -- вікно в рамці, яке переміщується, змінює розмір і розгортається
- [WindowList](window-list.md) -- відкриті вікна у вигляді списку
- [WindowStrip](window-strip.md) -- відкриті вікна у вигляді ряду вкладок
- [WindowManagerDialog](window-manager-dialog.md) -- діалог, що показує список вікон, перемикає та закриває їх

## Меню

- [MenuBar](menu-bar.md) -- рядок меню із `SubMenu`, `MenuItem` і `MenuLine`
- [MenuBox](menu-box.md) -- вікно, яке розгортає меню
- [PopupMenu](popup-menu.md) -- меню, показане будь-де, яке повертає вибраний пункт
- [ContextMenu](context-menu.md) -- меню на клацання правою кнопкою миші

## Зворотний зв'язок і час

- [ProgressBar](progress-bar.md) -- яку частину роботи виконано
- [Spinner](spinner.md) -- робота триває, тривалість невідома
- [Toast](toast.md) -- коротке повідомлення, яке зникає саме
- [Timer](timer.md) -- такт що певний час, оголошений у розмітці
- [OptionStrip](option-strip.md) -- перемикачі вздовж краю рамки

## Як побудувати власний

- [Control](control.md) -- основа кожного елемента керування, до якого доходить клавіатура діалогу
- [Cluster](cluster.md) -- основа прапорців і перемикачів
- [Widget](widget.md) -- основа navkit для всього, що є на екрані
- [Tooltip](tooltip.md) -- підказка, показана над віджетом
