# Jezični poslužitelji

Jezični poslužitelj je program koji razumije jedan jezik -- Python, C, Rust, Go, TypeScript i druge -- i kaže što
nije u redu s tekstom dok se piše. Kad je *Editor > Mogućnosti > Jezični poslužitelj* uključen, uređivač otvara
tekst na poslužitelju za svoju vrstu datoteke, šalje mu što tipkate i podcrtava što poslužitelj prijavi. Kad su
uključeni *Brojevi redaka*, oznaka pokraj broja pokazuje redak: pogrešku, upozorenje ili napomenu.

Poslužitelj zna i imena u tekstu: gdje je svako definirano, gdje se koristi i što je.

| Tipka | Što radi |
|---|---|
| `Alt+Down` | Odlazi na sljedeći problem, a s kraja na prvi; njegova se poruka prikaže usput |
| `Alt+Up` | Odlazi na prethodni |
| `F12` | Odlazi na mjesto gdje je definirano ime pod pokazivačem, otvarajući njegovu datoteku ako je druga -- u projektu (dodatak *projects*), u kartici prozora projekta; više mjesta nudi se u okviru |
| `Shift+F12` | Svako mjesto na kojem se koristi ime pod pokazivačem, u okviru; odaberite jedno da odete na njega |
| `Ctrl+Alt+Left` | Vraća na mjesto s kojeg je zadnji `F12` ili referenca uzet; ponovno za onaj prije |
| `Ctrl+Shift+I` | Što poslužitelj kaže o imenu pod pokazivačem -- njegov tip, dokumentacija -- pokraj njega, do sljedeće tipke |
| `Ctrl+Space` | Imena koja mogu doći na pokazivač, u okviru ispod njega; tipkanje sužava popis, `Enter` stavlja odabrano na mjesto započetog imena. Jedino ponuđeno ulazi odmah |
| `Ctrl+Shift+Space` | Poziv u kojem je pokazivač: njegovi parametri, onaj koji se upisuje istaknut |
| `Ctrl+Alt+L` | Raspoređuje tekst kako to radi poslužitelj: uvlake, praznine, prijelome redaka. S označenim blokom samo njegove retke, ako poslužitelj to može |
| `Shift+F6` | Preimenuje ime pod pokazivačem: traži novo ime, a zatim ga mijenja posvuda gdje se koristi |
| `Alt+Enter` | Što poslužitelj nudi učiniti ovdje -- popraviti problem pod pokazivačem, urediti uvoze -- u okviru; odaberite jedno da se izvede |

Ono što ove naredbe mijenjaju mijenja se u uređivaču, nikad izravno na disku: datoteka koju promjena dosegne a koja
nije otvorena otvara se u vlastitom prozoru, s promijenjenim tekstom i nespremljena, da je možete pregledati i
spremiti -- ili poništiti, jednim korakom za svaku datoteku. Dovršavanje koje treba uvoz donosi i njega, u istom
koraku poništavanja.

Dio toga dolazi samo od sebe dok tipkate: nakon `.` otvara se okvir imena, a nakon `(` parametri poziva prikazuju
se pokraj pokazivača i prate vas od jednog do drugog dok upisujete zareze -- koji znakovi to pokreću odluka je
poslužitelja.

Sve su one u *Editor > Jezični poslužitelj* i, desnim klikom u tekstu, u *Alati jezičnog poslužitelja*, zajedno s
*Problemi* (`Ctrl+Alt+P`), koji u okviru navodi svaki problem da biste odabrali jedan. Zadržavanje miša na
podcrtanoj riječi također prikazuje njezinu poruku. `Ctrl+Shift+I` i `Ctrl+Shift+Space` dolaze do Navigatora samo u
terminalu koji govori kitty protokol tipkovnice; drugdje koristite izbornik.

Mogućnost je isključena za novi uređivač; *Jezični poslužitelj* u *Mogućnosti > Postavke > Jezični poslužitelj*
uključuje je za svaki. Koji se poslužitelj izvodi za koju datoteku određuje `lsp.ini`, pokraj `navigator.ini`, koji
otvara *Mogućnosti > Uredi datoteku jezičnih poslužitelja*:

```ini
[*.py;*.pyi]
command = pylsp
language = python
roots = pyproject.toml;setup.py;.git
```

- Svaki je odjeljak [maska datoteka](../panels.md#maske-datoteka); prvi koji odgovara datoteci bira poslužitelj.
- `command` je naredbeni redak poslužitelja. Prazno ili `none` znači da za te datoteke nema poslužitelja.
- `language` je ime jezika kako ga poslužitelji znaju.
- `roots` navodi datoteke ili mape koje označavaju najvišu mapu projekta, traženu od mape datoteke prema gore.
  Poslužitelj se pokreće jednom za svaki projekt i dijele ga sve datoteke u njemu, a zaustavlja se minutu nakon
  zatvaranja njegove zadnje datoteke.

Datoteka navodi uobičajene poslužitelje: `pylsp`, `clangd`, `rust-analyzer`, `gopls`,
`typescript-language-server`, `bash-language-server`, `lua-language-server` i `jdtls`. Nisu dio Navigatora:
instalirajte one koje želite. Za onaj koji nije instaliran poruka se prikaže jednom, kad ga datoteka prvi put
zatraži. Na poslužitelju se otvaraju samo datoteke na disku; datoteka na udaljenom pogonu ili u arhivi uređuje se
kao i prije.
