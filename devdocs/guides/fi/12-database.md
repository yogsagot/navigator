<!-- source: 2fab8761269f -->
# Tietokanta

Se, mitä sovellus muistaa ja mikä ei ole asetus -- historiat, kirjanmerkit, ikkunoiden sijainnit --, on yhdessä
SQLite-tiedostossa. Taulu esitellään `.nml`-tiedostossa *mallidokumenttina*; generoitu luokka on koko API. Kaikki on
moduulissa [`navkit.database`](../../reference/navkit/database.md).

## Mallin esittely

Malli on komponenttihakemisto, jonka `.nml`-juuri periytyy luokasta
[`Model`](../../reference/navkit/database.md#model):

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

- Kenttätyypit: `str`, `int`, `float`, `bool`, `bytes`, `datetime`, `Path`. `| None` sallii kentälle NULL-arvon.
- Jokaisella rivillä on kokonaislukuarvoinen `id`; kenttää ei saa nimetä niin.
- `unique NAME: columns` ja `index NAME: columns` luovat indeksejä.
- `dropped: "old_column"` on ainoa tapa poistaa sarake.
- Mallidokumentti sisältää vain näitä rivejä: ei lapsia, käsittelijöitä eikä `style:`- tai `keys:`-lohkoja.

Sijoita se rekisteröidyn paketin komponenttihakemistoon (`navigator/models/bookmark/bookmark.nml`) ja aja build:

```sh
./venv/bin/python -m navml build navkit navml navigator
```

Build kirjoittaa tiedoston `bookmark_nml.py`, jossa ovat luokka, sen kentät ja `CREATE TABLE` -lauseet. Metodit
kuuluvat käsin kirjoitettuun puoliskoon, `bookmark.py`:

```python
from navkit.database import Model


class Bookmark(Model):
    @classmethod
    def remember(cls, path: str, label: str = "") -> "Bookmark":
        return cls.upsert(path=path, label=label)
```

## Kyselyt

Rivejä käytetään luokan kautta. Istuntoa tai yhteyttä ei tarvitse kuljettaa mukana.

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

[`Query`](../../reference/navkit/database.md#query) on muuttumaton, ja se suoritetaan, kun sitä iteroidaan tai siltä
pyydetään tuloksia: `where()`, `order("-field")` (alussa oleva `-` tarkoittaa laskevaa järjestystä), `limit()`,
`offset()`, sitten `all()`, `first()`, `count()`, `exists()`, `values()`, `update()` tai `delete()`. Ehdot ovat muotoa
`field=value` tai `field__op=value`, ja operaattorit ovat `eq ne lt le gt ge like in`. Nimet tarkistetaan mallia
vasten, ja jokainen arvo on parametri.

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

## Transaktiot ja raaka SQL

Jokainen lause vahvistetaan (commit) erikseen.
[`DATABASE.transaction()`](../../reference/navkit/database.md#databasetransaction) ryhmittää useita: kaikki tai ei
mitään, ja sisäkkäisestä tulee tallennuspiste (savepoint).
[`DATABASE.execute(sql, params)`](../../reference/navkit/database.md#databaseexecute) on pakotie sille, mitä kysely ei
pysty ilmaisemaan.

```python
from navkit.database import DATABASE

with DATABASE.transaction():
    for path in paths:
        Bookmark.upsert(path=path)
    Bookmark.where(pinned=False, label="").delete()

DATABASE.execute("SELECT path, COUNT(*) FROM bookmarks GROUP BY path").fetchall()
```

Kirjoitukset ovat pieniä ja suoritetaan silmukassa. Massatyö siirretään säikeeseen kuten mikä tahansa muu levytyö
([Tapahtumasilmukka](02-event-loop.md)); yhteys on jaettu säikeiden kesken, ja `transaction()` pitää lukkoa.

## Tiedoston avaaminen

[`DATABASE`](../../reference/navkit/database.md#database-1) on ainoa instanssi.
[`open(path)`](../../reference/navkit/database.md#databaseopen) muodostaa yhteyden ja luo tiedoston tarvittaessa;
ilman argumenttia se avaa `:memory:`-tietokannan. Mikään muu kuin ohjelman `main()` ei avaa sitä: Navigator käyttää
tiedostoa `$XDG_STATE_HOME/navigator/navigator.db` (muuten `~/.local/state/navigator/navigator.db`), ja
`nav --database PATH` käyttää toista tiedostoa yhden istunnon ajan. Malli, jota käytetään ennen yhtään
`open()`-kutsua, saa muistinvaraisen tietokannan.

## Mallin muuttaminen: migraatio

Build tallentaa sormenjäljen jokaisen mallin taulusta. Kun mallia käytetään prosessissa ensimmäisen kerran, sen
sormenjälkeä verrataan tiedostoon tallennettuun; vain jos ne eroavat, elävä taulu tutkitaan ja päivitetään ajan
tasalle:

- puuttuva taulu luodaan, uudesta kentästä tulee `ADD COLUMN`,
- indeksit pudotetaan ja luodaan uudelleen,
- muuttunut saraketyyppi tai `dropped:`-sarake rakentaa taulun uudelleen ja kopioi rivit,
- **sarake, jota malli ei enää mainitse, säilytetään**, jotta vanhempi ohjelma voi yhä käyttää uudempaa tiedostoa.

Jokaisella kentällä on oletusarvo, ja juuri se pitää vanhemman mallin kirjoittamat rivit kelvollisina. Taulun
muuttamiseksi siis muokkaa `.nml`-tiedostoa ja aja build uudelleen: `navml build --check` ilmoittaa mallista, jonka
generoitu puolisko on vanhentunut.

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

## Testeissä

Navigatorin testisarja avaa tuoreen `:memory:`-tietokannan jokaista testiä varten, joten mitään ei päädy levylle eikä
mikään testi näe toisen rivejä. Testi, joka tarvitsee tiedoston, avaa sellaisen `tmp_path`-hakemistoon; saman polun
avaaminen uudelleen toimii uudelleenkäynnistyksen korvikkeena. Laajennuksen testit saavat saman
`navigator.testing.Sandbox`-luokasta ([Testaus](16-testing.md)).
