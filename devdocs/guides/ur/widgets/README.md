<!-- source: 89d12b181222 -->
# ویجٹ شوروم

ہر وہ ویجٹ جو navkit اور navml میں مشترک ہے، ہر ایک کا ایک صفحہ: وہ کیسا دکھتا ہے، اسے `.nml` میں کیسے ڈکلیئر کیا جاتا ہے، اسے Python میں کیسے بنایا جاتا ہے، اور اس کی پراپرٹیز، ایونٹس اور کلیدیں۔ تصویریں ہر صفحے کی اپنی Python مثال سے، Navigator کی ڈیفالٹ تھیم میں، `tools/widget_shots.py` کے ذریعے ڈرا کی جاتی ہیں۔

یہ سب آپس میں کیسے جڑتے ہیں، اس کے لیے پہلے [ڈائیلاگ باکس اور کنٹرول](../09-dialogs-and-controls.md) اور [Python سے ویجٹس](../11-widgets-from-python.md) پڑھیں۔

## متن اور بٹن

- [StaticText](static-text.md) -- متن جو کبھی فوکس نہیں ہوتا، لپیٹا ہوا یا نہیں
- [Label](label.md) -- ایک کیپشن جس کا نشان زدہ حرف کسی دوسرے کنٹرول کو فوکس دیتا ہے
- [Button](button.md) -- دبانے والا بٹن: ایک کمانڈ، یا ہینڈل کرنے کے لیے ایک کلک
- [ButtonRow](button-row.md) -- ڈائیلاگ باکس کے اپنے بٹن، ایک قطار میں درمیان میں

## ان پٹ

- [InputLine](input-line.md) -- قابلِ ترمیم متن کی ایک لائن
- [Field](field.md) -- ایک قطار میں کیپشن، ان پٹ لائن اور ہسٹری بٹن
- [MaskedLine](masked-line.md) -- ایک لائن جو صرف وہی لیتی ہے جس کی اس کا ماسک اجازت دے
- [MaskedField](masked-field.md) -- کیپشن کے ساتھ ایک ماسک والی لائن
- [HexLine](hex-line.md) -- ہیکسا ڈیسیمل میں ٹائپ کیے گئے بائٹس

## انتخاب

- [CheckBoxes](check-boxes.md) -- کئی آن/آف سوئچ، بٹس کی ایک ویلیو
- [RadioButtons](radio-buttons.md) -- کئی میں سے ایک انتخاب
- [ChoiceLine](choice-line.md) -- کئی میں سے ایک انتخاب، ایک لائن پر دکھایا گیا
- [ChoiceField](choice-field.md) -- کیپشن کے ساتھ ایک انتخابی لائن
- [DropDown](drop-down.md) -- ایک فہرست جو کسی لائن کے نیچے کھلتی ہے
- [ColorSelector](color-selector.md) -- سولہ میں سے چنا گیا ایک پیش منظر اور پس منظر کا رنگ

## فہرستیں اور درخت

- [ListViewer](list-viewer.md) -- کرسر والی ایک اسکرول ہونے والی فہرست
- [TreeView](tree-view.md) -- ایک درخت جو اپنی شاخیں کھولتا اور بند کرتا ہے
- [HistoryList](history-list.md) -- پہلے ٹائپ کی گئی لائنیں، اور ان کے پیچھے `History`
- [FileList](file-list.md) -- فائل ڈائیلاگ باکس کے لیے کسی ڈائریکٹری کی فائلیں
- [FileDialog](file-dialog.md) -- فائل کھولنا یا محفوظ کرنا

## تاریخیں اور اوقات

- [DateField](date-field.md) -- حصوں میں ٹائپ کی گئی تاریخ، کیلنڈر بٹن کے ساتھ
- [DateButton](date-button.md) -- ایک بٹن جو کیلنڈر کھولتا ہے، اور اس کے اندر کا `Calendar`
- [TimeField](time-field.md) -- حصوں میں ٹائپ کیا گیا وقت، پکر (picker) بٹن کے ساتھ
- [TimeButton](time-button.md) -- ایک بٹن جو وقت کا پکر کھولتا ہے

