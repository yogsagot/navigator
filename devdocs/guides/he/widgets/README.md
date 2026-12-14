<!-- source: 89d12b181222 -->
# תצוגת הווידג'טים

כל ווידג'ט ש-navkit ו-navml חולקות, עמוד לכל אחד: איך הוא נראה, איך מצהירים עליו ב-`.nml`, איך בונים אותו ב-Python, והמאפיינים, האירועים והמקשים שלו. התמונות מצוירות מדוגמת ה-Python של כל עמוד, בערכת הצבעים של Navigator כברירת מחדל, בידי `tools/widget_shots.py`.

קראו קודם את [תיבות דו-שיח ופקדים](../09-dialogs-and-controls.md) ואת [ווידג'טים מ-Python](../11-widgets-from-python.md) כדי להבין איך כל אלה משתלבים.

## טקסט וכפתורים

- [StaticText](static-text.md) -- טקסט שלעולם אינו מקבל מיקוד, עם גלישת שורות או בלעדיה
- [Label](label.md) -- כותרת שהאות המסומנת בה מעבירה את המיקוד לפקד אחר
- [Button](button.md) -- כפתור לחיצה: פקודה, או לחיצה לטפל בה
- [ButtonRow](button-row.md) -- הכפתורים של תיבת דו-שיח עצמה, ממורכזים בשורה

## קלט

- [InputLine](input-line.md) -- שורה אחת של טקסט שניתן לערוך
- [Field](field.md) -- כותרת, שורת קלט וכפתור היסטוריה בשורה אחת
- [MaskedLine](masked-line.md) -- שורה שמקבלת רק את מה שהמסכה שלה מתירה
- [MaskedField](masked-field.md) -- שורה עם מסכה והכותרת שלה
- [HexLine](hex-line.md) -- בתים שמוקלדים בהקסדצימלי

## בחירות

- [CheckBoxes](check-boxes.md) -- כמה מתגי הפעלה/כיבוי, ערך אחד של סיביות
- [RadioButtons](radio-buttons.md) -- בחירה אחת מתוך כמה
- [ChoiceLine](choice-line.md) -- בחירה אחת מתוך כמה, מוצגת בשורה אחת
- [ChoiceField](choice-field.md) -- שורת בחירה עם הכותרת שלה
- [DropDown](drop-down.md) -- רשימה שנפתחת מתחת לשורה
- [ColorSelector](color-selector.md) -- צבע חזית וצבע רקע שנבחרים מתוך השישה-עשר

## רשימות ועצים

- [ListViewer](list-viewer.md) -- רשימה נגללת עם סמן
- [TreeView](tree-view.md) -- עץ שפותח וסוגר את הענפים שלו
- [HistoryList](history-list.md) -- השורות שהוקלדו קודם, וה-`History` שמאחוריהן
- [FileList](file-list.md) -- הקבצים של תיקייה, עבור תיבת דו-שיח לקבצים
- [FileDialog](file-dialog.md) -- פתיחה או שמירה של קובץ

## תאריכים ושעות

- [DateField](date-field.md) -- תאריך שמוקלד בחלקיו, עם כפתור לוח שנה
- [DateButton](date-button.md) -- כפתור שפותח לוח שנה, וה-`Calendar` שבתוכו
- [TimeField](time-field.md) -- שעה שמוקלדת בחלקיה, עם כפתור בורר
- [TimeButton](time-button.md) -- כפתור שפותח בורר שעה

## תיבות דו-שיח וקיבוץ

- [Modal](modal.md) -- תיבה ממוסגרת שלוקחת את המקלדת עד שהיא נסגרת
- [Dialog](dialog.md) -- תיבה מודאלית עם שורת כפתורים ותשובה
- [GroupBox](group-box.md) -- מסגרת עם כותרת סביב פקדים קשורים
- [ScrollBar](scroll-bar.md) -- פס עם חצים ואגודל
- [TabView](tab-view.md) -- דפים מאחורי לשוניות, וה-`TabPage` שהוא אחד מהם
- [TabStrip](tab-strip.md) -- שורת לשוניות לבדה

## פריסות

- [HorizontalLayout](horizontal-layout.md) -- ילדים זה לצד זה
- [VerticalLayout](vertical-layout.md) -- ילדים זה מתחת לזה
- [GridLayout](grid-layout.md) -- ילדים בשורות ובעמודות
- [DockLayout](dock-layout.md) -- ילדים מעוגנים לקצוות, ואחד ממלא את השאר
- [StackLayout](stack-layout.md) -- ילדים זה על גבי זה, אחד מוצג
- [Spacer](spacer.md) -- מקום ריק שפריסה מותחת

## חלונות

- [Desktop](desktop.md) -- השכבה שהחלונות חיים עליה
- [Window](window.md) -- חלון ממוסגר שזז, משנה גודל ומוגדל
- [WindowList](window-list.md) -- החלונות הפתוחים כרשימה
- [WindowStrip](window-strip.md) -- החלונות הפתוחים כשורת לשוניות
- [WindowManagerDialog](window-manager-dialog.md) -- תיבת הדו-שיח שמציגה, מחליפה וסוגרת חלונות

## תפריטים

- [MenuBar](menu-bar.md) -- שורת התפריטים, עם `SubMenu`, `MenuItem` ו-`MenuLine`
- [MenuBox](menu-box.md) -- התיבה שתפריט פותח
- [PopupMenu](popup-menu.md) -- תפריט שמוצג בכל מקום ועונה את הפריט שנבחר
- [ContextMenu](context-menu.md) -- תפריט הלחיצה הימנית

## משוב וזמן

- [ProgressBar](progress-bar.md) -- כמה מעבודה כבר נעשה
- [Spinner](spinner.md) -- עבודה מתבצעת, באורך לא ידוע
- [Toast](toast.md) -- הודעה קצרה שנעלמת מעצמה
- [Timer](timer.md) -- תקתוק מדי פעם, שמוצהר בסימון
- [OptionStrip](option-strip.md) -- מתגים לאורך קצה של מסגרת

## לבנות משלכם

- [Control](control.md) -- הבסיס של כל פקד שהמקלדת של תיבת דו-שיח מגיעה אליו
- [Cluster](cluster.md) -- הבסיס של תיבות סימון ולחצני בחירה
- [Widget](widget.md) -- הבסיס של navkit לכל מה שעל המסך
- [Tooltip](tooltip.md) -- הרמז שמוצג מעל ווידג'ט
