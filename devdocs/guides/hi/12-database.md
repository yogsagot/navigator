<!-- source: 2fab8761269f -->
# डेटाबेस

ऐप्लिकेशन जो कुछ याद रखती है और जो सेटिंग नहीं है -- इतिहास, बुकमार्क, विंडो की स्थितियाँ -- वह एक SQLite फ़ाइल में रहता है। टेबल `.nml` में एक *मॉडल दस्तावेज़* के रूप में घोषित की जाती है; जनरेट की गई क्लास ही पूरा API है। सब कुछ [`navkit.database`](../../reference/navkit/database.md) में है।

## मॉडल घोषित करना

मॉडल एक कंपोनेंट निर्देशिका है, जिसका `.nml` रूट [`Model`](../../reference/navkit/database.md#model) को एक्सटेंड करता है:

```nml
from navkit.database import Model
from datetime import datetime

#: A directory the user bookmarked.
Bookmark(Model):
    table: "bookmarks"              # default: the class name in snake_case
    #: Where it points.
    field path: str                 # no default: the type's empty value ("", 0, 0.0, False, b"")
    #: Shown in the menu.
    field label: str = ""
    field pinned: bool = False
    field added: datetime | None    # datetime and Path have no empty value: nullable, or give a default
    unique by_path: path
    index by_label: label, pinned
```

- फ़ील्ड के प्रकार: `str`, `int`, `float`, `bool`, `bytes`, `datetime`, `Path`। `| None` फ़ील्ड को nullable बनाता है।
- हर पंक्ति में एक पूर्णांक `id` होता है; किसी फ़ील्ड का यह नाम नहीं हो सकता।
- `unique NAME: columns` और `index NAME: columns` इंडेक्स बनाते हैं।
- `dropped: "old_column"` किसी कॉलम को हटाने का एकमात्र तरीका है।
- मॉडल दस्तावेज़ में केवल ये पंक्तियाँ होती हैं: कोई चाइल्ड, हैंडलर, `style:` या `keys:` नहीं।

इसे किसी पंजीकृत पैकेज की कंपोनेंट निर्देशिका (`navigator/models/bookmark/bookmark.nml`) में रखें और बिल्ड करें:

```sh
./venv/bin/python -m navml build navkit navml navigator
```

बिल्ड `bookmark_nml.py` लिखता है, जिसमें क्लास, उसके फ़ील्ड और `CREATE TABLE` स्टेटमेंट होते हैं। मेथड हाथ से लिखे आधे भाग, `bookmark.py`, में जाते हैं:

```python
from navkit.database import Model


class Bookmark(Model):
    @classmethod
    def remember(cls, path: str, label: str = "") -> "Bookmark":
        return cls.upsert(path=path, label=label)
```

## क्वेरी करना

पंक्तियों का उपयोग क्लास के ज़रिए होता है। इधर-उधर देने के लिए कोई सेशन या कनेक्शन नहीं है।

```python
Bookmark.create(path="/srv", label="Server")      # inserts; .id filled in
Bookmark.get(path="/srv")                          # one row or None
Bookmark.where(pinned=True).order("label").all()   # a list of rows
Bookmark.where(label__like="S%").values("path")    # one column
Bookmark.where(added=None).count()                 # None compares with IS
Bookmark.upsert(path="/srv", label="Srv")          # insert, or update the row a unique index finds
Bookmark.where(pinned=False).update(label="")      # returns how many rows
Bookmark.delete_where(path="/tmp")

row = Bookmark.get(path="/srv")
row.label = "Servers"
row.save()
row.delete()
```

[`Query`](../../reference/navkit/database.md#query) अपरिवर्तनीय (immutable) है और तब चलती है जब उस पर इटरेट किया जाए या उससे परिणाम माँगे जाएँ: `where()`, `order("-field")` (आगे का `-` अवरोही क्रम है), `limit()`, `offset()`, फिर `all()`, `first()`, `count()`, `exists()`, `values()`, `update()` या `delete()`। शर्तें `field=value` या `field__op=value` होती हैं, जिनमें `eq ne lt le gt ge like in` हैं। नाम मॉडल से जाँचे जाते हैं और हर मान एक पैरामीटर होता है।

<!-- test -->
```python
import sys
from pathlib import Path

from navkit.database import DATABASE
from navml.build import build

package = Path("notes_demo")
(package / "note").mkdir(parents=True)
(package / "__init__.py").write_text("import navml\nnavml.register(__name__)\n")
(package / "note" / "note.nml").write_text('''\
from navkit.database import Model

#: One note.
Note(Model):
    table: "notes"
    #: What it says.
    field title: str
    #: Whether it is done.
    field done: bool = False
    unique by_title: title
''')
build([package])  # writes note/note_nml.py and note/note.pyi
sys.path.insert(0, ".")
from notes_demo.note.note import Note

DATABASE.open("notes.db")
Note.create(title="milk")
Note.create(title="bread", done=True)
Note.upsert(title="milk", done=True)
assert Note.where(done=True).order("title").values("title") == ["bread", "milk"]
assert Note.count() == 2
DATABASE.open()  # back to an in-memory database
```

## ट्रांज़ैक्शन और कच्चा SQL

हर स्टेटमेंट अपने आप कमिट होता है। [`DATABASE.transaction()`](../../reference/navkit/database.md#databasetransaction) कई स्टेटमेंट को एक समूह में रखता है: सब या कुछ नहीं, और अंदर का ट्रांज़ैक्शन एक savepoint बन जाता है। [`DATABASE.execute(sql, params)`](../../reference/navkit/database.md#databaseexecute) उन चीज़ों के लिए रास्ता है जो क्वेरी नहीं कह सकती।

```python
from navkit.database import DATABASE

with DATABASE.transaction():
    for path in paths:
        Bookmark.upsert(path=path)
    Bookmark.where(pinned=False, label="").delete()

DATABASE.execute("SELECT path, COUNT(*) FROM bookmarks GROUP BY path").fetchall()
```

राइट छोटे होते हैं और लूप पर चलते हैं। बड़ा काम डिस्क के किसी भी दूसरे काम की तरह थ्रेड पर जाता है ([इवेंट लूप](02-event-loop.md)); कनेक्शन थ्रेडों में साझा होता है, और `transaction()` एक लॉक रखता है।

## फ़ाइल खोलना

[`DATABASE`](../../reference/navkit/database.md#database-1) एकमात्र इंस्टेंस है। [`open(path)`](../../reference/navkit/database.md#databaseopen) कनेक्ट करता है, और फ़ाइल न हो तो बनाता है; बिना आर्ग्युमेंट के यह `:memory:` खोलता है। प्रोग्राम के `main()` के सिवा इसे कोई नहीं खोलता: Navigator `$XDG_STATE_HOME/navigator/navigator.db` (वरना `~/.local/state/navigator/navigator.db`) इस्तेमाल करता है, और `nav --database PATH` एक सेशन के लिए दूसरी फ़ाइल। किसी भी `open()` से पहले इस्तेमाल किए गए मॉडल को इन-मेमोरी डेटाबेस मिलता है।

## मॉडल बदलना: माइग्रेशन

बिल्ड हर मॉडल की टेबल का एक फ़िंगरप्रिंट सहेजता है। किसी प्रोसेस में पहली बार किसी मॉडल का उपयोग होने पर उसके फ़िंगरप्रिंट की तुलना फ़ाइल में दर्ज फ़िंगरप्रिंट से की जाती है; केवल अलग होने पर ही लाइव टेबल की जाँच होती है और उसे अद्यतन किया जाता है:

- न मिलने वाली टेबल बनाई जाती है, नया फ़ील्ड `ADD COLUMN` बनता है,
- इंडेक्स हटाकर फिर से बनाए जाते हैं,
- बदला हुआ कॉलम प्रकार, या `dropped:` वाला कॉलम, पंक्तियों की कॉपी करते हुए टेबल को फिर से बनाता है,
- **जिस कॉलम का मॉडल अब उल्लेख नहीं करता, वह रखा जाता है**, ताकि पुराना प्रोग्राम नई फ़ाइल का उपयोग अब भी कर सके।

हर फ़ील्ड का एक डिफ़ॉल्ट होता है, और इसी से पुराने मॉडल की लिखी पंक्तियाँ मान्य बनी रहती हैं। इसलिए टेबल बदलने के लिए `.nml` संपादित करें और फिर से बिल्ड करें: `navml build --check` उस मॉडल की रिपोर्ट करता है जिसका जनरेट किया गया आधा भाग पुराना हो चुका है।

<!-- test -->
```python
from navkit.database import DATABASE, Field, Model, ddl_for, fingerprint


def model(*fields):
    """A model class the way the build writes one."""
    ddl = ddl_for("tasks", fields)
    return type("Task", (Model,), {"__table__": "tasks", "__fields__": fields,
                                   "__ddl__": ddl, "__schema__": fingerprint(ddl)})


DATABASE.open("tasks.db")
Old = model(Field("title", str, ""))
Old.create(title="write docs")

DATABASE.open("tasks.db")  # a later start, with a newer model
New = model(Field("title", str, ""), Field("priority", int, 0))
task = New.get(title="write docs")
assert task.priority == 0  # the column was added, with its default
DATABASE.open()
```

## टेस्ट में

Navigator का टेस्ट सूट हर टेस्ट के आसपास एक नया `:memory:` डेटाबेस खोलता है, ताकि कुछ भी डिस्क तक न पहुँचे और कोई टेस्ट दूसरे की पंक्तियाँ न देखे। जिस टेस्ट को फ़ाइल चाहिए, वह `tmp_path` के नीचे एक फ़ाइल खोलता है; उसी पथ को फिर से खोलना पुनः आरंभ का काम करता है। प्लगइन के टेस्ट को यही `navigator.testing.Sandbox` से मिलता है ([टेस्टिंग](16-testing.md))।
