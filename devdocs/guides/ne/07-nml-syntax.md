<!-- source: a4f4642c6a46 -->
# `.nml` भाषा

`.nml` कागजातले एउटा विजेट क्लास घोषणा गर्छ: त्यसका प्रोपर्टीहरू, त्यसका बच्चा विजेटहरू र तिनलाई कसरी राखिन्छ, र इभेन्टहरूप्रति एक-लाइनका प्रतिक्रियाहरू। बिल्डले यसलाई Python मा बदल्छ ([कम्पोनेन्ट](08-components.md) हेर्नुहोस्)। सिन्ट्याक्स Kivy को जस्तै इन्डेन्टेसनमा आधारित छ; मोडेल QML को हो: विजेटहरूको रूख, जसका प्रोपर्टी मानहरू सधैँ अद्यावधिक रहने एक्सप्रेसनहरू हुन्।

## पूरा कागजात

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

माथिदेखि तलसम्म: Python इम्पोर्टहरू, एउटा `#:` डक कमेन्ट, क्लास र त्यसको बेस नाम लिने रुट ब्लक, एउटा घोषणा गरिएको प्रोपर्टी, बेसले घोषणा गरेका प्रोपर्टीहरू सेट गर्ने तीन लाइन, अनि तीन बच्चा विजेट, हरेक आफ्नै ब्लकमा।

## लेक्सिकल नियमहरू

- ब्लकहरू स्पेसले गरिएको इन्डेन्टेसनबाट बन्छन्। ट्याब त्रुटि हो।
- पछाडि केही नभई `:` मा टुङ्गिने लाइनले ब्लक खोल्छ।
- तार्किक लाइन Python मा जस्तै कोष्ठक खुला रहेसम्म मात्र जारी रहन्छ।
- `#` ले कमेन्ट तब मात्र सुरु गर्छ जब त्यसपछि स्पेस, लाइनको अन्त्य वा `:` आउँछ, त्यसैले `style:` ब्लकमा `#1e1e2e` रङ हो।
- कुनै डिक्लेरेसन, प्रोपर्टी लाइन वा बच्चा विजेटको ठीक माथिका `#:` लाइनहरू त्यसको डकुमेन्टेसन हुन्। जेनेरेटरले तिनलाई आफूले लेख्ने Python मा प्रतिलिपि गर्छ।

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

## इम्पोर्ट र रुट ब्लक

कागजातले आफ्ना प्रकारहरू साधारण Python का `from ... import ...` लाइनहरूबाट नाम दिन्छ, जुन जेनेरेट गरिएको मोड्युलमा जस्ताको तस्तै प्रतिलिपि हुन्छन्। `import *` र `from __future__` अस्वीकार गरिन्छन्।

