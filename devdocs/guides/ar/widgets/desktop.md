<!-- source: 1c0cf3dcafd1 -->
# Desktop

الطبقة التي تعيش عليها النوافذ: `TDeskTop` في Turbo Vision، دون خلفيته. يحفظ ترتيب النوافذ (العليا منها تملك لوحة المفاتيح)، ويرقّمها من 1 إلى 9، وينفّذ أوامر النوافذ: التكبير، والتالية، والإغلاق، والرصف، والتتالي، والقائمة. ولا يرسم سطح المكتب شيئا بنفسه، فما كان خلفه يظهر بين النوافذ؛ وهنا هو نقش سطح مكتب DOS Navigator.

![نافذتان متداخلتان على سطح المكتب، الثانية فوق الأولى ونشطة](../../en/widgets/shots/desktop.svg)

## في الترميز

النوافذ المعلنة أبناءً لسطح المكتب تكون عليه منذ البداية، مرقَّمة بالترتيب؛ والأخيرة في الأعلى. ومستطيلاتها حالة يغيّرها المستخدم، فتُعطى بـ`=`، ولا تُربط أبدا.

```nml
from navml.widgets.desktop import Desktop
from navml.widgets.dialog.list_viewer import ListViewer
from navml.widgets.window import Window

#: Two windows to start with.
Workspace(Desktop):
    Window:
        id: folders
        title: "Folders"
        x = 2
        y = 1
        width = 26
        height = 9

        ListViewer:
            items: ["bin", "docs", "src", "tests"]
            framed: False
            anchors:
                fill: 1

    Window:
        id: notes
        title: "Notes"
        x = 18
        y = 4
        width = 34
        height = 10

        ListViewer:
            items: ["Release on Friday", "Answer the mail", "Back up /srv"]
            framed: False
            anchors:
                fill: 1
```

ضع سطح المكتب حيث يجوز أن تذهب النوافذ، وعادة ما يملأ الشريط بين شريط القوائم وشريط المفاتيح؛ وحجمه يربطه من يضعه، وكل نافذة تُعاد إليه حين يصغر.

## في Python

`open()` يضيف نافذة في الأعلى، ويرقّمها ويعطيها لوحة المفاتيح:

<!-- shot: 56x16 -->
```python
from navml.widgets.desktop import Desktop
from navml.widgets.dialog.list_viewer import ListViewer
from navml.widgets.window import Window


def example() -> Desktop:
    desktop = Desktop(width=56, height=16)
    for title, x, y, items in (("Folders", 2, 1, ["bin", "docs", "src", "tests"]),
                               ("Notes", 18, 4, ["Release on Friday", "Answer the mail", "Back up /srv"])):
        window = Window(title=title, x=x, y=y, width=34 if title == "Notes" else 26, height=10)
        lines = ListViewer(parent=window, items=items, framed=False)
        lines.pin_edges(left=1, top=1, right=1, bottom=1)
        desktop.open(window)
    return desktop
```

ثم، والتطبيق يعمل:

```python
from navml.widgets.desktop import Desktop
from navml.widgets.window import Window

desktop = Desktop()
notes = desktop.open(Window(title="Notes", x=2, y=1, width=30, height=10))
log = desktop.open(Window(title="Log", x=10, y=4, width=30, height=10))
desktop.active_window          # log: the last opened is on top
desktop.activate(notes)        # bring it forward, with the control that had its keyboard
desktop.window_numbered(1)     # notes: Win+1, or Alt+Shift+F1
desktop.tile()                 # Window > Tile; also cascade() and close_all()
```

## الخصائص والتوابع

| الاسم | ما هو |
|---|---|
| `active_window` | النافذة العليا، التي تملك لوحة المفاتيح؛ `None` على سطح مكتب فارغ. تفاعلية. |
| `open_windows` | النوافذ بترتيب مجيئها، صفّ (tuple) يُستبدل حين تُفتح نافذة أو تُغلق. تفاعلية: اربط بها لسردها. |
| `open(window)` | وضع نافذة في الأعلى وترقيمها وإعطاؤها لوحة المفاتيح. |
| `activate(window)` | رفع نافذة وإعادة عنصر التحكم الذي كان آخر من ملك لوحة مفاتيحها إليه. |
| `close_window(window)` | إزالة نافذة؛ فتُنشَّط التالية وتتقارب الأرقام. |
| `windows()` | النوافذ، من الأسفل إلى الأعلى. |
| `window_numbered(n)` | النافذة ذات الرقم *n*، إن وُجدت. |
| `next_window()`، `previous_window()` | تنشيط النافذة التالية أو السابقة. |
| `tile()`، `cascade()`، `close_all()` | نافذة > رصف، ومتتالية، وإغلاق الكل في DOS Navigator. |

## الأحداث والمفاتيح

| الحدث | متى |
|---|---|
| `OpenedEvent` | فُتحت نافذة أثناء عمل التطبيق. |
| `EmptiedEvent` | أُغلقت آخر نافذة. |

| المفتاح | ما يفعله |
|---|---|
| Ctrl+F5 | تغيير حجم النافذة النشطة أو نقلها |
| Alt+Z | تكبير النافذة النشطة |
| F9، Shift+F9 | النافذة التالية أو السابقة |
| Ctrl+F4 | إغلاق النافذة النشطة |
| Alt+0، Win+0 | قائمة النوافذ |
| Win+1 .. Win+9، Alt+Shift+F1 .. F9 | النافذة ذات ذلك الرقم |

تصل المفاتيح إلى سطح المكتب بعد أبناء النافذة النشطة أنفسهم، فيجوز للنافذة أن تأخذ مفتاحا لنفسها.

## انظر أيضا

- [`Desktop` في مرجع المكتبة](../../../reference/navml/widgets/desktop/desktop.md#desktop)
- [Window](window.md)، [WindowList](window-list.md)، [WindowStrip](window-strip.md)، [WindowManagerDialog](window-manager-dialog.md)
- [النوافذ والقوائم](../10-windows-and-menus.md)
