<!-- source: 2fab8761269f -->
# डाटाबेस

एप्लिकेसनले सम्झने तर सेटिङ नभएका कुराहरू -- इतिहास, बुकमार्क, विन्डोका स्थानहरू -- एउटै SQLite फाइलमा रहन्छन्। तालिका `.nml` मा *मोडेल डकुमेन्ट* का रूपमा घोषणा गरिन्छ; जेनेरेट गरिएको क्लास नै पूरा API हो। सबै कुरा [`navkit.database`](../../reference/navkit/database.md) मा छ।

## मोडेल घोषणा गर्ने

मोडेल एउटा कम्पोनेन्ट फोल्डर हो जसको `.nml` रुटले [`Model`](../../reference/navkit/database.md#model) लाई एक्सटेन्ड गर्छ:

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

- फिल्डका प्रकारहरू: `str`, `int`, `float`, `bool`, `bytes`, `datetime`, `Path`। `| None` ले फिल्डलाई nullable बनाउँछ।
- हरेक पङ्क्तिको पूर्णाङ्क `id` हुन्छ; कुनै फिल्डको नाम यो राख्न मिल्दैन।
- `unique NAME: columns` र `index NAME: columns` ले इन्डेक्सहरू बनाउँछन्।
- `dropped: "old_column"` स्तम्भ हटाउने एक मात्र तरिका हो।
- मोडेल डकुमेन्टमा यी लाइनहरू मात्र हुन्छन्: कुनै चाइल्ड, ह्यान्डलर, `style:` वा `keys:` हुँदैनन्।

यसलाई दर्ता गरिएको प्याकेजको कम्पोनेन्ट फोल्डरमा राख्नुहोस् (`navigator/models/bookmark/bookmark.nml`) र बिल्ड गर्नुहोस्:

```sh
./venv/bin/python -m navml build navkit navml navigator
```

बिल्डले क्लास, यसका फिल्डहरू र `CREATE TABLE` स्टेटमेन्टहरूसहित `bookmark_nml.py` लेख्छ। मेथडहरू हातले लेखिएको आधा भाग, `bookmark.py` मा जान्छन्:

```python
from navkit.database import Model


class Bookmark(Model):
    @classmethod
    def remember(cls, path: str, label: str = "") -> "Bookmark":
        return cls.upsert(path=path, label=label)
```

## क्वेरी गर्ने

पङ्क्तिहरू क्लासमार्फत प्रयोग गरिन्छन्। यताउता पठाउनुपर्ने कुनै सेसन वा कनेक्सन छैन।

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

[`Query`](../../reference/navkit/database.md#query) अपरिवर्तनीय (immutable) हुन्छ र इटरेट गर्दा वा नतिजा माग्दा चल्छ: `where()`, `order("-field")` (अगाडिको `-` घट्दो क्रम हो), `limit()`, `offset()`, अनि `all()`, `first()`, `count()`, `exists()`, `values()`, `update()` वा `delete()`। सर्तहरू `field=value` वा `field__op=value` हुन्, `eq ne lt le gt ge like in` सहित। नामहरू मोडेलसँग जाँचिन्छन् र हरेक मान प्यारामिटर हुन्छ।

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

## ट्रान्ज्याक्सन र कच्चा SQL

हरेक स्टेटमेन्ट आफैँ कमिट हुन्छ। [`DATABASE.transaction()`](../../reference/navkit/database.md#databasetransaction) ले धेरैलाई समूहमा राख्छ: सबै वा केही पनि होइन, भित्रको (nested) ट्रान्ज्याक्सन सेभपोइन्ट बन्छ। [`DATABASE.execute(sql, params)`](../../reference/navkit/database.md#databaseexecute) क्वेरीले भन्न नसक्ने कुराका लागि बाहिर निस्कने बाटो हो।

```python
from navkit.database import DATABASE

with DATABASE.transaction():
    for path in paths:
        Bookmark.upsert(path=path)
    Bookmark.where(pinned=False, label="").delete()

DATABASE.execute("SELECT path, COUNT(*) FROM bookmarks GROUP BY path").fetchall()
```

लेखाइहरू साना हुन्छन् र लुपमै चल्छन्। ठूलो काम अरू कुनै पनि डिस्क कामझैँ थ्रेडमा जान्छ ([इभेन्ट लुप](02-event-loop.md)); कनेक्सन थ्रेडहरूबीच साझा हुन्छ, र `transaction()` ले लक समात्छ।

## फाइल खोल्ने

[`DATABASE`](../../reference/navkit/database.md#database-1) एक मात्र इन्स्ट्यान्स हो। [`open(path)`](../../reference/navkit/database.md#databaseopen) ले फाइल बनाउँदै कनेक्ट गर्छ; आर्गुमेन्ट नभए यसले `:memory:` खोल्छ। प्रोग्रामको `main()` बाहेक कसैले यसलाई खोल्दैन: Navigator ले `$XDG_STATE_HOME/navigator/navigator.db` (नभए `~/.local/state/navigator/navigator.db`) प्रयोग गर्छ, र `nav --database PATH` ले एउटा सेसनका लागि अर्को फाइल। कुनै `open()` अघि प्रयोग गरिएको मोडेलले मेमोरीभित्रको डाटाबेस पाउँछ।

## मोडेल बदल्ने: माइग्रेसन

बिल्डले हरेक मोडेलको तालिकाको फिंगरप्रिन्ट राख्छ। प्रोसेसमा मोडेल पहिलोपटक प्रयोग हुँदा, यसको फिंगरप्रिन्ट फाइलमा रेकर्ड गरिएकोसँग तुलना गरिन्छ; ती फरक भएमा मात्र सक्रिय तालिका जाँचिन्छ र अद्यावधिक गरिन्छ:

- नभएको तालिका बनाइन्छ, नयाँ फिल्ड `ADD COLUMN` बन्छ,
- इन्डेक्सहरू हटाएर फेरि बनाइन्छन्,
- स्तम्भको प्रकार बदलिएमा, वा `dropped:` भएमा, पङ्क्तिहरू प्रतिलिपि गर्दै तालिका फेरि बनाइन्छ,
- **मोडेलले अब उल्लेख नगर्ने स्तम्भ राखिन्छ**, ताकि पुरानो प्रोग्रामले अझै नयाँ फाइल प्रयोग गर्न सकोस्।

हरेक फिल्डको पूर्वनिर्धारित मान हुन्छ, जसले गर्दा पुरानो मोडेलले लेखेका पङ्क्तिहरू मान्य रहन्छन्। त्यसैले तालिका बदल्न, `.nml` सम्पादन गर्नुहोस् र फेरि बिल्ड गर्नुहोस्: `navml build --check` ले जेनेरेट गरिएको आधा भाग पुरानो भएको मोडेल रिपोर्ट गर्छ।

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

## टेस्टहरूमा

Navigator को टेस्ट सुइटले हरेक टेस्टका लागि नयाँ `:memory:` डाटाबेस खोल्छ, ताकि केही पनि डिस्कमा नपुगोस् र कुनै टेस्टले अर्कोका पङ्क्तिहरू नदेखोस्। फाइल चाहिने टेस्टले `tmp_path` मुनि एउटा खोल्छ; उही पथ फेरि खोल्नु पुनः सुरुको काम गर्छ। प्लगइनका टेस्टहरूले `navigator.testing.Sandbox` बाट उही पाउँछन् ([टेस्टिङ](16-testing.md))।
