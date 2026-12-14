<!-- source: 89d12b181222 -->
# معرض الويدجتات

كل ويدجت يتشاركه navkit وnavml، لكل منه صفحة: كيف يبدو، وكيف يُصرَّح به في `.nml`، وكيف يُبنى في Python، وخصائصه وأحداثه ومفاتيحه. ترسم `tools/widget_shots.py` الصور من مثال Python الخاص بكل صفحة، بسمة Navigator الافتراضية.

اقرأ [مربعات الحوار وعناصر التحكم](../09-dialogs-and-controls.md) و[الويدجتات من Python](../11-widgets-from-python.md) أولا لتعرف كيف يتلاءم بعضها مع بعض.

## النص والأزرار

- [StaticText](static-text.md) -- نص لا يأخذ التركيز أبدا، ملتف أو غير ملتف
- [Label](label.md) -- عنوان يضع حرفُه المعلَّم التركيزَ على عنصر تحكم آخر
- [Button](button.md) -- زر ضغط: أمر، أو نقرة تُعالَج
- [ButtonRow](button-row.md) -- أزرار مربع الحوار نفسه، في صف في الوسط

## الإدخال

- [InputLine](input-line.md) -- سطر واحد من النص القابل للتحرير
- [Field](field.md) -- عنوان وسطر إدخال وزر سجلّ في صف واحد
- [MaskedLine](masked-line.md) -- سطر لا يقبل إلا ما يسمح به قناعه
- [MaskedField](masked-field.md) -- سطر بقناع مع عنوانه
- [HexLine](hex-line.md) -- بايتات تُكتب بالست عشري

## الخيارات

- [CheckBoxes](check-boxes.md) -- عدة مفاتيح تشغيل وإيقاف، قيمة واحدة من البتات
- [RadioButtons](radio-buttons.md) -- خيار واحد من عدة
- [ChoiceLine](choice-line.md) -- خيار واحد من عدة، معروض في سطر واحد
- [ChoiceField](choice-field.md) -- سطر خيار مع عنوانه
- [DropDown](drop-down.md) -- قائمة تنسدل تحت سطر
- [ColorSelector](color-selector.md) -- لون أمامي ولون خلفية يُختاران من الستة عشر

## القوائم والأشجار

- [ListViewer](list-viewer.md) -- قائمة قابلة للتمرير فيها مؤشر
- [TreeView](tree-view.md) -- شجرة تفتح فروعها وتغلقها
- [HistoryList](history-list.md) -- الأسطر المكتوبة من قبل، و`History` الذي خلفها
- [FileList](file-list.md) -- ملفات مجلد، لمربع حوار الملفات
- [FileDialog](file-dialog.md) -- فتح ملف أو حفظه

## التواريخ والأوقات

- [DateField](date-field.md) -- تاريخ يُكتب بأجزائه، مع زر تقويم
- [DateButton](date-button.md) -- زر يُسقط تقويما، و`Calendar` الذي فيه
- [TimeField](time-field.md) -- وقت يُكتب بأجزائه، مع زر منتقٍ
- [TimeButton](time-button.md) -- زر يُسقط منتقي وقت

## مربعات الحوار والتجميع

- [Modal](modal.md) -- مربع مؤطَّر يأخذ لوحة المفاتيح حتى يُغلق
- [Dialog](dialog.md) -- مربع مشروط فيه صف من الأزرار ويعيد إجابة
- [GroupBox](group-box.md) -- إطار بعنوان حول عناصر تحكم مترابطة
- [ScrollBar](scroll-bar.md) -- شريط فيه أسهم ومقبض
- [TabView](tab-view.md) -- صفحات خلف ألسنة، و`TabPage` الذي هو إحداها
- [TabStrip](tab-strip.md) -- صف من الألسنة وحده

## التخطيطات

- [HorizontalLayout](horizontal-layout.md) -- أبناء جنبا إلى جنب
- [VerticalLayout](vertical-layout.md) -- أبناء بعضهم تحت بعض
- [GridLayout](grid-layout.md) -- أبناء في صفوف وأعمدة
- [DockLayout](dock-layout.md) -- أبناء ملتصقون بالحواف، وواحد يملأ الباقي
- [StackLayout](stack-layout.md) -- أبناء بعضهم فوق بعض، يُعرض واحد منهم
- [Spacer](spacer.md) -- فراغ يمدّه التخطيط

## النوافذ

- [Desktop](desktop.md) -- الطبقة التي تعيش عليها النوافذ
- [Window](window.md) -- نافذة مؤطَّرة تتحرك ويتغير حجمها وتُكبَّر
- [WindowList](window-list.md) -- النوافذ المفتوحة على هيئة قائمة
- [WindowStrip](window-strip.md) -- النوافذ المفتوحة على هيئة صف من الألسنة
- [WindowManagerDialog](window-manager-dialog.md) -- مربع الحوار الذي يسرد النوافذ ويبدّل بينها ويغلقها

## القوائم

- [MenuBar](menu-bar.md) -- صف القوائم، مع `SubMenu` و`MenuItem` و`MenuLine`
- [MenuBox](menu-box.md) -- المربع الذي تُسقطه القائمة
- [PopupMenu](popup-menu.md) -- قائمة تُعرض في أي مكان وتجيب بالعنصر المختار
- [ContextMenu](context-menu.md) -- قائمة النقر بالزر الأيمن

## الإفادة والوقت

- [ProgressBar](progress-bar.md) -- كم أُنجز من عمل
- [Spinner](spinner.md) -- عمل جارٍ، مجهول المدة
- [Toast](toast.md) -- رسالة قصيرة تختفي من تلقاء نفسها
- [Timer](timer.md) -- نبضة كل حين، مصرَّح بها في الترميز
- [OptionStrip](option-strip.md) -- مفاتيح تبديل على امتداد حافة إطار

## بناء ويدجتاتك الخاصة

- [Control](control.md) -- أساس كل عنصر تحكم تصل إليه لوحة مفاتيح مربع الحوار
- [Cluster](cluster.md) -- أساس مربعات الاختيار وأزرار الاختيار
- [Widget](widget.md) -- أساس كل ما على الشاشة في navkit
- [Tooltip](tooltip.md) -- التلميح المعروض فوق ويدجت
