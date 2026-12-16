<!-- source: 1c0cf3dcafd1 -->
# Desktop

विन्डोहरू बस्ने तह: Turbo Vision को `TDeskTop`, यसको पृष्ठभूमिबिना। यसले विन्डोहरूको क्रम राख्छ (सबैभन्दा माथिको विन्डोसँग किबोर्ड हुन्छ), तिनलाई 1 देखि 9 सम्म नम्बर दिन्छ, र विन्डो आदेशहरू चलाउँछ: ठूलो गर्नु, अर्को, बन्द गर्नु, छेउछेउ मिलाउनु, खुड्किलो मिलाउनु, सूची। डेस्कटपले आफैं केही पेन्ट गर्दैन, त्यसैले यसको पछाडि जे छ त्यो विन्डोहरूबीच देखिन्छ; यहाँ त्यो DOS Navigator को डेस्कटप ढाँचा हो।

![डेस्कटपमा एकअर्कामाथि खप्टिएका दुई विन्डो, दोस्रो माथि र सक्रिय](../../en/widgets/shots/desktop.svg)

## मार्कअपमा

डेस्कटपका चाइल्डको रूपमा घोषणा गरिएका विन्डोहरू सुरुदेखि नै त्यसमा हुन्छन्, क्रमअनुसार नम्बर दिइएका; अन्तिमचाहिँ माथि हुन्छ। तिनका आयतहरू प्रयोगकर्ताले परिवर्तन गर्ने अवस्था (state) हुन्, त्यसैले ती `=` सँग दिइन्छन्, कहिल्यै बाइन्ड गरिँदैनन्।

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

डेस्कटपलाई विन्डोहरू जान सक्ने ठाउँमा राख्नुहोस्, प्रायः मेनु पट्टी र कुञ्जी पट्टीबीचको भाग भरेर; यसको आकार यसलाई राख्नेले बाइन्ड गर्छ, र यो खुम्चिँदा हरेक विन्डोलाई फेरि यसमाथि तानिन्छ।

## Python मा

`open()` ले विन्डोलाई माथि थप्छ, नम्बर दिन्छ र किबोर्ड दिन्छ:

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

त्यसपछि, एप्लिकेसन चलिरहँदा:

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

## प्रोपर्टी र मेथडहरू

| नाम | के हो |
|---|---|
| `active_window` | सबैभन्दा माथिको विन्डो, जससँग किबोर्ड हुन्छ; खाली डेस्कटपमा `None`। रियाक्टिभ। |
| `open_windows` | विन्डोहरू, आएको क्रममा, एउटा tuple जुन कुनै विन्डो खुल्दा वा बन्द हुँदा बदलिन्छ। रियाक्टिभ: तिनको सूची बनाउन यसमा बाइन्ड गर्नुहोस्। |
| `open(window)` | विन्डोलाई माथि राख्छ, नम्बर दिन्छ र किबोर्ड दिन्छ। |
| `activate(window)` | विन्डोलाई माथि ल्याउँछ र अन्तिमपटक यसको किबोर्ड भएको कन्ट्रोल फिर्ता दिन्छ। |
| `close_window(window)` | विन्डो हटाउँछ; अर्को सक्रिय हुन्छ र नम्बरहरू मिलेर बस्छन्। |
| `windows()` | विन्डोहरू, तलदेखि माथिसम्म। |
| `window_numbered(n)` | नम्बर *n* भएको विन्डो, यदि छ भने। |
| `next_window()`, `previous_window()` | अर्को वा अघिल्लो विन्डो सक्रिय गर्छ। |
| `tile()`, `cascade()`, `close_all()` | DOS Navigator को विन्डो > छेउछेउ, खुड्किलो र सबै बन्द। |

## इभेन्ट र कुञ्जीहरू

| इभेन्ट | कहिले |
|---|---|
| `OpenedEvent` | एप्लिकेसन चलिरहेको बेला एउटा विन्डो खोलियो। |
| `EmptiedEvent` | अन्तिम विन्डो बन्द गरियो। |

| कुञ्जी | के गर्छ |
|---|---|
| Ctrl+F5 | सक्रिय विन्डोको आकार बदल्छ वा सार्छ |
| Alt+Z | सक्रिय विन्डोलाई ठूलो गर्छ |
| F9, Shift+F9 | अर्को वा अघिल्लो विन्डो |
| Ctrl+F4 | सक्रिय विन्डो बन्द गर्छ |
| Alt+0, Win+0 | विन्डोहरूको सूची |
| Win+1 .. Win+9, Alt+Shift+F1 .. F9 | त्यो नम्बरको विन्डो |

कुञ्जीहरू सक्रिय विन्डोका आफ्नै चाइल्डहरूपछि मात्र डेस्कटपमा पुग्छन्, त्यसैले विन्डोले कुनै कुञ्जी आफ्नै लागि लिन सक्छ।

## यो पनि हेर्नुहोस्

- [लाइब्रेरी सन्दर्भमा `Desktop`](../../../reference/navml/widgets/desktop/desktop.md#desktop)
- [Window](window.md), [WindowList](window-list.md), [WindowStrip](window-strip.md), [WindowManagerDialog](window-manager-dialog.md)
- [विन्डो र मेनुहरू](../10-windows-and-menus.md)
