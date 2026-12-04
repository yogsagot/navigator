# Uređivač

`F4` otvara datoteku pod pokazivačem u uređivaču. Svaka je naredba i u izborniku *Editor*, koji je na traci
izbornika dok je uređivač otvoren.

![Uređivač na Python datoteci: obojen tekst te redak, stupac, završetak retka i kodiranje na donjem okviru](shots/editor.svg)

## Tipke

| Tipka | Što radi |
|---|---|
| `F2` | Sprema |
| `Shift+F2` | Sprema pod drugim imenom |
| `Ctrl+F4` | Zatvara uređivač; ako je tekst mijenjan, prije toga pita |
| `Alt+Backspace` | Poništava |
| `Alt+Shift+Backspace` | Ponavlja poništeno |
| `Ctrl+Y` | Briše redak |
| `Ctrl+Backspace` | Briše riječ lijevo |
| `Ctrl+N` | Umeće redak |
| `F7`, `Ctrl+F7` | [Traženje i zamjena](#traženje-i-zamjena) |
| `Alt+G` | [Odlazak na redak](#odlazak-na-redak) |
| `Alt+PgUp` | Popis prije uređivanih datoteka |

## Otvaranje datoteke

| Tipka ili stavka | Što otvara |
|---|---|
| `F4` | Datoteku pod pokazivačem |
| `Alt+F4`, `Ctrl+K`, *Datoteka > Uredi > Drugi uređivač* | Datoteku pod pokazivačem u drugom uređivaču: vidi dolje |
| `Shift+F4`, *Datoteka > Uredi > Uredi novu datoteku* | Datoteku koju imenujete u [okviru za datoteke](dialogs.md#odabir-datoteke). Ime kojeg još nema stvara se pri spremanju |
| *Datoteka > Uredi > Otvori* | Datoteku koju odaberete u okviru za datoteke, bez upravitelja datoteka. Ime kojeg još nema stvara se pri spremanju |
| `Alt+PgUp` | Datoteku s popisa prije uređivanih datoteka |

`F4` koristi Navigatorov uređivač, a *Drugi uređivač* drugi program: onaj koji `editors.ini` navodi za datoteku
([pridruživanja datoteka](user-menu.md#pridruživanja-datoteka)), a inače popis uređivača instaliranih u terminalu, kao
što su `vim` ili `nano`; odabrani se izvodi u vlastitom prozoru. Kad je u [Sustav](settings.md#sustav) stranici
postavki isključeno *Unutarnji uređivač*, dvije tipke mijenjaju mjesta: `F4` izvodi program iz `editors.ini`, a
inače `$EDITOR`, dok *Drugi uređivač* koristi Navigatorov uređivač. `Ctrl+K` postoji jer mnogi upravitelji prozora
zatvaraju terminal na `Alt+F4`.

`F4` na mapi otvara njezine [atribute datoteke](file-operations.md#atributi-datoteke).

Datoteka koja je već bila uređivana otvara se na mjestu gdje ste stali.

## Blokovi i međuspremnik

Držite `Shift` dok pomičete pokazivač ili povlačite mišem da biste označili blok.

| Tipka | Što radi |
|---|---|
| `Ctrl+Ins`, `Ctrl+C` | Kopira blok |
| `Shift+Del`, `Ctrl+X` | Izrezuje blok |
| `Shift+Ins`, `Ctrl+V` | Lijepi |
| `Ctrl+Del` | Briše blok |
| `Alt+Shift+I`, `Alt+Shift+O` | Uvlači i izvlači blok |
| `Alt+Shift+U`, `Alt+Shift+L` | Pretvara blok u velika, odnosno mala slova |
| `Alt+T` | Sortira retke bloka |
| `Alt+H` | Sakriva ili prikazuje blok |

[Kopiranje i lijepljenje](clipboard.md) objašnjava koje tipke za kopiranje i lijepljenje rade u kojem terminalu.

Podizbornik *Mogućnosti* mijenja ponašanje ovog prozora, kao što su automatsko uvlačenje, brojevi redaka i
isticanje sintakse. S čime novi uređivač počinje postavlja se na stranici [Uređivač/preglednik](settings.md#uređivačpreglednik)
u postavkama.

## Traženje i zamjena

`F7` traži tekst, a `Ctrl+F7` ga zamjenjuje. `Shift+F7` ponavlja zadnje traženje, zamjenu uključujući.

Okvir se otvara s pretpostavkom što tražite: označeni tekst ako je u jednom retku, inače riječ pod pokazivačem.

![Okvir Zamijeni u uređivaču: tekst koji se traži, novi tekst, mogućnosti, smjer, opseg i ishodište](shots/editor-replace.svg)

- *Tekst* je tekst koji se traži. `Down` na retku otvara povijest ranijih traženja.
- *Novi tekst*, pri zamjeni, je ono što dolazi na njegovo mjesto.

### Mogućnosti

- *Razlikuj velika slova* razlikuje velika i mala slova.
- *Samo cijele riječi* preskače podudaranje koje je dio dulje riječi.
- *Pitaj pri zamjeni* pita prije svake zamjene: *Da*, *Ne*, *Sve* za ovu i sve sljedeće ili *Odustani*.

### Gdje tražiti

- *Smjer*: *Naprijed* prema kraju teksta ili *Unatrag* prema njegovu početku.
- *Opseg*: *Globalno* traži u cijelom tekstu, *Odabrani tekst* samo u označenom bloku.
- *Ishodište*: *Cijeli opseg* počinje od početka opsega, *Od pokazivača* od pokazivača.

### Zamjena

*OK* zamjenjuje prvo podudaranje. *Zamijeni sve* zamjenjuje svako i javlja koliko je zamjena učinjeno. Svaka se
zamjena može poništiti zasebno.

### Traka traženja

`Ctrl+F` i `Ctrl+R` umjesto okvira otvaraju traku unutar prozora uređivača. Traži dok tipkate, osvjetljuje svako
podudaranje na zaslonu i može tražiti po regularnom izrazu.

## Odlazak na redak

![Okvir Idi na redak s brojem 120, zadnje upisanim, u svojem retku](shots/go-to-line.svg)

`Alt+G` traži broj retka i postavlja pokazivač na taj redak. Reci se broje od 1. Okvir se otvara s brojem koji ste
zadnji upisali.

## Margine

![Okvir Margine: lijeva margina 0, desna margina 72 i uvlaka odlomka 4](shots/margins.svg)

*Editor > Odlomak > Margine* postavlja tri broja između kojih radi oblikovanje odlomaka. Vrijede samo za ovaj
prozor uređivača; početne vrijednosti dolaze iz postavki uređivača.

- *Lijeva margina* je stupac u kojem počinje svaki redak.
- *Desna margina* je zadnji stupac do kojeg redak smije doseći.
- *Odlomak* je stupac u kojem počinje prvi redak odlomka.

Za oblikovanje odlomka označite ga kao blok i pritisnite `Alt+J` da ga poravnate s obje strane, `Alt+L` uz lijevu
marginu, `Alt+R` uz desnu ili `Alt+C` da ga centrirate. Cijeli se blok tretira kao jedan odlomak.

## Isticanje sintakse

Uređivač i preglednik boje tekst programa, web-stranice, konfiguracijske datoteke i mnogih drugih prema tome što
je koji dio. Koje će bojenje datoteka dobiti određuje se prema njezinu imenu, u `highlight.ini`, a za skriptu bez
poznatog nastavka prema prvom retku, kao što je `#!/bin/sh`: *Mogućnosti > Uredi datoteku isticanja* otvara tu
datoteku u uređivaču.

```ini
[*.conf]
lexer = ini

[*.txt]
lexer = none
autowrap = on
right_margin = 72
```

- Svaki je odjeljak [maska datoteka](panels.md#maske-datoteka). Prvi odjeljak koji odgovara datoteci i navodi `lexer`
  bira jezik; datoteku koju nijedan odjeljak ne obuhvaća Pygments pokušava pogoditi.
- `lexer` imenuje jezik onako kako ga imenuje Pygments (`python3 -m pygments -L lexers` ih navodi). `none` ne boji
  ništa; `auto` prepušta Pygmentsu da pogodi prema imenu i sadržaju.
- Odjeljak može postaviti i mogućnosti uređivača za te datoteke, pod imenima koja imaju u odjeljku `[editor]` datoteke
  `navigator.ini`: `auto_indent`, `insert_tabs`, `line_numbers`, `soft_wrap`, `autowrap`, `right_margin`,
  `line_ending` i druge. Svaka dolazi iz prvog odgovarajućeg odjeljka koji je postavlja. Komentari same datoteke
  navode ih sve. Datoteka koja je već bila uređivana zadržava mogućnosti s kojima je ostavljena.

Za jedan prozor *Editor > Vrsta datoteke* (`Ctrl+Shift+H`) bira drugi jezik, a *Editor > Mogućnosti > Isticanje
sintakse* isključuje i uključuje bojenje. Boje su one teme.

## Podijeljeni pregled

*Editor > Mogućnosti > Podijeljeni pregled* (`Ctrl+Shift+P` ili `‖` na donjem okviru) prikazuje Markdown ili HTML
datoteku iscrtanu desno od njezina teksta, kako je prikazuje [prikaz oznaka](viewer.md#što-se-prikazuje-posebno)
tipke `F3`, i održava ga ažurnim dok tipkate. Iscrtana strana prati tekst: njezin vrh je dio u kojem je prvi redak
teksta na zaslonu. Povucite crtu između njih da bi jedna strana bila šira; dvostruki klik ponovno ih dijeli na
jednako. Stavka je siva za druge datoteke. Datoteka se ponovno otvara s podjelom kakvu ste ostavili.

![Uređivač na Markdown datoteci: tekst lijevo, iste bilješke iscrtane desno](shots/editor-preview.svg)

## Jezični poslužitelji

Jezični poslužitelj je program koji razumije jedan jezik -- Python, C, Rust, Go, TypeScript i druge -- i kaže što
nije u redu s tekstom dok se piše. Kad je *Editor > Mogućnosti > Jezični poslužitelj* uključen, uređivač otvara
tekst na poslužitelju za svoju vrstu datoteke, šalje mu što tipkate i podcrtava što poslužitelj prijavi. Kad su
uključeni *Brojevi redaka*, oznaka pokraj broja pokazuje redak: pogrešku, upozorenje ili napomenu.

Poslužitelj zna i imena u tekstu: gdje je svako definirano, gdje se koristi i što je.

| Tipka | Što radi |
|---|---|
| `Alt+Down` | Odlazi na sljedeći problem, a s kraja na prvi; njegova se poruka prikaže usput |
| `Alt+Up` | Odlazi na prethodni |
| `F12` | Odlazi na mjesto gdje je definirano ime pod pokazivačem, otvarajući njegovu datoteku ako je druga -- u projektu, u kartici prozora projekta; više mjesta nudi se u okviru |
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

Mogućnost je isključena za novi uređivač; *Jezični poslužitelj* u *Mogućnosti > Konfiguracija > Uređivač/preglednik*
uključuje je za svaki. Koji se poslužitelj izvodi za koju datoteku određuje `lsp.ini`, pokraj `navigator.ini`, koji
otvara *Mogućnosti > Uredi datoteku jezičnih poslužitelja*:

```ini
[*.py;*.pyi]
command = pylsp
language = python
roots = pyproject.toml;setup.py;.git
```

- Svaki je odjeljak [maska datoteka](panels.md#maske-datoteka); prvi koji odgovara datoteci bira poslužitelj.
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

## Projekti

![Projekt: stablo njegove mape lijevo, dvije datoteke u karticama i tekst druge](shots/project.svg)

*Datoteka > Projekti > Otvori...* bira mapu iz [stabla](trees.md#promjena-mape) i otvara je kao projekt:
prozor uređivača s datotekama mape u stablu lijevo i karticom za svaku otvorenu datoteku iznad teksta. Mapa može
biti na disku ili bilo gdje do čega ploča doseže, kao što su SFTP poslužitelj, arhiva ili spremnik; datoteka s
drugog pogona dohvaća se i vraća pri spremanju, kao što to radi `F4` tamo.

| Tipka ili miš | Što radi |
|---|---|
| `Enter` ili dvostruki klik na datoteku u stablu | Otvara je u kartici ili dovodi njezinu karticu naprijed |
| `Enter` na mapi, `+`, `-` | Otvara ili zatvara granu |
| `Alt+F1` | Prelazi između stabla i teksta |
| `Ctrl+Tab`, `Ctrl+Shift+Tab` | Sljedeća kartica, prethodna |
| Klik na karticu | Prikazuje njezinu datoteku |
| Klik na `×` kartice | Zatvara je; ako je tekst mijenjan, prije toga pita |
| Povlačenje kartice | Pomiče je duž trake |
| Desni klik na karticu | *Zatvori*, *Zatvori sve*, *Zatvori ostale* |
| Povlačenje crte između stabla i teksta | Čini stablo širim ili užim; dvostruki klik je vraća |
| `Ctrl+R`, `Ctrl+H` u stablu | Ponovno čita stablo; prikazuje ili skriva datoteke s točkom |

Svaka kartica ima vlastiti pokazivač, blok, oznake i poništavanje, a `F2`, traženje i izbornik *Editor* rade na
prikazanoj kartici. `Ctrl+F2` sprema svaku promijenjenu karticu. Zatvaranje prozora pita redom za svaku promijenjenu
datoteku.

*Datoteka > Projekti > Popis...* navodi ranije otvorene projekte, najnovije prvo, kao što to radi popis prije
uređivanih datoteka (`Space` ga prikvači, `Delete` ga zaboravlja). Projekt se ponovno otvara kako ste ga ostavili:
njegove kartice, prikazana kartica, mjesto svake datoteke, širina stabla i njegove otvorene grane. Zadnjih pet
otvorenih projekata navedeno je i na kraju samog izbornika *Projekti*, označeno brojevima od `1` do `5`.