रुट ब्लकको हेडले क्लासको नाम दिन्छ। `Name(Base):` इम्पोर्ट गरिएको क्लासबाट डेराइभ हुन्छ; खाली `Name:` चाहिँ [`Widget`](../../reference/navkit/widget.md#widget) बाट डेराइभ हुन्छ।

```nml
from navml.widgets.window import Window

#: A window on the desktop.
NotesWindow(Window):
    title: "Notes"
```

- रुट ब्लकले `id` लिँदैन: हरेक एक्सप्रेसनमा यो `root` हो।
- खाली `Banner:` लेख्नुहोस्, `Banner(Widget):` कहिल्यै होइन; नाम दिइएको बेस इम्पोर्ट गरिएको हुनुपर्छ।
- बच्चा विजेटको प्रकार कुनै आर्गुमेन्टबिना बनाउन मिल्ने हुनुपर्छ: बच्चा ब्लक `Type(parent=self)` मा कम्पाइल हुन्छ।

## बच्चा विजेट र id

ब्लकभित्र ठूलो अक्षरबाट सुरु हुने हेड बच्चा विजेट हो। `id` ले त्यसलाई रुटको एट्रिब्युट बनाउँछ, जसलाई कागजातको हरेक एक्सप्रेसनबाट र Python आधा भागबाट पहुँच गर्न सकिन्छ।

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

- id कागजातमा अद्वितीय हुन्छ र रुटको कुनै प्रोपर्टीलाई छोप्नु हुँदैन (`name` भनेको `Widget.name` हो, त्यसैले यो अस्वीकार गरिन्छ)।
- Python मा बच्चा विजेट `prompt.query` हो।

## प्रोपर्टी लाइनहरू

`name: expression` ले प्रोपर्टी सेट गर्छ। कुनै रियाक्टिभ कुरा पढ्ने एक्सप्रेसन **बाइन्डिङ** बन्छ: त्यसले पढेको कुरा बदलिँदा यो फेरि मूल्याङ्कन हुन्छ।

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

एक्सप्रेसनका नामहरू यो क्रममा रिजल्भ हुन्छन्:

| नाम | अर्थ |
|---|---|
| `self` | लाइन भएको विजेट |
| `parent` | त्यो विजेटको अभिभावक |
| `root` | कागजातले घोषणा गर्ने कम्पोनेन्ट |
| विजेटको आफ्नै प्रोपर्टी (`width`, `text`) | त्यो प्रोपर्टी |
| कुनै `id` | रुटको त्यो बच्चा विजेट |
| अरू जे पनि | ग्लोबल: बिल्टइन वा इम्पोर्ट |

खाली नामको अर्थ पहिले विजेटको आफ्नै प्रोपर्टी हो: `Label` मुनि, `id: text` भए पनि `text` लेबलको क्याप्सन हो। बच्चा विजेटसम्म पुग्न `root.text` लेख्नुहोस्।

कुनै रियाक्टिभ कुरा नपढ्ने लाइन साधारण असाइनमेन्ट हो (`width: 11`)। इम्पोर्ट गरिएको मोड्युल वा वस्तु पढ्ने लाइन (`SETTINGS.interface.clock`) बाइन्ड हुन्छ, किनभने त्यो बदलिन सक्छ।

## एक पटक सेट: `name = expression`

`:` को सट्टा `=` ले विजेट बनिँदै गर्दा एक्सप्रेसनलाई एक पटक मूल्याङ्कन गर्छ र नतिजा असाइन गर्छ। यसलाई विजेट आफैँले पछि बदल्ने प्रोपर्टीका लागि प्रयोग गर्नुहोस् (प्यानलको पथ, विन्डोको आयत), जसलाई बाइन्डिङले निषेध गर्थ्यो।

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

जीवित बाइन्डिङमाथि मान असाइन गर्दा एक्सेप्सन उठ्छ, त्यसैले प्रोपर्टीमा नेभिगेट गर्ने कुनै पनि कुराले त्यसलाई बाइन्ड गर्नु हुँदैन।

## डिक्लेरेसनहरू

पाँच डाइरेक्टिभ लाइनहरूले रुटको क्लासमा कुराहरू घोषणा गर्छन्। सबै रुट ब्लकका लाइन हुन्।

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

- `property` का मानहरू एक्सप्रेसन हुन्; प्रकार पूर्वनिर्धारित मानबाट अनुमान गरिन्छ।
- `style_property` का मानहरू Python होइनन्, स्टाइलसिटका मान हुन्: `auto | none`, `0`, `true`।
- `alias` का लक्ष्यहरू `id.attribute` हुन्, एक तह मात्र गहिरो। उपनाम (alias) मार्फत असाइन गरिएको बाइन्डिङ उपनाम राख्ने विजेटको सन्दर्भमा मूल्याङ्कन हुन्छ।
- `class` ले बेससँग पहिल्यै भएको एट्रिब्युटको नाम लिनुपर्छ, र त्यसको मानले इम्पोर्टहरू मात्र प्रयोग गर्न सक्छ।
- `event Submitted` ले क्लासलाई `emits` प्रविष्टि र ह्यान्डलरको नाम `on_submitted` दिन्छ। Python आधा भागले पठाउने इभेन्ट Python मै घोषणा गरिन्छ, दुवैमा कहिल्यै होइन।

## ह्यान्डलरहरू

विजेटमा `on_<event>: statement` एक-लाइनको ह्यान्डलर हो। यसको एउटै आर्गुमेन्ट `event` हो; यसले सधैँ इभेन्ट उपभोग गर्छ। `await` अनुमति छ।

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

- लाइनले विजेटको क्लासले पठाउने इभेन्ट मात्र सम्हाल्न सक्छ (`Button` ले `ClickEvent` पठाउँछ, त्यसैले `on_click`)।
- एउटा स्टेटमेन्टभन्दा लामो जे पनि Python आधा भागमा मेथड हुन्छ, जसलाई लाइनले बोलाउँछ।
- ह्यान्डलरबाट संवाद बाकस सुरु गर्न, त्यसलाई `spawn` मा दिनुहोस्: `on_click: root.spawn(root.edit_link())`। ह्यान्डलरभित्र संवाद बाकसलाई कहिल्यै await नगर्नुहोस्।

`id` भएको हरेक बच्चा विजेटले त्यसको क्लासले पठाउने हरेक इभेन्टका लागि `on_<id>_<event>` मेथड पनि पाउँछ। जेनेरेट गरिएकोले केही गर्दैन; त्यसलाई Python आधा भागमा ओभरराइड गर्नुहोस्:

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

त्यो बच्चा विजेटमा स्पष्ट `on_click:` लाइनले `on_browse_click` को बाटोलाई प्रतिस्थापन गर्छ।

## इनलाइन बच्चा रूप

बच्चा विजेटको हेडले आफ्ना प्रोपर्टीहरू किवर्ड आर्गुमेन्टका रूपमा बोक्न सक्छ। हरेक आफूले जनाउने प्रोपर्टी लाइन बन्छ, त्यसैले नतिजा ब्लक रूपकै जस्तो हुन्छ। त्यसपछि पनि बडी आउन सक्छ।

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

हेडमा अनुमति नभएका: `id=`, `on_*=`, र ब्लकहरू (`style`, `keys`, `anchors`, `when`)। रुट ब्लकको इनलाइन रूप छैन।

## `style:`

कुनै पनि विजेटमा `style:` ब्लक त्यो विजेटका लागि मात्र स्टाइलसिट डिक्लेरेसनहरूको सेट हो। यो बिल्डको समयमा जाँचिन्छ; `$variables` प्रोग्राम चल्दा रिजल्भ हुन्छन्। [स्टाइलसिट](06-stylesheets.md) हेर्नुहोस्।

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

रुटमा मात्र: कम्पोनेन्टको कुञ्जी तालिका, कुञ्जी स्पेसिफिकेसनदेखि आदेशसम्म।

```nml
from navml.commands import CloseWindow, ZoomWindow
from navml.widgets.window import Window

LogWindow(Window):
    keys:
        escape: CloseWindow
        f5: ZoomWindow
        ctrl+k z: ZoomWindow
```

`ctrl+k z` कर्ड हो: क्रमैसँग दुई कुञ्जी। [इभेन्ट, आदेश र कुञ्जी](05-events-commands-keys.md) हेर्नुहोस्।

## `commands:`

रुटमा मात्र: यो कम्पोनेन्टले सम्हाल्ने आदेशहरू, हरेकका लागि एउटा स्टेटमेन्ट। आदेशमुनिका `enabled:` र `checked:` लाइनहरूले त्यो कहिले चल्न सक्छ र मेनुले त्यसमा टिक लगाउँछ कि लगाउँदैन भन्छन्।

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

हरेक लाइन आदेश पुर्‍याइने मेथडमा कम्पाइल हुन्छ (`on_zoom_window`, `on_clear`)। एकभन्दा बढी स्टेटमेन्ट चाहिने, वा आदेश अस्वीकार गर्नुपर्ने ह्यान्डलर Python मै रहन्छ।

## `anchors:`

विजेट कहाँ बस्छ, किनारहरूका रूपमा भनिएको। बिल्डले तिनलाई `x`/`y`/`width`/`height` बाइन्डिङमा बदल्छ।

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

| कुञ्जी | अर्थ |
|---|---|
| `left`, `top` | अभिभावकको सुरुको किनारबाट भित्रको दूरी |
| `right`, `bottom` | अभिभावकको अन्त्यको किनारबाट भित्रको दूरी; एक्लै भए विजेटले आफ्नो आकार राख्छ |
| `after: id + gap`, `below: id + gap` | सहोदर विजेटको अन्त्यको किनारभन्दा त्यति पर |
| `before: id + gap`, `above: id + gap` | सहोदर विजेटको सुरुको किनारभन्दा त्यति अगाडि |
| एउटै अक्षमा सुरु र अन्त्य | ती दुईबीच तन्काउँछ |
| `fill: N` | चारै भित्री दूरी |
| `center: horizontal`, `vertical`, `both` | अभिभावकको बीचमा |

एंकर गरिएको पक्षलाई प्रोपर्टी लाइनका रूपमा पनि लेख्न मिल्दैन। लेआउटका बच्चा विजेटहरू लेआउटले राख्छ र तिनले एंकर लिँदैनन्।

## `when` ब्लकहरू

`when CONDITION:` ले सर्त लागू रहँदासम्म विजेटका आफ्नै लाइनहरूलाई प्रतिस्थापन गर्ने प्रोपर्टी लाइनहरू (र बढीमा एउटा `anchors:` ब्लक) राख्छ। यसले प्रतिस्थापन गर्ने हरेक लाइन यसबाहिर पनि लेखिएको हुनुपर्छ।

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

धेरै `when` ब्लक भए: सर्त लागू हुने पहिलोले जित्छ।

## आरक्षित नामहरू

- `self`, `root`, `parent` र `event` को हरेक एक्सप्रेसनमा अर्थ हुन्छ; कुनै id, प्रोपर्टी वा इम्पोर्टले यी नाम लिन सक्दैन।
- `when` किवर्ड हो; कुनै प्रोपर्टी वा id को नाम यो हुन सक्दैन।
- जेनेरेटरले आफ्ना लागि लेख्ने सबै कुरा `_` बाट सुरु हुन्छ, त्यसैले अरू कुनै पनि नाम प्रयोग गर्न मिल्छ।

## क्याप्सनहरू अनुवाद हुन्छन्

`text`, `title`, `label_text`, `items` वा `prompt` लाई दिइएको स्ट्रिङ लिटरल स्वचालित रूपमा अनुवाद हुन्छ र भाषा परिवर्तनलाई पछ्याउँछ। अरू प्रोपर्टीका स्ट्रिङहरू (`key:`, `history_id:`) नाम हुन् र लेखिएझैँ रहन्छन्। [अनुवाद र दायाँबाट बायाँ पाठ](13-i18n.md) हेर्नुहोस्।
