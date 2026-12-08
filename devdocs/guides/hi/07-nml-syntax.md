<!-- source: a4f4642c6a46 -->
# `.nml` भाषा

`.nml` दस्तावेज़ एक विजेट क्लास घोषित करता है: उसकी प्रॉपर्टी, उसके चाइल्ड और वे कहाँ रखे जाते हैं, और इवेंट पर एक-पंक्ति की प्रतिक्रियाएँ। बिल्ड इसे Python में बदल देता है (देखें [कंपोनेंट](08-components.md))। सिंटैक्स Kivy की तरह इंडेंटेशन पर आधारित है; मॉडल QML का है: विजेटों का एक ट्री, जिनकी प्रॉपर्टी के मान ऐसे एक्सप्रेशन हैं जो हमेशा अद्यतन रहते हैं।

## एक पूरा दस्तावेज़

```nml
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.field import Field

#: Ask for a file's new name.
RenameDialog(Dialog):
    #: The name before the rename.
    property old_name: ""

    modal_width: 52
    modal_height: 10
    title: "Rename"

    Field:
        id: entry
        y: 2
        anchors:
            left: 2
            right: 14
        label_text: "~N~ew name"
        label_width: 10

    Button:
        id: browse
        y: 2
        width: 11
        height: 2
        anchors:
            right: 2
        text: "~B~rowse"

    CheckBoxes:
        id: options
        y: 4
        height: 1
        anchors:
            left: 2
            right: 2
        items: ["~K~eep the extension"]
        visible: "." in root.old_name
```

ऊपर से नीचे: Python इम्पोर्ट, एक `#:` डॉक टिप्पणी, क्लास और उसकी बेस क्लास का नाम बताने वाला रूट ब्लॉक, एक घोषित प्रॉपर्टी, बेस क्लास द्वारा घोषित प्रॉपर्टी सेट करने वाली तीन पंक्तियाँ, फिर तीन चाइल्ड, हर एक अपना अलग ब्लॉक।

## लेक्सिकल नियम

- ब्लॉक इंडेंटेशन से, स्पेस से बनते हैं। टैब एक त्रुटि है।
- जो पंक्ति `:` पर ख़त्म होती है और उसके बाद कुछ नहीं होता, वह ब्लॉक खोलती है।
- एक तार्किक पंक्ति केवल तब तक आगे चलती है जब तक कोई कोष्ठक खुला है, जैसे Python में।
- `#` टिप्पणी तभी शुरू करता है जब उसके बाद स्पेस, पंक्ति का अंत या `:` आए, इसलिए `style:` ब्लॉक में `#1e1e2e` एक रंग है।
- किसी डिक्लेरेशन, प्रॉपर्टी पंक्ति या चाइल्ड के ठीक ऊपर की `#:` पंक्तियाँ उसका दस्तावेज़ीकरण हैं। जनरेटर उन्हें अपने लिखे Python में कॉपी कर देता है।

```nml
from navml.widgets.dialog.static_text import StaticText

Banner:
    # An ordinary comment: dropped.
    #: The text shown.  Kept: it documents the property.
    property message: ""

    StaticText:
        x: 1
        width: max(0, parent.width - 2)
        text: parent.message
        style:
            bg: #1e1e2e
```

## इम्पोर्ट और रूट ब्लॉक

दस्तावेज़ अपने टाइप साधारण Python `from ... import ...` पंक्तियों से बताता है, जो जनरेट किए गए मॉड्यूल में ज्यों की त्यों कॉपी होती हैं। `import *` और `from __future__` अस्वीकार किए जाते हैं।

