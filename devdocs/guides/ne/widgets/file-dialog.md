<!-- source: f2df04e013b9 -->
# FileDialog

फाइलको नाम दिनका लागि पूरै संवाद बाकस, टाइप गरेर वा यो रहेको डाइरेक्टरीबाट छानेर: DOS Navigator को `TFileDialog`। यसमा इतिहास भएको नाम लाइन, डाइरेक्टरीहरूको एउटा र फाइलहरूको अर्को [FileList](file-list.md), जानकारी फलक, र OK, Cancel र Help हुन्छन्। चलाउनुहोस्, यसले पूरा पथ वा `None` जवाफ दिन्छ।

![पुस्तकको डाइरेक्टरी सूचीबद्ध गरिरहेको फाइल संवाद बाकस, कर्सर "notes.md" मा](../../en/widgets/shots/file-dialog.svg)

## मार्कअपमा

`FileDialog` आफैँ एउटा मार्कअप कम्पोनेन्ट हो, त्यसैले उही आकारको संवाद बाकस यसबाट व्युत्पन्न हुने डकुमेन्ट हो। यसका चाइल्डहरूले आफ्ना id राख्छन्: `target` (नामको [Field](field.md)), `dirs` र `files` (सूचीहरू), `info` (फलक), र `pick`, `abandon` र `helper` (बटनहरू)।

```nml
from navml.widgets.dialog.file_dialog import FileDialog

#: Save a palette: the same dialog, its button called Save.
SavePaletteDialog(FileDialog):
    title: "Save palette"
```

```python
from navml.widgets.dialog.file_dialog import FileDialog


class SavePaletteDialog(FileDialog):  # the hand-written half
    def __init__(self, **kwargs) -> None:
        super().__init__(label="~F~ile name", wildcard="*.nss", ok_text="~S~ave", **kwargs)
```

## Python मा

<!-- shot: 64x21 -->
```python
import os
import tempfile
import time
from pathlib import Path

from navml.widgets.dialog.file_dialog import FileDialog

WHEN = time.mktime((2026, 11, 3, 14, 20, 0, 0, 0, -1))


def example() -> FileDialog:
    with tempfile.TemporaryDirectory() as scratch:
        book = Path(scratch)
        for name in ("drafts", "images"):
            (book / name).mkdir()
        for name, size in (("chapter-1.md", 18_204), ("chapter-2.md", 21_977),
                           ("notes.md", 3_412), ("outline.txt", 960)):
            (book / name).write_bytes(b"x" * size)
            os.utime(book / name, (WHEN, WHEN))
        for name in ("drafts", "images"):
            os.utime(book / name, (WHEN, WHEN))
        # The dialog reads the directory here, in its constructor.
        return FileDialog(title="Open file", label="~F~ile name", history_id="open_file", directory=book)
```

चित्र जहाँ पनि उस्तै होस् भनेर उदाहरणले आफ्नै डाइरेक्टरी बनाउँछ। प्रोग्रामले वास्तविक डाइरेक्टरीको नाम दिन्छ:

```python
from navml.widgets.dialog.file_dialog import FileDialog


async def open_file(app) -> None:
    dialog = FileDialog(title="Open file", label="~F~ile name", history_id="open_file",
                        directory="~/book", wildcard="*.md")
    path = await dialog.execute(app)       # a full path as a string, or None
    if path is not None:
        ...
```

`execute` लाई टास्कबाट await गरिन्छ, ह्यान्डलरभित्र कहिल्यै होइन: ह्यान्डलरले यसलाई `self.spawn(open_file(app))` ले सुरु गर्छ (किन भन्ने कुरा [Dialog](dialog.md) ले बताउँछ)।

OK ले के गर्छ भन्ने कुरा नाम लाइनमा के लेखिएको छ त्यसमा निर्भर हुन्छ, सूचीबद्ध डाइरेक्टरीको सापेक्ष पढिन्छ:

- वाइल्डकार्ड (`*.txt`) ले डाइरेक्टरीलाई त्यसैद्वारा सूचीबद्ध गर्छ, र संवाद बाकस खुलै रहन्छ;
- डाइरेक्टरी सूचीबद्ध हुन्छ, र संवाद बाकस खुलै रहन्छ;
- अवस्थित डाइरेक्टरीभित्रको नामले संवाद बाकसलाई त्यो पथसहित बन्द गर्छ;
- अरू जुनसुकै कुरा रिपोर्ट गरिन्छ, र लाइन फेरि टाइप गर्नुपर्छ।

किबोर्ड भएको सूचीले कर्सर सर्दै जाँदा आफ्नो प्रविष्टि नाम लाइन र जानकारी फलकमा राख्छ। पूरा पथ `history_id` इतिहासमा रेकर्ड हुन्छ, त्यसैले लाइनको `▐↓▌` ले पहिले खोलिएका फाइलहरू ड्रप गर्छ।

## कन्स्ट्रक्टर

| कुञ्जीशब्द | पूर्वनिर्धारित | के हो |
|---|---|---|
| `title` | `"Open file"` | फ्रेमको शीर्षक। |
| `label` | `"~N~ame"` | नाम लाइनलाई के भनिन्छ। |
| `history_id` | `""` | पूरा पथ रेकर्ड हुने इतिहास; लाइनको `▐↓▌` ले यसलाई ड्रप गर्छ। |
| `directory` | हालको | पहिले सूचीबद्ध हुने डाइरेक्टरी। |
| `wildcard` | `"*"` | कुन फाइलहरू सूचीबद्ध हुन्छन्। |
| `hidden` | `False` | थोप्लोबाट सुरु हुने नामहरू सूचीबद्ध हुन्छन् कि हुँदैनन्। |
| `ok_text` | `"O~K~"` | OK बटनको क्याप्सन (*Open*, *Save*)। |
| `unlisted` | `None` | यो संवाद बाकसले सूचीबद्ध गर्न नसक्ने ठाउँ (अर्को प्रोग्रामको ड्राइभ): सूचीहरू खाली रहन्छन्, र लाइनको जवाफ टाइप गरिएजस्तै दिइन्छ। |

निर्माणपछि, `directory` र `wildcard` सूचीबद्ध भइरहेको कुरा हुन्, र `file_name()` पूरा पथका रूपमा लाइन हो।

## कुञ्जीहरू

| कुञ्जी | के गर्छ |
|---|---|
| Enter, वा सूचीमा डबल-क्लिक | OK |
| Tab, Shift+Tab | अर्को वा अघिल्लो कन्ट्रोल; खाली *Files* सूची छोडिन्छ |
| Left, Right | अघिल्लो वा अर्को कन्ट्रोल, नाम लाइनमा किबोर्ड हुँदा बाहेक |
| नाम लाइनमा Down | यसको इतिहास ड्रप गर्छ |
| सूचीमा टाइप गर्नु | त्यसमा खोज्छ ([FileList](file-list.md)) |
| F1, Help | `Help` आदेश, एप्लिकेसनले सम्हाल्नका लागि |

## यो पनि हेर्नुहोस्

- [लाइब्रेरी सन्दर्भमा `FileDialog`](../../../reference/navml/widgets/dialog/file_dialog/file_dialog.md#filedialog)
- [FileList](file-list.md), [HistoryList](history-list.md), [Dialog](dialog.md)
- [संवाद बाकस र कन्ट्रोलहरू](../09-dialogs-and-controls.md)
