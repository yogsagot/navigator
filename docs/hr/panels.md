# Ploče

Upravitelj datoteka prikazuje dvije ploče jednu uz drugu, a svaka navodi datoteke jedne mape. Jedna od njih je
aktivna: ima traku pokazivača, naredbe djeluju na njezine datoteke i obično nude mapu druge ploče kao odredište
rezultata.

![Ploča: najprije mape, zatim datoteke s veličinama i tri retka o datoteci ispod pokazivača](shots/panel.svg)

## Kretanje

| Tipka | Što radi |
|---|---|
| `Tab` | Prelazi na drugu ploču |
| `Up`, `Down`, `PgUp`, `PgDn`, `Home`, `End` | Pomiču pokazivač |
| `Enter` | Ulazi u mapu ili arhivu, pokreće program ili otvara datoteku |
| `Backspace`, `Ctrl+PgUp` | Prelazi u nadređenu mapu |
| `Ctrl+\` | Prelazi u korijensku mapu |
| `Ctrl+R` | Ponovno čita mapu |
| `Alt+Backspace` | Prikazuje mape u kojima ste bili |
| `Alt+=` | Prikazuje istu mapu u drugoj ploči |
| `Ctrl+U` | Zamjenjuje mjesta dviju ploča |

Utipkana slova pišu se u naredbeni redak ispod ploča; vidi [naredbeni redak](console.md).

Ploča sama ponovno čita svoju mapu kada se u njoj nešto promijeni.

## Prikazi

`Ctrl+Y` prolazi kroz tri prikaza ploče:

![Ploča u detaljnom prikazu: naziv, veličina, atributi i datum svake datoteke u stupcima](shots/panel-detailed.svg)

- *Jednostavno*: nazivi i veličine.
- *Detaljno*: nazivi s veličinom, atributima, vlasnikom i datumom u stupcima. `Alt+K` bira stupce.
- *Popis*: samo nazivi, u više stupaca.

U jednostavnom i detaljnom prikazu `Left` i `Right` pomiču dugačke nazive. U detaljnom prikazu klik na naslov
stupca razvrstava po tom stupcu, a drugi klik obrće redoslijed.

`Ctrl+H` prikazuje ili skriva skrivene datoteke, a `Alt+I` prikazuje ili skriva retke ispod popisa.

## Razvrstavanje

`Alt+B` bira redoslijed ploče: po nazivu, nastavku, veličini, vremenu, atributima, vlasniku ili vrsti, svaki u
oba smjera, ili bez razvrstavanja. Mape se navode prije datoteka.

## Označivanje datoteka

Naredbe djeluju na označene datoteke ili, kad nijedna nije označena, na datoteku ispod pokazivača.

| Tipka | Što radi |
|---|---|
| `Ins`, ili `Space` uz prazan naredbeni redak | Označuje datoteku ili uklanja oznaku i pomiče se prema dolje |
| `Gray +` | Označuje datoteke koje odgovaraju maski |
| `Gray -` | Uklanja oznaku datotekama koje odgovaraju maski |
| `Gray *` | Obrće oznake |
| `Ctrl+A` | Označuje sve |

Mišem srednja tipka označuje datoteku, a povlačenje njome označuje svaku datoteku preko koje prođe. `Shift` ili
`Ctrl` uz lijevi klik označuje od pokazivača do kliknute datoteke.

Retci ispod popisa govore koliko je datoteka označeno i kolika im je ukupna veličina.

## Brzo traženje

`Ctrl+S` pokreće traženje po nazivu: utipkajte prva slova i pokazivač ide na prvi naziv koji njima počinje.
Ponovni `Ctrl+S` ide na sljedeći. `Esc` završava traženje; svaka druga tipka ga završava i radi ono što inače radi,
pa `Enter` ulazi ravno u pronađenu mapu.

## Kopiranje preko međuspremnika

`Ctrl+C` kopira odabir, a `Ctrl+X` ga izrezuje; `Ctrl+V` u drugoj mapi lijepi datoteke ondje i pita kao
[Kopiranje i premještanje](file-operations.md#kopiranje-i-premještanje). `Esc` zaboravlja datoteke. Te tipke djeluju na
ploču dok je naredbeni redak prazan.

## Druga strana

Strana koja nije aktivna može umjesto ploče prikazivati nešto drugo:

| Tipka | Što prikazuje |
|---|---|
| `Ctrl+T` | Stablo mapa |
| `Ctrl+Q` | Brzi pregled datoteke ispod pokazivača |
| `Ctrl+L` | [Informacije](#informacijska-ploča) o mapi, disku i datoteci ispod pokazivača |

Ista tipka vraća ploču. `Ctrl+F1` i `Ctrl+F2` skrivaju lijevu i desnu stranu, `Ctrl+P` skriva stranu koja nije
aktivna, a `Alt+Left` i `Alt+Right` pomiču razdjelnik među stranama.

`Alt+F12` prebacuje na Millerove stupce: niz uskih stupaca, po jedan za svaku mapu na putu, uz pretpregled onoga
što je ispod pokazivača.

![Millerovi stupci: mapa src, u njoj mapa navkit s widget.py ispod pokazivača i početak teksta datoteke widget.py](shots/miller.svg)

## Informacijska ploča

`Ctrl+L` stavlja podatke o aktivnoj ploči na mjesto druge ploče, a ponovni `Ctrl+L` vraća ploču. Prati aktivnu
ploču dok se krećete:

![Informacijska ploča: mapa i njezini zbrojevi, datoteka ispod pokazivača s vrstom, veličinom, vremenima, atributima, vlasnikom i vezama, veličina diska, slobodan prostor i oznaka te memorija](shots/info-panel.svg)

- naziv mape te koliko datoteka sadrži i kolika im je veličina;
- datoteka ispod pokazivača: njezina vrsta, veličina, vremena, atributi, vlasnik, broj veza i inode. Slika,
  zvuk, videozapis, PDF i program dobivaju više: veličinu u pikselima, trajanje, tokove, stranice ili biblioteke
  koje program treba. Za zvuk i videozapis potreban je FFmpegov `ffprobe`;
- datotečni sustav na kojem je mapa: njegova veličina, slobodan prostor te uređaj ili oznaka. Na poslužitelju
  poslužitelj i način spajanja; u arhivi sama arhiva;
- memorija računala, ono što programi još smiju upotrijebiti i ono što sam Navigator zauzima;
- informacijska datoteka mape, `DirInfo` ili `File_ID.DIZ`, kad je ima.

Kad je sadržaja više nego što stane, `Tab` prebacuje tipkovnicu u njega da ga se pomiče strelicama, `PgUp` i
`PgDn`; pomiče ga i kotačić miša. Stranica [Info ploča](settings.md#info-ploča) u postavkama bira koji se
reci prikazuju.

## Više od jednog upravitelja datoteka

`Ctrl+F3` otvara još jedan prozor upravitelja datoteka. Za prelazak među prozorima vidi [Prozori](windows.md).

## Maske datoteka

Nekoliko okvira prima masku datoteka. Maska je jedan ili više uzoraka odvojenih znakom `;`, pri čemu `*`
zamjenjuje bilo koji tekst, a `?` bilo koji jedan znak. Uzorak koji počinje znakom `-` isključuje ono čemu
odgovara, a odlučuje posljednji uzorak koji odgovara nazivu: `*;-*.bak` znači svaku datoteku osim sigurnosnih
kopija.

## Mogućnosti ploče

`Alt+S`, ili *Ploča > Postavke ploče*, određuje kako aktivna ploča navodi svoje datoteke. Isti izbori za svaku
novu ploču nalaze se na stranici *Zadano za ploče* u [postavkama](settings.md#zadano-za-ploče).

- *Poredak* bira redoslijed: po nazivu, nastavku, veličini, vremenu, atributima, vlasniku ili vrsti, ili bez
  razvrstavanja. *Obrnuti redoslijed* ga okreće.
- *Veličina mape* izračunava i prikazuje veličinu svake mape.
- *Trenutna datoteka*, *Odabrane datoteke*, *Zbrojevi* i *Slobodan prostor* biraju retke prikazane ispod popisa.
- *Boje datoteka* boji datoteke prema vrsti.
- *Izvršne prvo* i *Arhive prvo* navode te datoteke prije ostalih.
- *Maska* ograničava ploču na datoteke koje odgovaraju [maski](#maske-datoteka).

## Filtar

`Alt+Del`, ili *Ploča > Odabir > Napredni filtar*, bira koje datoteke ploča prikazuje prema nastavcima. Okvir
navodi `*` i po jednu masku za svaki nastavak pronađen u mapi.

![Okvir Filtar: po jedna maska za svaki nastavak u mapi, dvije su označene](shots/filter.svg)

- `Space` ili `Ins` označuje masku i pomiče se na sljedeću. `+` označuje sve, `-` nijednu, a `*` obrće oznake.
- *Prikaži* čini da ploča prikazuje označene maske ili onu ispod pokazivača kad nijedna nije označena.
- *Sakrij* čini da ih ploča izostavlja.
- *Zatvori* zatvara okvir. Ostaje otvoren nakon *Prikaži* i *Sakrij*, pa možete nastaviti birati.

Odabir znaka `*` ponovno prikazuje sve.

## Pronađi datoteku

`Alt+F7`, ili *Datoteka > Traži*, traži datoteke po nazivu i po sadržaju.

![Okvir Pronađi datoteku: maska datoteka, tekst koji se traži, mogućnosti i opseg](shots/find-file.svg)

- *Maska* određuje koje nazive tražiti. Obična riječ bez znaka `*` i bez točke pronalazi svaki naziv koji njome
  počinje.
- *Tekst* ograničava traženje na datoteke koje sadrže taj tekst. Ostavite prazno za traženje samo po nazivu.

### Mogućnosti

- *Napredno traženje* primjenjuje i ograničenja postavljena gumbom *Napredno*.
- *Razlikuj velika slova* razlikuje velika i mala slova u tekstu.
- *Rekurzivno traženje* traži i u podmapama.
- *Cijele riječi* preskače tekst koji je dio dulje riječi.
- *Regularni izraz* čita tekst kao regularni izraz, koji se podudara kroz retke.

### Opseg

- *Cijeli disk* traži po cijelom disku na kojem je ploča.
- *Trenutna mapa* traži u mapi ploče.
- *Svi pogoni* traži po svim diskovima.

### Rezultati

Pronađene datoteke navode se u ploči, s naslovom *Traži* i maskom. Ondje ih možete pregledavati, uređivati,
kopirati i brisati kao i sve druge datoteke; redak ispod ploče govori u kojoj se mapi nalazi svaka od njih.
`Enter` na `..` vraća u mapu iz koje ste tražili.

### Napredno traženje

Gumb *Napredno* postavlja ograničenja koja vrijede dok je označeno *Napredno traženje*:

- *Datum nakon* i *Datum prije* ograničavaju datoteke prema vremenu izmjene. Datumi se pišu u obliku
  godina-mjesec-dan, na primjer `2026-01-31`.
- *Veličina veća od* i *Veličina manja od* ograničavaju ih prema veličini.
- *Vrsta* ograničava na izvršne datoteke, simboličke veze, skrivene datoteke, datoteke samo za čitanje ili
  prekinute veze.

*Očisti sve* uklanja sva ograničenja.

### Zamjena u datotekama

`Alt+Shift+F7` otvara isti okvir s jednim retkom više, *Zamijeni s*. Datoteke pronalazi na isti način i zamjenjuje
tekst u svakoj od njih.

## Stvaranje datoteke popisa

`Alt+L`, ili *Ploča > Stvori datoteku popisa*, zapisuje nazive označenih datoteka u tekstualnu datoteku.

![Okvir Stvori datoteku popisa: naziv popisa, radnja za svaku datoteku i dvije mogućnosti](shots/make-list.svg)

- *Naziv* je datoteka koja se zapisuje. Ako već postoji, pita se želite li je zamijeniti ili dodati na njezin
  kraj.
- *Radnja*, kad je ispunjena, pretvara popis u skriptu: jedan redak po datoteci, pri čemu se naziv datoteke
  umeće u tekst koji navedete. Više redaka po datoteci odvaja se znakom `;`.
- *Spremi putanje u datoteku popisa* zapisuje cijelu putanju svake datoteke, a ne samo naziv.
- *Automatski odredi potrebu za putanjama* zapisuje putanju samo za datoteku koja nije u mapi same datoteke
  popisa.

U radnji ovi znakovi zamjenjuju dijelove naziva svake datoteke:

| Napišete | Postaje |
|---|---|
| `!` | Naziv bez nastavka |
| `.!` | Nastavak, s točkom |
| `!\` | Mapa datoteke, s `/` na kraju |
| `!/` | Mapa datoteke, bez završnog `/` |
| `!!` | Znak `!` |

Radnji bez ijednog od njih naziv datoteke dodaje se na kraj: `cp` postaje `cp naziv`.

## Odabir grupe

`Gray +` označuje datoteke ploče koje odgovaraju [maski datoteka](#maske-datoteka), a `Gray -` im uklanja oznaku.
Ujedno su to *Odaberi grupu* i *Poništi odabir grupe* u izborniku *Ploča*.

![Okvir Odaberi s maskom datoteka i mogućnošću Osim maske](shots/select-group.svg)

*Osim maske* okreće masku: označuju se ili im se oznaka uklanja datotekama kojima ne odgovara.

## Postavljanje stupaca

`Alt+K`, ili *Ploča > Postavi stupce*, bira što detaljni prikaz prikazuje uz svaki naziv: *Veličina*,
*Atributi*, *Veze*, *Vlasnik* i *Datum*.

![Okvir Postavljanje stupaca s označenim Veličina i Datum](shots/columns-setup.svg)

- *OK* prikazuje označene stupce.
- *Kratko* prikazuje samo nazive.
- *Potpuno* prikazuje sve stupce osim *Veze*.

Stupci s kojima nova ploča počinje nalaze se na stranici [Stupci](settings.md#stupci) u postavkama.

## Pronalaženje duplikata

*Ploča > Pronađi duplikate* traži ispod mape ploče datoteke istog sadržaja i navodi ih u ploči, kao što to radi
traženje.

![Okvir Pronađi duplikate: maska datoteka za slike, najmanja veličina i označeno Traži u podmapama](shots/find-duplicates.svg)

- *Maska* bira koje se datoteke uspoređuju.
- *Najmanja veličina* izostavlja manje datoteke.
- *Traži u podmapama* traži i u mapama ispod.

Najprije dolaze skupine koje troše najviše prostora, a datoteke skupine ostaju zajedno kako god bila razvrstana
ploča. Ništa nije označeno: označite kopije koje ne želite i obrišite ih tipkom `F8`. Simboličke veze se
preskaču, a dva čvrsto povezana naziva iste datoteke ne računaju se kao duplikati.

## Naredba u ploču

`Alt+Y`, ili *Ploča > Naredba u ploču*, pokreće ljuskinu naredbu u mapi ploče i navodi datoteke koje ona ispiše,
jedan naziv datoteke po retku, kao popis ploče. Namijenjena je naredbama koje odgovaraju na pitanje „koje
datoteke?“:

![Okvir Naredba u ploču s upisanim git ls-files --modified](shots/panelize.svg)

```sh
git ls-files -m
grep -l TODO *.py
```

Naredbeni redak koji počinje znakom `|` radi isto bez okvira.

## Povijest mapa

`Alt+BkSp`, ili *Ploča > Povijest mapa*, navodi mape u kojima su ploče bile, posljednju prvu. *Idi na* otvara onu
ispod pokazivača u aktivnoj ploči, a *Izbriši zapis* je uklanja s popisa.

![Okvir Povijest mapa: sedam mapa, posljednja posjećena prva, te gumbi Idi na, Izbriši zapis i Odustani](shots/directory-history.svg)

## Pamćenje mape

*Ploča > Zapamti za ovu mapu* pamti redoslijed, prikaz i masku datoteka koje ploča sada prikazuje i upotrebljava
ih kad god je neka ploča u toj mapi. *I za njezine podmape* svaku mapu ispod prikazuje na isti način, osim ako je
neka zapamćena za sebe.

*Popis zapamćenih mapa* prikazuje zapamćene mape. `Enter` ide u jednu od njih, a `Del` je zaboravlja.