रूट ब्लॉक का शीर्ष क्लास का नाम बताता है। `Name(Base):` किसी इम्पोर्ट की गई क्लास से व्युत्पन्न होता है; केवल `Name:` [`Widget`](../../reference/navkit/widget.md#widget) से व्युत्पन्न होता है।

```nml
from navml.widgets.window import Window

#: A window on the desktop.
NotesWindow(Window):
    title: "Notes"
```

- रूट ब्लॉक कोई `id` नहीं लेता: हर एक्सप्रेशन में वह `root` है।
- केवल `Banner:` लिखिए, `Banner(Widget):` कभी नहीं; नाम से दी गई बेस क्लास इम्पोर्ट की हुई होनी चाहिए।
- चाइल्ड का टाइप बिना आर्ग्युमेंट के बनाया जा सकना चाहिए: चाइल्ड ब्लॉक `Type(parent=self)` में कंपाइल होता है।

## चाइल्ड और id

किसी ब्लॉक के अंदर बड़े अक्षर से शुरू होने वाला शीर्ष एक चाइल्ड विजेट है। `id` उसे रूट का ऐट्रिब्यूट बना देता है, जो दस्तावेज़ के हर एक्सप्रेशन से और Python आधे भाग से पहुँच में होता है।

```nml
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label

Prompt:
    Label:
        x: 0
        width: 8
        text: "~Q~uery"
        link: query

    InputLine:
        id: query
        x: 9
        width: max(0, parent.width - 9)
```

- id दस्तावेज़ में अद्वितीय होती है और रूट की किसी प्रॉपर्टी को ढक नहीं सकती (`name` तो `Widget.name` है, इसलिए वह अस्वीकार होती है)।
- Python में चाइल्ड `prompt.query` है।

## प्रॉपर्टी पंक्तियाँ

`name: expression` एक प्रॉपर्टी सेट करता है। जो एक्सप्रेशन कुछ भी रिएक्टिव पढ़ता है, वह **बाइंडिंग** बन जाता है: जब भी उसका पढ़ा हुआ बदलता है, उसका मान फिर से निकाला जाता है।

```nml
from navml.widgets.dialog.static_text import StaticText

Status:
    property count: 0

    StaticText:
        id: line
        width: parent.width
        text: "Nothing" if root.count == 0 else str(root.count)
        visible: parent.height > 0
```

एक्सप्रेशन में नाम इस क्रम में हल होते हैं:

| नाम | अर्थ |
|---|---|
| `self` | वह विजेट जिस पर पंक्ति है |
| `parent` | उस विजेट का पैरेंट |
| `root` | वह कंपोनेंट जिसे दस्तावेज़ घोषित करता है |
| स्वयं विजेट की कोई प्रॉपर्टी (`width`, `text`) | वह प्रॉपर्टी |
| कोई `id` | रूट का वह चाइल्ड |
| बाकी कुछ भी | एक ग्लोबल: कोई बिल्टइन या इम्पोर्ट |

अकेला नाम पहले विजेट की अपनी प्रॉपर्टी का अर्थ रखता है: `Label` के नीचे `text` लेबल का कैप्शन है, भले ही कोई `id: text` मौजूद हो। चाइल्ड तक पहुँचने के लिए `root.text` लिखिए।

जो पंक्ति कुछ भी रिएक्टिव नहीं पढ़ती, वह साधारण असाइनमेंट है (`width: 11`)। जो पंक्ति किसी इम्पोर्ट किए गए मॉड्यूल या ऑब्जेक्ट को पढ़ती है (`SETTINGS.interface.clock`), वह बाइंड होती है, क्योंकि वह बदल सकता है।

## एक बार सेट करना: `name = expression`

`:` के बजाय `=` एक्सप्रेशन को एक बार, विजेट बनते समय, निकालता है और परिणाम असाइन करता है। इसे उस प्रॉपर्टी के लिए इस्तेमाल कीजिए जिसे विजेट बाद में स्वयं बदलता है (पैनल का पथ, विंडो का आयत), जिसे बाइंडिंग वर्जित कर देती।

```nml
from navml.widgets.window import Window

#: Opens at a fixed place; the user moves it afterwards.
ToolWindow(Window):
    x = 4
    y = 2
    width = 40
    height = 12
    title: "Tools"
```

जीवित बाइंडिंग के ऊपर असाइन करने पर एक्सेप्शन उठता है, इसलिए जो कुछ भी किसी प्रॉपर्टी को नेविगेट करता है, उसे उसे बाइंड नहीं करना चाहिए।

## डिक्लेरेशन

पाँच डायरेक्टिव पंक्तियाँ रूट की क्लास पर चीज़ें घोषित करती हैं। सभी रूट ब्लॉक की पंक्तियाँ हैं।

```nml
from navml.widgets.dialog.input_line import InputLine

Search:
    #: A new reactive property, with its default.
    property case_sensitive: False

    #: A property a stylesheet sets: its default, then the other values allowed.
    style_property icons: auto | none

    #: Another name for a child's property, read and written through.
    alias query: entry.value

    #: Override a plain class attribute the base already has.
    class default_height: 1

    #: An event class this component emits, created in the generated module.
    event Submitted

    InputLine:
        id: entry
        width: parent.width
```

- `property` के मान एक्सप्रेशन होते हैं; टाइप डिफ़ॉल्ट से अनुमानित होता है।
- `style_property` के मान स्टाइलशीट के मान हैं, Python नहीं: `auto | none`, `0`, `true`।
- `alias` के लक्ष्य `id.attribute` होते हैं, एक स्तर गहरे। उपनाम (alias) के ज़रिए असाइन की गई बाइंडिंग का मान उपनाम वाले विजेट के संदर्भ में निकाला जाता है।
- `class` को ऐसे ऐट्रिब्यूट का नाम देना चाहिए जो बेस क्लास में पहले से है, और उसके मान में केवल इम्पोर्ट इस्तेमाल हो सकते हैं।
- `event Submitted` क्लास को एक `emits` प्रविष्टि और एक हैंडलर नाम, `on_submitted`, देता है। जो इवेंट Python आधा भाग भेजता है, वह इसके बजाय Python में घोषित होता है, दोनों में कभी नहीं।

## हैंडलर

किसी विजेट पर `on_<event>: statement` एक-पंक्ति का हैंडलर है। उसका एकमात्र आर्ग्युमेंट `event` है; वह इवेंट को हमेशा ले लेता है। `await` की अनुमति है।

```nml
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog

AskDialog(Dialog):
    buttons: "none"
    event Picked

    Button:
        id: pick
        x: 2
        y: 2
        width: 11
        height: 2
        text: "~P~ick"
        on_click: await root.emit(Picked())

    Button:
        id: later
        x: 15
        y: 2
        width: 11
        height: 2
        text: "~L~ater"
        on_click: root.close("later")
```

- पंक्ति केवल वही इवेंट संभाल सकती है जिसे विजेट की क्लास भेजती है (`Button` `ClickEvent` भेजता है, इसलिए `on_click`)।
- एक स्टेटमेंट से लंबी कोई भी चीज़ Python आधे भाग में एक मेथड है, जिसे पंक्ति बुलाती है।
- हैंडलर से संवाद बॉक्स शुरू करने के लिए उसे `spawn` को सौंपिए: `on_click: root.spawn(root.edit_link())`। हैंडलर के अंदर संवाद बॉक्स का कभी await मत कीजिए।

`id` वाले हर चाइल्ड को उसकी क्लास द्वारा भेजे जाने वाले हर इवेंट के लिए एक `on_<id>_<event>` मेथड भी मिलता है। जनरेट किया गया मेथड कुछ नहीं करता; उसे Python आधे भाग में ओवरराइड कीजिए:

```nml
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog

PathDialog(Dialog):
    Button:
        id: browse
        x: 2
        y: 2
        width: 11
        height: 2
        text: "~B~rowse"
```

```python
# path_dialog.py
from navkit.events import Event
from navml.widgets.dialog.dialog import Dialog


class PathDialog(Dialog):
    async def on_browse_click(self, event: Event) -> bool:
        self.spawn(self.browse())
        return True

    async def browse(self) -> None:
        ...
```

उस चाइल्ड पर एक स्पष्ट `on_click:` पंक्ति `on_browse_click` वाले रास्ते की जगह ले लेती है।

## चाइल्ड का इनलाइन रूप

चाइल्ड का शीर्ष अपनी प्रॉपर्टी कीवर्ड आर्ग्युमेंट के रूप में ले सकता है। हर एक उसी प्रॉपर्टी पंक्ति में बदल जाता है जिसका वह प्रतिनिधित्व करता है, इसलिए परिणाम ब्लॉक रूप जैसा ही होता है। उसके बाद भी बॉडी आ सकती है।

```nml
from navml.commands import CloseWindow, ZoomWindow
from navml.widgets.menu.menu_item import MenuItem
from navml.widgets.menu.menu_line import MenuLine
from navml.widgets.menu.sub_menu import SubMenu
from navml.widgets.window import Window

ViewerWindow(Window):
    SubMenu: text='~V~iew', after='File'
        id: view_menu
        tooltip: "What the viewer shows"
        MenuItem: text='~Z~oom', command=ZoomWindow, key='Alt-Z'
        MenuLine:
        MenuItem: text='~C~lose', command=CloseWindow
            tooltip: "Close this window"
```

शीर्ष पर इनकी अनुमति नहीं है: `id=`, `on_*=`, और ब्लॉक (`style`, `keys`, `anchors`, `when`)। रूट ब्लॉक का कोई इनलाइन रूप नहीं है।

## `style:`

किसी भी विजेट पर `style:` ब्लॉक केवल उसी विजेट के लिए स्टाइलशीट डिक्लेरेशन का एक समूह है। इसकी जाँच बिल्ड के समय होती है; `$variables` प्रोग्राम चलते समय हल होते हैं। देखें [स्टाइलशीट](06-stylesheets.md)।

```nml
from navml.widgets.dialog.static_text import StaticText

Footer:
    style:
        bg: $dialog-bg

    StaticText:
        width: parent.width
        text: "Ready"
        style:
            fg: yellow
            bold: true
```

## `keys:`

केवल रूट पर: कंपोनेंट की कुंजी तालिका, कुंजी स्पेसिफ़िकेशन से कमांड तक।

```nml
from navml.commands import CloseWindow, ZoomWindow
from navml.widgets.window import Window

LogWindow(Window):
    keys:
        escape: CloseWindow
        f5: ZoomWindow
        ctrl+k z: ZoomWindow
```

`ctrl+k z` एक कॉर्ड है: बारी-बारी से दो कुंजियाँ। देखें [इवेंट, कमांड और कुंजियाँ](05-events-commands-keys.md)।

## `commands:`

केवल रूट पर: वे कमांड जिन्हें यह कंपोनेंट संभालता है, हर एक का एक स्टेटमेंट। किसी कमांड के नीचे `enabled:` और `checked:` पंक्तियाँ बताती हैं कि वह कब चल सकता है और क्या मेनू उस पर टिक लगाता है।

```nml
from navml.commands import ZoomWindow
from navml.widgets.dialog.commands import Clear
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.window import Window

EditorWindow(Window):
    commands:
        ZoomWindow: root.toggle_zoom()
            checked: root.zoomed
        Clear: root.entry.value = ""
            enabled: root.entry.value != ""

    InputLine:
        id: entry
        x: 1
        y: 1
        width: max(0, parent.width - 2)
```

हर पंक्ति उस मेथड में कंपाइल होती है जिसे कमांड पहुँचाया जाता है (`on_zoom_window`, `on_clear`)। जिस हैंडलर को एक से अधिक स्टेटमेंट चाहिए, या जिसे कमांड अस्वीकार करना पड़ सकता है, वह Python में ही रहता है।

## `anchors:`

विजेट कहाँ स्थित है, किनारों के रूप में बताया गया। बिल्ड उन्हें `x`/`y`/`width`/`height` बाइंडिंग में बदल देता है।

```nml
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.list_viewer import ListViewer
from navml.widgets.dialog.static_text import StaticText

Picker:
    StaticText:
        id: heading
        anchors:
            left: 1
            right: 1
            top: 0
        text: "Pick one"

    ListViewer:
        id: list
        anchors:
            left: 1
            right: 1
            below: heading + 1
            bottom: 3

    Button:
        id: ok
        width: 11
        height: 2
        anchors:
            center: horizontal
            bottom: 0
        text: "O~K~"
```

| कुंजी | अर्थ |
|---|---|
| `left`, `top` | पैरेंट के आरंभिक किनारे से दूरी |
| `right`, `bottom` | पैरेंट के अंतिम किनारे से दूरी; अकेले होने पर विजेट अपना आकार रखता है |
| `after: id + gap`, `below: id + gap` | किसी सिबलिंग के अंतिम किनारे से उतना आगे |
| `before: id + gap`, `above: id + gap` | किसी सिबलिंग के आरंभिक किनारे से उतना पहले |
| एक ही अक्ष पर एक आरंभ और एक अंत | उनके बीच फैलाना |
| `fill: N` | चारों दूरियाँ |
| `center: horizontal`, `vertical`, `both` | पैरेंट में बीचोंबीच |

एंकर की गई भुजा को प्रॉपर्टी पंक्ति के रूप में भी नहीं लिखा जा सकता। लेआउट के चाइल्ड लेआउट द्वारा रखे जाते हैं और कोई एंकर नहीं लेते।

## `when` ब्लॉक

`when CONDITION:` में प्रॉपर्टी पंक्तियाँ (और अधिक से अधिक एक `anchors:` ब्लॉक) होती हैं, जो शर्त सत्य रहने तक विजेट की अपनी पंक्तियों की जगह ले लेती हैं। जिस पंक्ति की यह जगह लेता है, वह इसके बाहर भी लिखी होनी चाहिए।

```nml
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.radio_buttons import RadioButtons

Choice:
    Label:
        x: 2
        y: 1
        width: 14
        when parent.width < 60:
            y: 2
        text: "~M~ode"
        link: mode

    RadioButtons:
        id: mode
        x: 18
        y: 1
        width: max(0, parent.width - 20)
        height: 1
        when parent.width < 60:
            x: 2
            y: 3
            width: max(0, parent.width - 4)
            height: 2
        items: ["~F~ast", "~S~afe"]
```

कई `when` ब्लॉक: पहला जिसकी शर्त सत्य है, वही जीतता है।

## आरक्षित नाम

- `self`, `root`, `parent` और `event` का हर एक्सप्रेशन में अर्थ होता है; कोई id, प्रॉपर्टी या इम्पोर्ट उन्हें नहीं ले सकता।
- `when` एक कीवर्ड है; किसी प्रॉपर्टी या id का यह नाम नहीं हो सकता।
- जनरेटर अपने लिए जो कुछ भी लिखता है, वह `_` से शुरू होता है, इसलिए कोई भी दूसरा नाम खाली है।

## कैप्शन अनूदित होते हैं

`text`, `title`, `label_text`, `items` या `prompt` को दिया गया स्ट्रिंग लिटरल अपने आप अनूदित होता है और भाषा बदलने पर साथ चलता है। दूसरी प्रॉपर्टी की स्ट्रिंग (`key:`, `history_id:`) नाम हैं और जैसी लिखी हैं वैसी ही रहती हैं। देखें [अनुवाद और दाएँ से बाएँ लिखा जाने वाला पाठ](13-i18n.md)।
