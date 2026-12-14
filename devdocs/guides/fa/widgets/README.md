<!-- source: 89d12b181222 -->
# ویترین ویجت‌ها

هر ویجتی که navkit و navml مشترک دارند، هر کدام در یک صفحه: ظاهرش، نحوهٔ اعلام آن در `.nml`، نحوهٔ ساختنش در
Python، و ویژگی‌ها، رویدادها و کلیدهای آن. تصویرها را `tools/widget_shots.py` از مثال Python خود هر صفحه، با پوستهٔ
پیش‌فرض Navigator، رسم می‌کند.

برای اینکه ببینید این‌ها چگونه کنار هم قرار می‌گیرند، نخست [کادرهای گفتگو و کنترل‌ها](../09-dialogs-and-controls.md)
و [ویجت‌ها از Python](../11-widgets-from-python.md) را بخوانید.

## متن و دکمه‌ها

- [StaticText](static-text.md) -- متنی که هرگز فوکوس نمی‌گیرد، شکسته‌شده یا نه
- [Label](label.md) -- عنوانی که حرف برجسته‌اش کنترل دیگری را فوکوس می‌دهد
- [Button](button.md) -- یک دکمهٔ فشاری: یک فرمان، یا کلیکی برای گرداندن
- [ButtonRow](button-row.md) -- دکمه‌های خود کادر گفتگو، در وسط یک ردیف

## ورودی

- [InputLine](input-line.md) -- یک خط متن ویرایش‌پذیر
- [Field](field.md) -- یک عنوان، یک خط ورودی و یک دکمهٔ تاریخچه در یک ردیف
- [MaskedLine](masked-line.md) -- خطی که فقط آنچه الگو (mask) اجازه می‌دهد را می‌پذیرد
- [MaskedField](masked-field.md) -- یک خط الگودار با عنوانش
- [HexLine](hex-line.md) -- بایت‌هایی که به صورت شانزده‌شانزدهی تایپ می‌شوند

## گزینه‌ها

- [CheckBoxes](check-boxes.md) -- چند کلید روشن/خاموش، یک مقدار از بیت‌ها
- [RadioButtons](radio-buttons.md) -- یک انتخاب از میان چند گزینه
- [ChoiceLine](choice-line.md) -- یک انتخاب از میان چند گزینه، نمایش‌داده‌شده در یک خط
- [ChoiceField](choice-field.md) -- یک خط انتخاب با عنوانش
- [DropDown](drop-down.md) -- فهرستی که زیر یک خط باز می‌شود
- [ColorSelector](color-selector.md) -- رنگ پیش‌زمینه و پس‌زمینه، برگزیده از میان شانزده رنگ

## فهرست‌ها و درخت‌ها

- [ListViewer](list-viewer.md) -- فهرستی پیمایش‌پذیر با مکان‌نما
- [TreeView](tree-view.md) -- درختی که شاخه‌هایش را باز و بسته می‌کند
- [HistoryList](history-list.md) -- خط‌هایی که پیش‌تر تایپ شده‌اند، و `History` پشت آن‌ها
- [FileList](file-list.md) -- فایل‌های یک پوشه، برای کادر گفتگوی فایل
- [FileDialog](file-dialog.md) -- باز کردن یا ذخیرهٔ یک فایل

## تاریخ‌ها و زمان‌ها

- [DateField](date-field.md) -- تاریخی که بخش به بخش تایپ می‌شود، با یک دکمهٔ تقویم
- [DateButton](date-button.md) -- دکمه‌ای که یک تقویم باز می‌کند، و `Calendar` درون آن
- [TimeField](time-field.md) -- زمانی که بخش به بخش تایپ می‌شود، با یک دکمهٔ انتخابگر
- [TimeButton](time-button.md) -- دکمه‌ای که یک انتخابگر زمان باز می‌کند

## کادرهای گفتگو و گروه‌بندی

- [Modal](modal.md) -- کادری قاب‌دار که تا بسته نشود صفحه‌کلید را در اختیار دارد
- [Dialog](dialog.md) -- یک کادر مودال با ردیفی از دکمه‌ها و یک پاسخ
- [GroupBox](group-box.md) -- قابی با عنوان، دور کنترل‌های مرتبط
- [ScrollBar](scroll-bar.md) -- نواری با پیکان‌ها و یک دستگیره (thumb)
- [TabView](tab-view.md) -- صفحه‌هایی پشت زبانه‌ها، و `TabPage` که یکی از آن‌هاست
- [TabStrip](tab-strip.md) -- ردیفی از زبانه‌ها به‌تنهایی

## چیدمان‌ها

- [HorizontalLayout](horizontal-layout.md) -- فرزندان کنار هم
- [VerticalLayout](vertical-layout.md) -- فرزندان زیر یکدیگر
- [GridLayout](grid-layout.md) -- فرزندان در ردیف‌ها و ستون‌ها
- [DockLayout](dock-layout.md) -- فرزندانی چسبیده به لبه‌ها، که یکی باقی‌مانده را پر می‌کند
- [StackLayout](stack-layout.md) -- فرزندان روی هم، که یکی نمایش داده می‌شود
- [Spacer](spacer.md) -- فضای خالی که چیدمان آن را می‌کشد

## پنجره‌ها

- [Desktop](desktop.md) -- لایه‌ای که پنجره‌ها روی آن قرار دارند
- [Window](window.md) -- پنجره‌ای قاب‌دار که جابه‌جا می‌شود، اندازه‌اش تغییر می‌کند و بزرگ‌نمایی می‌شود
- [WindowList](window-list.md) -- پنجره‌های باز به صورت فهرست
- [WindowStrip](window-strip.md) -- پنجره‌های باز به صورت ردیفی از زبانه‌ها
- [WindowManagerDialog](window-manager-dialog.md) -- کادر گفتگویی که پنجره‌ها را فهرست می‌کند، میانشان جابه‌جا می‌شود و آن‌ها را می‌بندد

## منوها

- [MenuBar](menu-bar.md) -- ردیف منوها، با `SubMenu`، `MenuItem` و `MenuLine`
- [MenuBox](menu-box.md) -- جعبه‌ای که یک منو باز می‌کند
- [PopupMenu](popup-menu.md) -- منویی که هر جا نمایش داده می‌شود و گزینهٔ برگزیده را پاسخ می‌دهد
- [ContextMenu](context-menu.md) -- منوی کلیک راست

## بازخورد و زمان

- [ProgressBar](progress-bar.md) -- چه اندازه از یک کار انجام شده است
- [Spinner](spinner.md) -- کاری در جریان، با طول نامعلوم
- [Toast](toast.md) -- پیامی کوتاه که خودبه‌خود می‌رود
- [Timer](timer.md) -- تیکی در هر چند گاه، اعلام‌شده در نشانه‌گذاری
- [OptionStrip](option-strip.md) -- کلیدهایی در امتداد لبهٔ یک قاب

## ساختن ویجت خودتان

- [Control](control.md) -- پایهٔ هر کنترلی که صفحه‌کلید کادر گفتگو به آن می‌رسد
- [Cluster](cluster.md) -- پایهٔ جعبه‌های انتخاب و دکمه‌های رادیویی
- [Widget](widget.md) -- پایهٔ navkit برای هر چیزی که روی صفحه است
- [Tooltip](tooltip.md) -- راهنمایی‌ای که روی یک ویجت نمایش داده می‌شود
