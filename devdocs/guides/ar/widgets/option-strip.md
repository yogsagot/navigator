<!-- source: 0c7682ce2495 -->
# OptionStrip

صف من خيارات النافذة، كل منها تسمية قصيرة بين قوسين، مضاءة ما دامت مفعّلة وتُبدَّل بنقرة، كما هي خيارات المحرر والعارض على إطارهما السفلي: `═[↩]═[¶]═`. كل عنصر أمر: هل هو مضاء هو جواب `checks` للأمر، وهل هو باهت هو جواب `enables`، فلا يمكن أن يختلف الشريط والقوائم أبدا.

![نافذة على إطارها السفلي شريط خيارات، Wrap مضاء وHidden غير مضاء](../../en/widgets/shots/option-strip.svg)

## في الترميز

```nml
from navml.widgets.option_strip import OptionStrip
from navml.widgets.window import Window

#: A window with its options on the bottom frame, right-aligned.
NotesWindow(Window):
    title: "Notes"

    OptionStrip:
        id: options
        target: root
        room: max(0, parent.width - 6)
        width: self.used_width
        height: 1
        anchors:
            right: 3
            bottom: 0
```

العناصر من نوع `OptionItem`، وتسمياتها دوال قابلة للاستدعاء، ولذلك تُعطى من النصف المكتوب يدويا، بعد المُنشئ: `self.options.items = (OptionItem(ToggleWrap, lambda: "Wrap"), ...)`.

## في Python

<!-- shot: 40x9 -->
```python
from navkit.commands import Command
from navkit.reactive import bind, reactive
from navml.widgets.option_strip import OptionItem, OptionStrip
from navml.widgets.window import Window


class ToggleWrap(Command):
    title = "Wrap lines"


class ToggleHidden(Command):
    title = "Show hidden characters"


class Notes(Window):
    keys = {"ctrl+w": ToggleWrap}

    wrap: bool = reactive(True)
    hidden: bool = reactive(False)

    def checks(self, command):
        if isinstance(command, ToggleWrap):
            return self.wrap
        if isinstance(command, ToggleHidden):
            return self.hidden
        return super().checks(command)

    async def on_toggle_wrap(self, command) -> bool:
        self.wrap = not self.wrap
        return True

    async def on_toggle_hidden(self, command) -> bool:
        self.hidden = not self.hidden
        return True


def example() -> Notes:
    notes = Notes(title="Notes", x=2, y=1, width=36, height=7)
    strip = OptionStrip(parent=notes)
    strip.target = notes
    strip.items = (
        OptionItem(ToggleWrap, lambda: "Wrap", tooltip=lambda: "Wrap long lines"),
        OptionItem(ToggleHidden, lambda: "Hidden", tooltip=lambda: "Show tabs and line ends"),
    )
    strip.room = bind(lambda s: max(0, s.parent.width - 6))
    strip.width = bind(lambda s: s.used_width)
    strip.height = 1
    strip.x = bind(lambda s: s.parent.width - s.width - 3)
    strip.y = bind(lambda s: s.parent.height - 1)
    return notes
```

لا يرسم الشريط إلا عناصره، ولا شيء بينها، فإذا كان على إطار ظهر خط الإطار نفسه من خلاله. ويأخذ ألوان ما يقع فيه؛ وليس في ورقة أنماط المكتبة قاعدة تميّز العنصر المضاء من غيره، فأعطه قاعدة حيث يقع:

```nss
Notes OptionStrip::item:checked   { reverse: true }
Notes OptionStrip::item:disabled  { dim: true }
```

Ctrl+W (مفتاح النافذة) ونقرة على `[Wrap]` يشغّلان الأمر نفسه، ويُضاء الشريط من الجواب نفسه؛ لا حاجة إلى إخباره بشيء.

## الخصائص

| الخاصية | القيمة الافتراضية | ما هي |
|---|---|---|
| `items` | `()` | عناصر `OptionItem`، من اليسار إلى اليمين. تُستبدل، ولا تُغيَّر في مكانها أبدا. |
| `target` | `None` | لمن هذه الخيارات: الويدجت الذي يبدأ منه أمر النقرة، والذي يجيب `checks` و`enables` الخاصان به. |
| `room` | `0` | الأعمدة المتاحة؛ العناصر التي تتجاوزها تُترك، بدءا بالأخير. |
| `used_width` | محسوبة | ما تأخذه العناصر المعروضة، ليُربط به `width`. |

`OptionItem(command, label, lit=None, tooltip=None)`:

| الحقل | ما هو |
|---|---|
| `command` | الأمر الذي تشغّله النقرة، صنفا أو نسخة. |
| `label` | دالة قابلة للاستدعاء تعطي النص بين القوسين؛ و`""` يترك العنصر الآن. |
| `lit` | دالة قابلة للاستدعاء تتجاوز `checks` الخاص بالأمر: مضاء لقيمة بدلا من مفتاح تبديل. |
| `tooltip` | دالة قابلة للاستدعاء تعطي ما هو العنصر؛ ويُضاف بعده المفتاح المربوط بأمره. |

يختار `option_label(word, (unicode, nerd), glyphs)` رمزا يستطيع مستوى الرموز في الطرفية رسمه، وإلا فالكلمة. ويأخذ الجزء `::item` الحالتين `:checked` (مفعّل) و`:disabled` (لا يمكن تشغيل أمره).

## انظر أيضا

- [`OptionStrip` في مرجع المكتبة](../../../reference/navml/widgets/option_strip/option_strip.md#optionstrip)
- [Window](window.md)، التي يقع عادة على إطارها
- [الأحداث والأوامر والمفاتيح](../05-events-commands-keys.md) لـ `checks` و`enables`
