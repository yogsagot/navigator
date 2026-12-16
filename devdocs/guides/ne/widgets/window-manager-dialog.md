<!-- source: 52603f794f43 -->
# WindowManagerDialog

*विन्डो > सूची* (Alt+0): DOS Navigator को *विन्डो व्यवस्थापक*। यसले [Desktop](desktop.md) का विन्डोहरूलाई, माथिल्लोलाई पहिले राखेर, एउटा [WindowList](window-list.md) मा सूचीबद्ध गर्छ; OK ले कर्सरमुनिको विन्डोसहित जवाफ दिन्छ, *बन्द* ले त्यो विन्डो बन्द गर्छ र कुनै विन्डो बाँकी रहेसम्म खुलै रहन्छ।

![तीन विन्डो सूचीबद्ध गरिरहेको Windows Manager](../../en/widgets/shots/window-manager-dialog.svg)

डेस्कटपले `WindowManager` आदेश (Alt+0, Win+0) का लागि यसलाई आफैँ खोल्छ र छानिएको विन्डोलाई अगाडि ल्याउँछ, त्यसैले एप्लिकेसनलाई सामान्यतया कुञ्जीभन्दा बढी केही चाहिँदैन।

## मार्कअपमा

यसले भन्ने कुरा वा यसको Help बटनले माग्ने मद्दत पृष्ठ बदल्न डकुमेन्ट यसबाट व्युत्पन्न हुन्छ; हातले लेखिएको आधा भागमा सूची `windows` हो र बटनहरू `pick`, `shut`, `abandon` र `helper`:

```nml
from navml.widgets.window_manager import WindowManagerDialog

#: The Windows Manager, pointing F1 at the application's own page.
AppWindowManager(WindowManagerDialog):
    title: "Windows"
    help_topic: "windows.md"
```

## Python मा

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

यसलाई जुनसुकै संवाद बाकसजस्तै, ह्यान्डलरले सुरु गर्ने टास्कबाट चलाउनुहोस्, ह्यान्डलरभित्र कहिल्यै await नगरी:

```python
from navml.widgets.window_manager import WindowManagerDialog


async def pick_window(app, desktop) -> None:
    chosen = await WindowManagerDialog(desktop).execute(app)
    if chosen is not None:
        desktop.activate(chosen)
```

## प्रोपर्टीहरू

| नाम | के हो |
|---|---|
| `desktop` | जसका विन्डोहरू सूचीबद्ध हुन्छन्, त्यो डेस्कटप; कन्स्ट्रक्टरको आर्गुमेन्ट। |
| `windows` | [WindowList](window-list.md)। |
| `refresh()` | डेस्कटपका देखिने विन्डोहरू फेरि सूचीबद्ध गर्छ, माथिल्लो पहिले। |
| `accept()` | कर्सरमुनिको विन्डो: संवाद बाकसको जवाफ। |
| `close_selected()` | कर्सरमुनिको विन्डो बन्द गर्छ, आवश्यक परे पहिले सोधेर। |

यो ७० गुणा १४ को [Dialog](dialog.md) हो, हरेक आयत मूलकै। कर्सरमुनिको विन्डो `closable` नभएसम्म *बन्द* धमिलो रहन्छ, र अन्तिम विन्डो बन्द हुँदा संवाद बाकस पनि बन्द हुन्छ।

## कुञ्जीहरू

| कुञ्जी | के गर्छ |
|---|---|
| Enter, Alt+K | कर्सरमुनिको विन्डोसहित जवाफ दिन्छ |
| Alt+L | त्यो विन्डो बन्द गर्छ |
| 1 .. 9 | त्यो नम्बरको विन्डोसहित जवाफ दिन्छ |
| Esc | रद्द गर्छ |
| Alt+H | मद्दत: एप्लिकेसनको `Help` आदेश |

## यो पनि हेर्नुहोस्

- [लाइब्रेरी सन्दर्भमा `WindowManagerDialog`](../../../reference/navml/widgets/window_manager/window_manager.md#windowmanagerdialog)
- [WindowList](window-list.md), [Window](window.md), [Desktop](desktop.md), [Dialog](dialog.md)
- [विन्डो र मेनुहरू](../10-windows-and-menus.md)
