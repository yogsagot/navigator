<!-- source: cef12f25ee01 -->
# FileList

फाइल संवाद बाकसका सूचीहरूमध्ये एउटा, त्यसका फाइलहरूको वा फोल्डरहरूको: DOS Navigator को `TFileList` र `TDirectoryList`। यो `FileItem` रेकर्डहरूको [ListViewer](list-viewer.md) हो, फोल्डरको नाम `/` मा टुङ्गिन्छ, र टाइप गर्दा यसमा खोजी हुन्छ। यसको छेउमा `FileInfoPane` जान्छ, फाइल संवाद बाकसका सूचीहरूमुनिका दुई लाइन, जसले ती कहाँ छन् र कर्सर केमा छ भन्छन्।

![दुई सूचीमा फोल्डर र फाइलहरू, तिनको मुनि "notes.md" को विवरण दिने सूचना प्यान](../../en/widgets/shots/file-list.svg)

## मार्कअपमा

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

सूचीहरू Python बाट `show(items)` ले भरिन्छन्, जसले माथिदेखि सूचीबद्ध गर्छ र खोजी नयाँ सिराबाट सुरु गर्छ। Enter वा डबल-क्लिकले वस्तुसहित `ChosenEvent` emit गर्छ, जुन Python आधा भागमा `on_files_chosen` र `on_dirs_chosen` को रूपमा पुग्छ। प्यानले प्रोग्रामले यसको `item` मा जे राख्छ त्यसैलाई पछ्याउँछ। [FileDialog](file-dialog.md) भनेको यी सबै जोडिएको रूप हो।

## Python मा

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

प्रोग्रामले प्रायः वास्तविक फोल्डर `scan(directory, wildcard, hidden)` ले पढ्छ, जसले दुवै आधा भाग उत्तरमा दिन्छ: मास्कसँग मिल्ने फाइलहरू, नामअनुसार, र `..` पहिले राखिएका फोल्डरहरू। यसले डिस्ककै प्रतीक्षा गर्छ, त्यसैले यसलाई थ्रेडमा पढ्नुहोस्, जसरी `FileDialog` ले [`Background`](../../../reference/navml/background.md#background) मार्फत गर्छ:

```python
from pathlib import Path

from navml.widgets.dialog.file_list import scan

files, dirs = scan(Path.home(), "*.md", hidden=False)
```

## प्रोपर्टीहरू

| प्रोपर्टी | पूर्वनिर्धारित | के हो |
|---|---|---|
| `items` | `[]` | सूचीबद्ध `FileItem` हरू; यसलाई `show()` ले भर्नुहोस्। |
| `search` | `""` | सूचीमा खोज्न टाइप गरिएको कुरा। |
| `framed`, `cursor`, `page_keys` | | [ListViewer](list-viewer.md) का जस्तै। |

`FileItem(name, is_dir, size=0, mtime=0.0)` भनेको सूचीले राख्ने र प्यानले देखाउने कुरा हो।

`FileInfoPane`:

| प्रोपर्टी | पूर्वनिर्धारित | के हो |
|---|---|---|
| `path` | `""` | पहिलो लाइन: सूचीबद्ध फोल्डर र मास्क। |
| `item` | `None` | दोस्रो लाइनमा विवरण दिइने प्रविष्टि: नाम, आकार वा *फोल्डर*, मिति। |
| `name_width` | `12` | नाम स्तम्भको चौडाइ: सूचीबद्ध सबैभन्दा लामो नाम, कम्तीमा बाह्र। |

प्यानले मिति कसरी लेख्छ भन्ने `FileInfoPane.stamp` हो, सेकेन्डहरूको एउटा फङ्सन (एप्लिकेसनले क्लासमै यसलाई नबदलेसम्म `DD-MM-YY HH:MM`)।

## इभेन्ट र कुञ्जीहरू

| कुञ्जी | के गर्छ |
|---|---|
| टाइप गर्दा | त्यसरी सुरु हुने पहिलो प्रविष्टिमा जान्छ, ठूलो वा सानो जुनसुकै अक्षरमा; कुनै पनि प्रविष्टि सुरु नहुने अक्षरलाई बेवास्ता गरिन्छ |
| Backspace | खोजिएको अन्तिम अक्षर फिर्ता लिन्छ |
| Up, Down, PgUp, PgDn, Home, End | सूचीमा जस्तै सर्छ, र खोजी नयाँ सिराबाट सुरु गर्छ |
| Enter, डबल-क्लिक | `ChosenEvent(item)` emit गर्छ (`on_chosen`, वा प्यारेन्टमा `on_<id>_chosen`) |

## यो पनि हेर्नुहोस्

- [लाइब्रेरी सन्दर्भमा `FileList`](../../../reference/navml/widgets/dialog/file_list/file_list.md#filelist)
- [FileDialog](file-dialog.md), [ListViewer](list-viewer.md)
- [संवाद बाकस र कन्ट्रोलहरू](../09-dialogs-and-controls.md)
