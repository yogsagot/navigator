<!-- source: cef12f25ee01 -->
# FileList

फ़ाइल संवाद बॉक्स की सूचियों में से एक, उसकी फ़ाइलें या उसकी निर्देशिकाएँ: DOS Navigator के `TFileList` और `TDirectoryList`। यह `FileItem` रिकॉर्डों का एक [ListViewer](list-viewer.md) है, जिसमें निर्देशिका का नाम `/` पर समाप्त होता है, और टाइप करने से इसमें खोज होती है। इसके साथ `FileInfoPane` आता है: फ़ाइल संवाद बॉक्स की सूचियों के नीचे की दो पंक्तियाँ, जो बताती हैं कि सूचियाँ कहाँ हैं और कर्सर किस पर है।

![दो सूचियों में निर्देशिकाएँ और फ़ाइलें, उनके नीचे जानकारी पट्टी "notes.md" का विवरण देती हुई](../../en/widgets/shots/file-list.svg)

## मार्कअप में

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.file_list import FileInfoPane, FileList
from navml.widgets.dialog.label import Label

#: Pick a file from one directory.
PickDialog(Dialog):
    modal_width: 50
    modal_height: 16
    title: "Pick a file"

    Label:
        x: 2
        y: 2
        width: dirs.width
        text: "~D~irectories"
        link: dirs

    FileList:
        id: dirs
        framed: False
        x: 3
        y: 3
        width: 14
        height: 6

    Label:
        x: 19
        y: 2
        width: files.width
        text: "~F~iles"
        link: files

    FileList:
        id: files
        framed: False
        x: 20
        y: 3
        height: 6
        anchors:
            right: 3

    FileInfoPane:
        id: info
        y: 9
        height: 2
        anchors:
            left: 1
            right: 1
```

सूचियाँ Python से `show(items)` द्वारा भरी जाती हैं, जो ऊपर से सूचीबद्ध करता है और खोज नए सिरे से शुरू करता है। Enter या डबल क्लिक आइटम के साथ `ChosenEvent` भेजता है, जो Python आधे भाग तक `on_files_chosen` और `on_dirs_chosen` के रूप में पहुँचता है। जानकारी पट्टी वही दिखाती है जो प्रोग्राम उसके `item` में रखता है। [FileDialog](file-dialog.md) यह सब जुड़ा हुआ रूप है।

## Python में

<!-- shot: 54x18 -->
```python
import time

from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.file_list import FileInfoPane, FileItem, FileList
from navml.widgets.dialog.label import Label

WHEN = time.mktime((2026, 11, 3, 14, 20, 0, 0, 0, -1))


def example() -> Dialog:
    dialog = Dialog(title="Pick a file", modal_width=50, modal_height=16)
    dirs = FileList(parent=dialog, x=3, y=3, width=14, height=6, framed=False)
    files = FileList(parent=dialog, x=20, y=3, width=27, height=6, framed=False)
    Label(parent=dialog, x=2, y=2, width=14, text="~D~irectories", link=dirs)
    Label(parent=dialog, x=19, y=2, width=27, text="~F~iles", link=files)
    info = FileInfoPane(parent=dialog, x=1, y=9, width=48, height=2)

    dirs.show([FileItem("..", True, 0, WHEN), FileItem("drafts", True, 0, WHEN), FileItem("images", True, 0, WHEN)])
    files.show([
        FileItem("chapter-1.md", False, 18_204, WHEN),
        FileItem("chapter-2.md", False, 21_977, WHEN),
        FileItem("notes.md", False, 3_412, WHEN),
        FileItem("outline.txt", False, 960, WHEN),
    ])
    files.cursor = 2
    info.path = "/home/ann/book/*"
    info.item = files.selected
    return dialog
```

प्रोग्राम आमतौर पर `scan(directory, wildcard, hidden)` से कोई असली निर्देशिका पढ़ता है, जो दोनों भाग लौटाता है: वाइल्डकार्ड से मेल खाने वाली फ़ाइलें, नाम के क्रम में, और निर्देशिकाएँ, जिनमें `..` सबसे पहले है। यह डिस्क की प्रतीक्षा करता है, इसलिए इसे किसी थ्रेड पर पढ़ें, जैसे `FileDialog` [`Background`](../../../reference/navml/background.md#background) के ज़रिए करता है:

```python
from pathlib import Path

from navml.widgets.dialog.file_list import scan

files, dirs = scan(Path.home(), "*.md", hidden=False)
```

## प्रॉपर्टी

| प्रॉपर्टी | डिफ़ॉल्ट | यह क्या है |
|---|---|---|
| `items` | `[]` | सूचीबद्ध `FileItem`; इसे `show()` से भरें। |
| `search` | `""` | सूची में खोजने के लिए जो टाइप किया गया है। |
| `framed`, `cursor`, `page_keys` | | [ListViewer](list-viewer.md) की तरह। |

`FileItem(name, is_dir, size=0, mtime=0.0)` वह है जो सूची रखती है और जानकारी पट्टी दिखाती है।

`FileInfoPane`:

| प्रॉपर्टी | डिफ़ॉल्ट | यह क्या है |
|---|---|---|
| `path` | `""` | पहली पंक्ति: सूचीबद्ध निर्देशिका और वाइल्डकार्ड। |
| `item` | `None` | दूसरी पंक्ति पर वर्णित प्रविष्टि: नाम, आकार या *निर्देशिका*, तारीख़। |
| `name_width` | `12` | नाम कॉलम की चौड़ाई: सूचीबद्ध सबसे लंबा नाम, कम से कम बारह। |

जानकारी पट्टी तारीख़ कैसे लिखती है, यह `FileInfoPane.stamp` तय करता है, जो सेकंडों का एक फ़ंक्शन है (`DD-MM-YY HH:MM`, जब तक ऐप्लिकेशन क्लास पर इसे बदल न दे)।

## इवेंट और कुंजियाँ

| कुंजी | यह क्या करती है |
|---|---|
| टाइप करना | उस पहली प्रविष्टि पर ले जाता है जो ऐसे शुरू होती है, किसी भी केस में; जिस अक्षर से कुछ शुरू नहीं होता, उसे अनदेखा किया जाता है |
| Backspace | खोजा गया अंतिम अक्षर वापस लेती है |
| Up, Down, PgUp, PgDn, Home, End | सूची की तरह कर्सर ले जाती हैं, और खोज नए सिरे से शुरू करती हैं |
| Enter, डबल क्लिक | `ChosenEvent(item)` भेजते हैं (`on_chosen`, या पैरेंट पर `on_<id>_chosen`) |

## यह भी देखें

- [लाइब्रेरी संदर्भ में `FileList`](../../../reference/navml/widgets/dialog/file_list/file_list.md#filelist)
- [FileDialog](file-dialog.md), [ListViewer](list-viewer.md)
- [संवाद बॉक्स और कंट्रोल](../09-dialogs-and-controls.md)
