<!-- source: 89d12b181222 -->
# ویترین ویجت‌ها

هر ویجتی که navkit و navml به اشتراک می‌گذارند، هر کدام در یک صفحه: چه شکلی دارد، چگونه آن را در `.nml` اعلام کنید، چگونه آن را در Python بسازید، و ویژگی‌ها، رویدادها و کلیدهای آن. تصویرها از نمونهٔ Python خود هر صفحه، با پوستهٔ پیش‌فرض Navigator، به دست `tools/widget_shots.py` رسم می‌شوند.

برای این‌که ببینید این‌ها چگونه با هم جور می‌شوند، نخست [کادرهای گفتگو و کنترل‌ها](../09-dialogs-and-controls.md) و [ویجت‌ها از Python](../11-widgets-from-python.md) را بخوانید.

## متن و دکمه‌ها

- [StaticText](static-text.md) -- متنی که هرگز فوکوس نمی‌گیرد، شکسته‌شده یا نه
- [Label](label.md) -- عنوانی که حرف نشانه‌دارش کنترل دیگری را فوکوس می‌کند
- [Button](button.md) -- یک دکمهٔ فشاری: یک فرمان، یا کلیکی برای گرداندن
- [ButtonRow](button-row.md) -- دکمه‌های خود کادر گفتگو، در یک ردیف در میانه

## ورودی

- [InputLine](input-line.md) -- یک خط متن ویرایش‌پذیر
- [Field](field.md) -- یک عنوان، یک خط ورودی و یک دکمهٔ تاریخچه در یک ردیف
- [MaskedLine](masked-line.md) -- خطی که تنها آنچه نقابش اجازه می‌دهد را می‌پذیرد
- [MaskedField](masked-field.md) -- یک خط نقاب‌دار با عنوانش
- [HexLine](hex-line.md) -- بایت‌هایی که به صورت شانزده‌شانزدهی تایپ می‌شوند

## گزینه‌ها

- [CheckBoxes](check-boxes.md) -- چند کلید روشن/خاموش، یک مقدار از بیت‌ها
- [RadioButtons](radio-buttons.md) -- یک گزینه از میان چند گزینه
- [ChoiceLine](choice-line.md) -- یک گزینه از میان چند گزینه، نشان‌داده‌شده در یک خط
- [ChoiceField](choice-field.md) -- یک خط گزینه با عنوانش
- [DropDown](drop-down.md) -- فهرستی که زیر یک خط باز می‌شود
- [ColorSelector](color-selector.md) -- یک رنگ پیش‌زمینه و یک رنگ پس‌زمینه، برگزیده از میان شانزده رنگ

## فهرست‌ها و درخت‌ها

- [ListViewer](list-viewer.md) -- یک فهرست پیمایشی با مکان‌نما
- [TreeView](tree-view.md) -- درختی که شاخه‌هایش را باز و بسته می‌کند
- [HistoryList](history-list.md) -- خط‌هایی که پیش‌تر تایپ شده‌اند، و `History` پشت آن‌ها
- [FileList](file-list.md) -- فایل‌های یک پوشه، برای یک کادر گفتگوی فایل
- [FileDialog](file-dialog.md) -- باز کردن یا ذخیره کردن یک فایل

## تاریخ‌ها و زمان‌ها

- [DateField](date-field.md) -- تاریخی که بخش به بخش تایپ می‌شود، با یک دکمهٔ تقویم
- [DateButton](date-button.md) -- دکمه‌ای که یک تقویم را باز می‌کند، و `Calendar` درون آن
- [TimeField](time-field.md) -- زمانی که بخش به بخش تایپ می‌شود، با یک دکمهٔ انتخابگر
- [TimeButton](time-button.md) -- دکمه‌ای که یک انتخابگر زمان را باز می‌کند

## کادرهای گفتگو و گروه‌بندی

- [Modal](modal.md) -- یک کادر قاب‌دار که تا بسته شدنش صفحه‌کلید را در دست دارد
- [Dialog](dialog.md) -- یک کادر مودال با یک ردیف دکمه و یک پاسخ
- [GroupBox](group-box.md) -- قابی با عنوان، گرداگرد کنترل‌های وابسته به هم
- [ScrollBar](scroll-bar.md) -- نواری با پیکان‌ها و یک دستگیره
- [TabView](tab-view.md) -- صفحه‌هایی پشت زبانه‌ها، و `TabPage` که یکی از آن‌هاست
- [TabStrip](tab-strip.md) -- یک ردیف زبانه به تنهایی

## چیدمان‌ها

- [HorizontalLayout](horizontal-layout.md) -- فرزندان کنار هم
- [VerticalLayout](vertical-layout.md) -- فرزندان یکی زیر دیگری
- [GridLayout](grid-layout.md) -- فرزندان در ردیف‌ها و ستون‌ها
- [DockLayout](dock-layout.md) -- فرزندان چسبیده به لبه‌ها، یکی پرکنندهٔ باقی
- [StackLayout](stack-layout.md) -- فرزندان روی هم، یکی نشان‌داده‌شده
- [Spacer](spacer.md) -- فضای خالی که یک چیدمان آن را می‌کشد

## پنجره‌ها

- [Desktop](desktop.md) -- لایه‌ای که پنجره‌ها روی آن زندگی می‌کنند
- [Window](window.md) -- پنجره‌ای قاب‌دار که جابه‌جا، تغییر اندازه و بزرگ‌نمایی می‌شود
- [WindowList](window-list.md) -- پنجره‌های باز به صورت یک فهرست
- [WindowStrip](window-strip.md) -- پنجره‌های باز به صورت یک ردیف زبانه
- [WindowManagerDialog](window-manager-dialog.md) -- کادر گفتگویی که پنجره‌ها را فهرست می‌کند، میانشان جابه‌جا می‌شود و آن‌ها را می‌بندد

## منوها

- [MenuBar](menu-bar.md) -- ردیف منوها، با `SubMenu`، `MenuItem` و `MenuLine`
- [MenuBox](menu-box.md) -- جعبه‌ای که یک منو باز می‌کند
- [PopupMenu](popup-menu.md) -- منویی که هر جا نشان داده می‌شود و گزینهٔ برگزیده را پاسخ می‌دهد
- [ContextMenu](context-menu.md) -- منوی کلیک راست

## بازخورد و زمان

- [ProgressBar](progress-bar.md) -- چه اندازه از یک کار انجام شده است
- [Spinner](spinner.md) -- کاری در جریان، با طولی نامعلوم
- [Toast](toast.md) -- پیامی کوتاه که خودش از میان می‌رود
- [Timer](timer.md) -- یک تیک هر چند گاه، اعلام‌شده در نشانه‌گذاری
- [OptionStrip](option-strip.md) -- کلیدهایی در امتداد لبهٔ یک قاب

## ساختن ویجت خودتان

- [Control](control.md) -- پایهٔ هر کنترلی که صفحه‌کلید کادر گفتگو به آن می‌رسد
- [Cluster](cluster.md) -- پایهٔ جعبه‌های انتخاب و دکمه‌های رادیویی
- [Widget](widget.md) -- پایهٔ navkit برای هر چیزی روی صفحه
- [Tooltip](tooltip.md) -- راهنمایی که روی یک ویجت نشان داده می‌شود
