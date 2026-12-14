<!-- source: 52603f794f43 -->
# WindowManagerDialog

*विंडो > सूची* (Alt+0): DOS Navigator का *विंडो प्रबंधक*। यह किसी [Desktop](desktop.md) की विंडो, सबसे ऊपर वाली पहले, एक [WindowList](window-list.md) में दिखाता है; OK कर्सर के नीचे की विंडो के साथ उत्तर देता है, *बंद करें* उस विंडो को बंद करता है और जब तक कोई विंडो बची है, खुला रहता है।

![तीन विंडो सूचीबद्ध करता Windows Manager](../../en/widgets/shots/window-manager-dialog.svg)

डेस्कटॉप `WindowManager` कमांड (Alt+0, Win+0) के लिए इसे स्वयं खोलता है और चुनी गई विंडो को आगे ले आता है, इसलिए ऐप्लिकेशन को आमतौर पर कुंजी से अधिक कुछ नहीं चाहिए।

## मार्कअप में

कोई दस्तावेज़ इससे व्युत्पन्न होता है ताकि यह जो कहता है उसे बदले या यह कि इसका *सहायता* बटन कौन-सा सहायता पेज माँगता है; हाथ से लिखे आधे भाग में सूची `windows` है और बटन `pick`, `shut`, `abandon` और `helper`:

```nml
from navml.widgets.window_manager import WindowManagerDialog

#: The Windows Manager, pointing F1 at the application's own page.
AppWindowManager(WindowManagerDialog):
    title: "Windows"
    help_topic: "windows.md"
```

## Python में

<!-- shot: 74x17 -->
```python
from navml.widgets import Desktop, Window
from navml.widgets.window_manager import WindowManagerDialog


def example() -> WindowManagerDialog:
    desktop = Desktop(width=80, height=23)
    for title in ("Notes", "Log", "Bookmarks"):
        desktop.open(Window(title=title, width=30, height=8))
    return WindowManagerDialog(desktop)
```

इसे किसी भी संवाद बॉक्स की तरह चलाएँ, उस टास्क से जिसे हैंडलर शुरू करता है, हैंडलर के भीतर कभी await न करें:

```python
from navml.widgets.window_manager import WindowManagerDialog


async def pick_window(app, desktop) -> None:
    chosen = await WindowManagerDialog(desktop).execute(app)
    if chosen is not None:
        desktop.activate(chosen)
```

## प्रॉपर्टी

| नाम | यह क्या है |
|---|---|
| `desktop` | वह डेस्कटॉप जिसकी विंडो सूचीबद्ध हैं; कंस्ट्रक्टर का आर्ग्युमेंट। |
| `windows` | [WindowList](window-list.md)। |
| `refresh()` | डेस्कटॉप की दिखाई देने वाली विंडो फिर से सूचीबद्ध करें, सबसे ऊपर वाली पहले। |
| `accept()` | कर्सर के नीचे की विंडो: संवाद बॉक्स का उत्तर। |
| `close_selected()` | कर्सर के नीचे की विंडो बंद करें, ज़रूरी हो तो पहले पूछकर। |

यह 70 गुणा 14 का [Dialog](dialog.md) है, हर आयत मूल का ही। जब तक कर्सर के नीचे की विंडो `closable` नहीं है, *बंद करें* धूसर रहता है, और अंतिम विंडो बंद होने पर संवाद बॉक्स भी बंद हो जाता है।

## कुंजियाँ

| कुंजी | यह क्या करती है |
|---|---|
| Enter, Alt+K | कर्सर के नीचे की विंडो के साथ उत्तर दें |
| Alt+L | वह विंडो बंद करें |
| 1 .. 9 | उस संख्या वाली विंडो के साथ उत्तर दें |
| Esc | रद्द करें |
| Alt+H | सहायता: ऐप्लिकेशन की `Help` कमांड |

## यह भी देखें

- [लाइब्रेरी संदर्भ में `WindowManagerDialog`](../../../reference/navml/widgets/window_manager/window_manager.md#windowmanagerdialog)
- [WindowList](window-list.md), [Window](window.md), [Desktop](desktop.md), [Dialog](dialog.md)
- [विंडो और मेनू](../10-windows-and-menus.md)