## ڈائیلاگ باکس اور گروپ بندی

- [Modal](modal.md) -- فریم والا باکس جو بند ہونے تک کی بورڈ اپنے پاس رکھتا ہے
- [Dialog](dialog.md) -- بٹنوں کی ایک قطار اور ایک جواب والا موڈل
- [GroupBox](group-box.md) -- متعلقہ کنٹرولز کے گرد کیپشن والا ایک فریم
- [ScrollBar](scroll-bar.md) -- تیروں اور ایک تھمب (اسکرول بار کا سرکنے والا حصہ) والی پٹی
- [TabView](tab-view.md) -- ٹیبز کے پیچھے صفحات، اور `TabPage` جو ان میں سے ایک ہے
- [TabStrip](tab-strip.md) -- اکیلی ٹیبز کی ایک قطار

## لے آؤٹس

- [HorizontalLayout](horizontal-layout.md) -- چائلڈز ساتھ ساتھ
- [VerticalLayout](vertical-layout.md) -- چائلڈز ایک کے نیچے ایک
- [GridLayout](grid-layout.md) -- چائلڈز قطاروں اور کالموں میں
- [DockLayout](dock-layout.md) -- چائلڈز کناروں سے جڑے ہوئے، ایک باقی جگہ بھرتا ہے
- [StackLayout](stack-layout.md) -- چائلڈز ایک دوسرے کے اوپر، ایک دکھایا جاتا ہے
- [Spacer](spacer.md) -- خالی جگہ جسے لے آؤٹ پھیلاتا ہے

## ونڈوز

- [Desktop](desktop.md) -- وہ پرت جس پر ونڈوز رہتی ہیں
- [Window](window.md) -- فریم والی ونڈو جو حرکت کرتی ہے، سائز بدلتی ہے اور بڑی ہوتی ہے
- [WindowList](window-list.md) -- کھلی ونڈوز ایک فہرست کی صورت میں
- [WindowStrip](window-strip.md) -- کھلی ونڈوز ٹیبز کی ایک قطار کی صورت میں
- [WindowManagerDialog](window-manager-dialog.md) -- وہ ڈائیلاگ باکس جو ونڈوز کی فہرست دکھاتا، ان میں بدلتا اور انہیں بند کرتا ہے

## مینو

- [MenuBar](menu-bar.md) -- مینوز کی قطار، `SubMenu`، `MenuItem` اور `MenuLine` کے ساتھ
- [MenuBox](menu-box.md) -- وہ باکس جو مینو نیچے کھولتا ہے
- [PopupMenu](popup-menu.md) -- کہیں بھی دکھایا جانے والا مینو جو چنا گیا آئٹم جواب میں دیتا ہے
- [ContextMenu](context-menu.md) -- دائیں کلک کا مینو

## فیڈ بیک اور وقت

- [ProgressBar](progress-bar.md) -- کسی کام کا کتنا حصہ ہو چکا ہے
- [Spinner](spinner.md) -- جاری کام، جس کی طوالت معلوم نہیں
- [Toast](toast.md) -- ایک مختصر پیغام جو خود ہی غائب ہو جاتا ہے
- [Timer](timer.md) -- وقفے وقفے سے ایک ٹک، مارک اپ میں ڈکلیئر کیا گیا
- [OptionStrip](option-strip.md) -- فریم کے کنارے کے ساتھ سوئچ

## اپنا ویجٹ بنانا

- [Control](control.md) -- ہر اس کنٹرول کی بیس کلاس جس تک ڈائیلاگ باکس کا کی بورڈ پہنچتا ہے
- [Cluster](cluster.md) -- چیک باکسز اور ریڈیو بٹنوں کی بیس کلاس
- [Widget](widget.md) -- اسکرین پر موجود ہر چیز کی navkit والی بیس کلاس
- [Tooltip](tooltip.md) -- کسی ویجٹ کے اوپر دکھایا جانے والا ہنٹ
