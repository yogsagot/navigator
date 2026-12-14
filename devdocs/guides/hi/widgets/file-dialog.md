<!-- source: f2df04e013b9 -->
# FileDialog

फ़ाइल का नाम देने के लिए पूरा संवाद बॉक्स, टाइप करके या उसी डायरेक्टरी से चुनकर जिसमें वह है: DOS Navigator का `TFileDialog`। इसमें इतिहास वाली एक नाम पंक्ति, डायरेक्टरियों की एक और फ़ाइलों की एक [FileList](file-list.md), एक जानकारी पैन, और OK, *रद्द करें* और *सहायता* बटन होते हैं। इसे चलाएँ और यह पूरा पाथ उत्तर देता है, या `None`।

![किसी किताब की डायरेक्टरी दिखाता फ़ाइल संवाद बॉक्स, कर्सर "notes.md" पर](../../en/widgets/shots/file-dialog.svg)

## मार्कअप में

`FileDialog` स्वयं एक मार्कअप कंपोनेंट है, इसलिए उसी आकार का संवाद बॉक्स उससे व्युत्पन्न एक दस्तावेज़ होता है। इसके चाइल्ड अपने id रखते हैं: `target` (नाम वाला [Field](field.md)), `dirs` और `files` (सूचियाँ), `info` (पैन), और `pick`, `abandon` और `helper` (बटन)।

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

## Python में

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

उदाहरण अपनी ही एक डायरेक्टरी बनाता है ताकि चित्र हर जगह एक जैसा हो। कोई प्रोग्राम असली डायरेक्टरी का नाम देता है:

```python
from navml.widgets.dialog.file_dialog import FileDialog


async def open_file(app) -> None:
    dialog = FileDialog(title="Open file", label="~F~ile name", history_id="open_file",
                        directory="~/book", wildcard="*.md")
    path = await dialog.execute(app)       # a full path as a string, or None
    if path is not None:
        ...
```

`execute` को किसी टास्क से await किया जाता है, कभी हैंडलर के भीतर नहीं: हैंडलर इसे `self.spawn(open_file(app))` से शुरू करता है ([Dialog](dialog.md) बताता है क्यों)।

OK क्या करता है, यह इस पर निर्भर है कि नाम पंक्ति में क्या लिखा है, जिसे दिखाई गई डायरेक्टरी के सापेक्ष पढ़ा जाता है:

- वाइल्डकार्ड (`*.txt`) डायरेक्टरी को उसके माध्यम से दिखाता है, और संवाद बॉक्स खुला रहता है;
- डायरेक्टरी दिखाई जाती है, और संवाद बॉक्स खुला रहता है;
- किसी मौजूद डायरेक्टरी में कोई नाम संवाद बॉक्स को उस पाथ के साथ बंद कर देता है;
- बाकी किसी भी चीज़ की सूचना दी जाती है, और पंक्ति फिर से टाइप करनी होती है।

जिस सूची के पास कीबोर्ड है, वह कर्सर चलने पर अपनी प्रविष्टि नाम पंक्ति और जानकारी पैन में डालती है। पूरा पाथ `history_id` वाले इतिहास में दर्ज होता है, इसलिए पंक्ति का `▐↓▌` पहले खोली गई फ़ाइलों की सूची खोलता है।

## कंस्ट्रक्टर

| कीवर्ड | डिफ़ॉल्ट | यह क्या है |
|---|---|---|
| `title` | `"Open file"` | फ़्रेम का शीर्षक। |
| `label` | `"~N~ame"` | नाम पंक्ति का नाम। |
| `history_id` | `""` | वह इतिहास जिसमें पूरा पाथ दर्ज होता है; पंक्ति का `▐↓▌` उसे खोलता है। |
| `directory` | वर्तमान डायरेक्टरी | पहले दिखाई जाने वाली डायरेक्टरी। |
| `wildcard` | `"*"` | कौन-सी फ़ाइलें दिखाई जाती हैं। |
| `hidden` | `False` | क्या बिंदु से शुरू होने वाले नाम दिखाए जाते हैं। |
| `ok_text` | `"O~K~"` | OK बटन का कैप्शन (*खोलें*, *सहेजें*)। |
| `unlisted` | `None` | ऐसी जगह जिसे यह संवाद बॉक्स नहीं दिखा सकता (किसी दूसरे प्रोग्राम की ड्राइव): सूचियाँ खाली रहती हैं, और पंक्ति का उत्तर वैसा ही दिया जाता है जैसा टाइप किया गया। |

बनने के बाद `directory` और `wildcard` वह हैं जो दिखाया जा रहा है, और `file_name()` पंक्ति को पूरे पाथ के रूप में देता है।

## कुंजियाँ

| कुंजी | यह क्या करती है |
|---|---|
| Enter, या किसी सूची में डबल क्लिक | OK |
| Tab, Shift+Tab | अगला या पिछला कंट्रोल; खाली *फ़ाइलें* सूची छोड़ दी जाती है |
| Left, Right | पिछला या अगला कंट्रोल, सिवाय तब जब कीबोर्ड नाम पंक्ति के पास हो |
| नाम पंक्ति में Down | उसका इतिहास खोलें |
| किसी सूची में टाइप करना | उसमें खोजें ([FileList](file-list.md)) |
| F1, *सहायता* | `Help` कमांड, ऐप्लिकेशन के संभालने के लिए |

## यह भी देखें

- [लाइब्रेरी संदर्भ में `FileDialog`](../../../reference/navml/widgets/dialog/file_dialog/file_dialog.md#filedialog)
- [FileList](file-list.md), [HistoryList](history-list.md), [Dialog](dialog.md)
- [संवाद बॉक्स और कंट्रोल](../09-dialogs-and-controls.md)
