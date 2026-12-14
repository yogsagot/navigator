<!-- source: 1c0cf3dcafd1 -->
# Desktop

वह परत जिस पर विंडो रहती हैं: Turbo Vision का `TDeskTop`, उसकी पृष्ठभूमि के बिना। यह विंडो का क्रम रखता है (सबसे ऊपर वाली के पास कीबोर्ड होता है), उन्हें 1 से 9 तक क्रमांक देता है, और विंडो कमांड चलाता है: ज़ूम, अगली, बंद करना, टाइल, कैस्केड, सूची। डेस्कटॉप ख़ुद कुछ पेंट नहीं करता, इसलिए उसके पीछे जो कुछ है वह विंडो के बीच दिखता है; यहाँ वह DOS Navigator का डेस्कटॉप पैटर्न है।

![डेस्कटॉप पर एक-दूसरे पर चढ़ी दो विंडो, दूसरी ऊपर और सक्रिय](../../en/widgets/shots/desktop.svg)

## मार्कअप में

डेस्कटॉप के चाइल्ड के रूप में घोषित विंडो शुरू से उस पर होती हैं, क्रम से क्रमांकित; अंतिम सबसे ऊपर होती है। उनके आयत ऐसी स्थिति हैं जिसे उपयोगकर्ता बदलता है, इसलिए उन्हें `=` से दिया जाता है, कभी बाइंड नहीं किया जाता।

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

डेस्कटॉप को वहाँ रखें जहाँ विंडो जा सकती हैं, आमतौर पर मेनू पट्टी और कुंजी पट्टी के बीच की पट्टी को भरते हुए; उसका आकार वह बाइंड करता है जो उसे रखता है, और जब वह छोटा होता है तो हर विंडो वापस उस पर खींच ली जाती है।

## Python में

`open()` एक विंडो सबसे ऊपर जोड़ता है, उसे क्रमांक देता है और उसे कीबोर्ड देता है:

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

फिर, ऐप्लिकेशन चलते समय:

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

## प्रॉपर्टी और मेथड

| नाम | यह क्या है |
|---|---|
| `active_window` | सबसे ऊपर की विंडो, जिसके पास कीबोर्ड है; ख़ाली डेस्कटॉप पर `None`। रिएक्टिव। |
| `open_windows` | विंडो उसी क्रम में जिसमें वे आईं, एक tuple जो किसी विंडो के खुलने या बंद होने पर बदल दिया जाता है। रिएक्टिव: उन्हें सूचीबद्ध करने के लिए इससे बाइंड करें। |
| `open(window)` | विंडो को सबसे ऊपर रखना, उसे क्रमांक देना और कीबोर्ड देना। |
| `activate(window)` | विंडो को ऊपर लाना और उसे वह कंट्रोल लौटाना जिसके पास पिछली बार उसका कीबोर्ड था। |
| `close_window(window)` | विंडो हटाना; अगली विंडो सक्रिय होती है और क्रमांक खिसककर भर जाते हैं। |
| `windows()` | विंडो, नीचे से ऊपर। |
| `window_numbered(n)` | क्रमांक *n* वाली विंडो, यदि हो। |
| `next_window()`, `previous_window()` | अगली या पिछली विंडो सक्रिय करना। |
| `tile()`, `cascade()`, `close_all()` | DOS Navigator के विंडो > टाइल, कैस्केड और सब बंद करें। |

## इवेंट और कुंजियाँ

| इवेंट | कब |
|---|---|
| `OpenedEvent` | ऐप्लिकेशन चलते समय एक विंडो खोली गई। |
| `EmptiedEvent` | अंतिम विंडो बंद की गई। |

| कुंजी | यह क्या करती है |
|---|---|
| Ctrl+F5 | सक्रिय विंडो का आकार बदलना या उसे खिसकाना |
| Alt+Z | सक्रिय विंडो को ज़ूम करना |
| F9, Shift+F9 | अगली या पिछली विंडो |
| Ctrl+F4 | सक्रिय विंडो बंद करना |
| Alt+0, Win+0 | विंडो की सूची |
| Win+1 .. Win+9, Alt+Shift+F1 .. F9 | उस क्रमांक की विंडो |

कुंजियाँ डेस्कटॉप तक सक्रिय विंडो के अपने चाइल्ड के बाद पहुँचती हैं, इसलिए कोई विंडो किसी कुंजी को अपने लिए ले सकती है।

## यह भी देखें

- [लाइब्रेरी संदर्भ में `Desktop`](../../../reference/navml/widgets/desktop/desktop.md#desktop)
- [Window](window.md), [WindowList](window-list.md), [WindowStrip](window-strip.md), [WindowManagerDialog](window-manager-dialog.md)
- [विंडो और मेनू](../10-windows-and-menus.md)
