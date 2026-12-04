# Radnje s datotekama

Kopiranje, premještanje, povezivanje, dijeljenje i kodiranje djeluju na odabir: označene datoteke aktivne ploče ili
datoteku pod pokazivačem kada ništa nije označeno. Većina ih se otvara s mapom druge ploče kao mjestom u koje se
sprema rezultat.

## Kopiranje i premještanje

`F5` kopira odabir, a `F6` ga preimenuje ili premješta. Oba otvaraju isti okvir: redak u koji se upisuje odredište,
načini kopiranja i četiri mogućnosti.

![Okvir za kopiranje: kamo kopirati, što učiniti s datotekama koje već postoje i četiri mogućnosti](shots/copy.svg)

### Kamo

Ono što upišete u redak određuje što će se dogoditi:

| Upisujete | Što to znači |
|---|---|
| Mapu koja postoji ili naziv koji završava znakom `/` | Datoteke idu u tu mapu |
| Naziv sa `*` ili `?` | Svaka se datoteka preimenuje prema toj maski, na mjestu na koje ide |
| Bilo koji drugi naziv, uz jednu odabranu datoteku | Novi naziv datoteke |
| Bilo koji drugi naziv, uz više odabranih datoteka | Mapa koju treba stvoriti i u nju kopirati |

Maska se primjenjuje zasebno na naziv i na nastavak: `*.bak` svakoj datoteci daje nastavak `bak`. Maska bez točke
obuhvaća cijeli naziv, pa `*` zadržava svaki naziv kakav jest.

`F10` ili gumb *Stablo* bira mapu iz stabla. `Down` u retku otvara povijest mjesta u koja ste prije kopirali.

### Što učiniti s datotekama koje već postoje

| Način | Što radi |
|---|---|
| *Prepiši sve postojeće datoteke* | Zamjenjuje ih bez pitanja |
| *Dodaj na sve postojeće datoteke* | Dodaje svaku datoteku na kraj one koja već postoji |
| *Pitaj za prepisivanje* | Pita za svaku. Odgovor se može proširiti na sve preostale |
| *Preskoči sve postojeće datoteke* | Ostavlja ih na miru i kopira ostale |
| *Osvježi stare datoteke* | Zamjenjuje datoteku samo ako je ona koja se kopira novija |

Kada pita, *Preimenuj* omogućuje da kopiji date drugi naziv.

### Mogućnosti

- *Provjeri slobodan prostor* zaustavlja se prije kopiranja ako odredište ima premalo mjesta.
- *Zadrži atribute* čuva dopuštenja, vlasnika i vremena na kopijama. Ono što se nije moglo zadržati prijavljuje
  se; sama kopija ipak uspijeva.
- *Prati veze* kopira ono na što veza pokazuje, a ne samu vezu.
- *Izbriši izvore* briše izvornike nakon kopiranja, čime kopiranje postaje premještanje.

Način i mogućnosti pamte se dok ne napustite Navigator.

### Tijekom rada

Okvir napretka prikazuje brzinu i preostalo vrijeme. *Pozadina* šalje kopiranje u pozadinu kako biste mogli
nastaviti raditi: na traci izbornika pojavljuje se postotak, a klik na njega vraća okvir. Ako kopiranje u
pozadini ima pitanje, postotak prikazuje `?` i čeka vas. *Zaustavi* pita prije nego što odustane od kopiranja.

Kopirane datoteke gube oznake; preskočene datoteke ih zadržavaju.

`Ctrl+Z` poništava kopiranje; vidi [Poništavanje](#poništavanje).

## Stvaranje mape

`F7` stvara mapu u aktivnoj ploči. Upišite putanju poput `a/b/c` da se stvore sve mape na putu ili više naziva
odvojenih znakom `;` da se stvori više mapa.

![Okvir za stvaranje mape s retkom za naziv](shots/make-directory.svg)

## Brzo preimenovanje

`Shift+F6` ili *Datoteka > Alati za preimenovanje > Brzo preimenovanje* u malom okviru traži novi naziv datoteke
pod pokazivačem. Preimenuje jednu datoteku na mjestu na kojem jest; za premještanje datoteke ili za preimenovanje
više njih prema maski koristite `F6`.

## Višestruko preimenovanje

`Alt+A` ili *Datoteka > Alati za preimenovanje > Višestruko preimenovanje* preimenuje označene datoteke prema
jednom obrascu. Popis u donjoj polovici prikazuje svaki novi naziv prije nego što se bilo što učini, a redak ispod
njega kaže što nije u redu kada se naziv ne može upotrijebiti: prazan naziv, naziv sa znakom `/`, dvije datoteke s
istim nazivom ili naziv koji je već zauzet.

![Okvir za višestruko preimenovanje: maske, traženje i zamjena, mogućnosti, brojač i popis starih i novih naziva](shots/multi-rename.svg)

Novi se naziv izrađuje u tri koraka.

**Maske.** *Maska naziva* gradi naziv, a *Maska nastavka* nastavak. Tekst se preuzima kakav jest, a rezervirano
mjesto u uglatim zagradama zamjenjuje se:

| Rezervirano mjesto | Znači |
|---|---|
| `[N]` | Stari naziv bez nastavka |
| `[N3]` | Njegov treći znak |
| `[N2-5]` | Njegovi znakovi od drugoga do petoga |
| `[N2-]` | Od drugoga znaka nadalje |
| `[N2,4]` | Četiri znaka počevši od drugoga |
| `[N-3-]` | Posljednja tri znaka |
| `[E]` | Stari nastavak, izrezan na iste načine |
| `[P]` | Naziv mape u kojoj je datoteka, izrezan na iste načine |
| `[C]` | Brojač, prema *Brojač*, *Korak* i *Znamenke* |
| `[C10+5:3]` | Brojač koji počinje od 10, raste za 5 i ima tri znamenke: 010, 015, 020 |
| `[Y]` `[M]` `[D]` `[h]` `[m]` `[s]` | Datum i vrijeme izmjene datoteke |
| `[[]` `[]]` | Znakovi `[` i `]` |

Prazna maska nastavka ostavlja naziv bez točke.

**Traženje i zamjena.** *Traži* i *Zamijeni s* djeluju na cijeli naziv koji su napravile maske.

- *Regularni izraz* uzima traženi niz kao regularni izraz; zamjena tada može koristiti `\1` za skupinu.
- *Razlikuj velika slova* razlikuje velika i mala slova.
- *Samo prvi pogodak* zamjenjuje jedan pogodak u svakom nazivu, a ne sve.

**Slova.** *Nepromijenjeno*, *mala*, *VELIKA*, *Riječi Velikim* ili *Samo prvo*.

*Počisti nazive* popravlja nazive prije ta tri koraka: bajtovi koji nisu UTF-8 čitaju se u izabranoj *Kodna
stranica*, kontrolni znakovi postaju `_`, a nazivi u istoj mapi koji se razlikuju samo po veličini slova
numeriraju se.

Datoteka čiji naziv ispadne isti ostavlja se na miru. Nazivi koji se međusobno zamjenjuju među datotekama, `a` u
`b` i `b` u `a`, preimenuju se ispravno.

### Nazivi koje treba počistiti

*Datoteka > Alati za preimenovanje > Odaberi loše nazive* označava svaku datoteku u ploči čiji bi naziv *Počisti
nazive* promijenio: naziv koji nije valjan UTF-8, naziv zapisan u rastavljenom Unicode obliku, naziv s
kontrolnim znakom i nazive koji se od drugog razlikuju samo velikim slovima. `Alt+A` s uključenom mogućnošću
*Počisti nazive* zatim ih preimenuje.

## Brisanje

`F8` ili `Del` uz prazan naredbeni redak briše odabir nakon pitanja. `Shift+F8`, `Shift+Del` ili *Datoteka >
Izbriši jednu datoteku* briše datoteku pod pokazivačem, bez obzira na to što je označeno.

![Okvir Izbriši koji pita treba li izbrisati datoteku, s mogućnošću Rekurzivno brisanje](shots/erase.svg)

- *Rekurzivno brisanje* briše mape sa svime u njima bez pitanja za svaku.
- *Premjesti u smeće* prikazuje se kada je u uporabi [Smeće](drives.md#smeće). Ako nije označeno, datoteke se
  brišu zauvijek.

Bez mogućnosti *Rekurzivno brisanje* pita se za mapu koja nije prazna i za datoteke u koje ne možete pisati; na
svako se pitanje može odgovoriti za sve preostale. Koja se pitanja uopće postavljaju određuje se na stranici
[Potvrde](settings.md#potvrde) u postavkama.

Dugo brisanje može se poslati u pozadinu, kao i kopiranje.

## Poništavanje

`Ctrl+Z` ili *Datoteka > Poništi postupak s datotekama* poništava posljednju radnju s datotekama, a ponovnim
pritiskom onu prije nje, do pedeset njih. Kaže što će učiniti i prvo pita.

| Radnja | Što Poništi radi |
|---|---|
| Kopiranje, `F5` ili lijepljenje | Uklanja ono što je kopiranje napravilo, ali samo datoteke koje se od tada nisu mijenjale: u smeće na disku, zauvijek drugdje |
| Premještanje, `F6` ili izrezivanje i lijepljenje | Vraća datoteke natrag |
| Preimenovanje, `F6`, `Alt+F6`, `Shift+F6` ili `Alt+A` | Vraća stare nazive |
| Brisanje u [Smeće](drives.md#smeće) | Vraća datoteke iz smeća |
| Nova mapa s `F7` | Uklanja je, ako je još prazna |

Datoteka koju je kopiranje ili premještanje zamijenilo zauvijek je izgubljena, a pitanje kaže koliko ih je bilo.
Brisanje zauvijek, atributi i veze ne mogu se poništiti, kao ni kopiranje ili premještanje u arhivu ili iz nje.
Popis radnji traje dok se Navigator ne zatvori i zajednički je svim prozorima upravitelja datoteka. Dok u
naredbenom retku ima teksta, `Ctrl+Z` pripada naredbenom retku.

## Atributi datoteke

`Alt+E` mijenja atribute odabira. Primjenjuje se samo ono što promijenite, pa datoteke koje se razlikuju u
drugim stvarima zadržavaju svoje razlike. *Rekurzivno* primjenjuje promjenu i na sve unutar mapa.

![Okvir Atributi datoteke na stranici Način: bitovi dopuštenja, oktalni način, korisnik, skupina i datum](shots/file-attributes.svg)

- *Način* sadrži dopuštenja: rešetku čitanja, pisanja i izvršavanja za vlasnika, skupinu i ostale, što je isto
  kao oktalni broj, zatim vlasnika i skupinu te datum i vrijeme. U rešetki `R`, `W` i `X` označavaju cijeli red.
- *ACL* popisuje unose popisa za kontrolu pristupa povrh načina te ih dodaje, uređuje i uklanja.
- *Xattrs* popisuje proširene atribute.
- *Zastavice* sadrži zastavice datotečnog sustava, poput nepromjenjivosti i samo dodavanja.

Okvir koji prikazuje `?` znači da se datoteke tu razlikuju; ostavite ga netaknutim da svaka datoteka ostane
kakva jest.

### ACL unosi

*Dodaj* i *Uredi* na stranici *ACL* otvaraju jedan unos. *Vrsta* kaže imenuje li korisnika ili skupinu, *Naziv*
bira koga, a *Dopuštenja* su *Čitanje*, *Pisanje* i *Izvrš*. *Zadano, nasljeđuju ga nove datoteke* čini ga
zadanim unosom mape: ono što se napravi unutar mape nasljeđuje ga.

### Prošireni atributi

*Dodaj* i *Uredi* na stranici *Xattrs* otvaraju jedan atribut, njegov *Naziv* i njegovu *Vrijednost*. Vrijednost
je tekst ili `0x` iza kojeg slijede heksadecimalne znamenke ili `0s` iza kojeg slijedi base64. Navodnici oko
vrijednosti zadržavaju je kao tekst.

## Veze

`Shift+F5` stvara veze na odabir u mapi koju navedete.

![Okvir za stvaranje veze: kamo veza ide, simbolička ili čvrsta i mogućnost Relativna veza](shots/links.svg)

- *Simbolička veza* stvara malu datoteku koja sadrži putanju izvornika. Može pokazivati na mapu i na drugi disk.
- *Čvrsta veza* daje datoteci drugi naziv. Radi samo za datoteke i samo na istom datotečnom sustavu.
- *Relativna veza* zapisuje putanju u odnosu na vezu, pa se veza i izvornik mogu premještati zajedno. Odnosi se
  samo na simboličke veze.

*Datoteka > Veze* nudi više: uređivanje cilja veze, pretvaranje veza u relativne ili apsolutne, označavanje
prekinutih veza i prikaz svih naziva čvrsto povezane datoteke.

### Promjena cilja veza

*Datoteka > Veze > Uredi cilj veze* mijenja odabrane simboličke veze.

- Kada je odabrana jedna veza, redak sadrži njezin cilj za uređivanje. *Relativna veza* zapisuje novi cilj u
  odnosu na vezu.
- Kada ih je odabrano više, *Traži* i *Zamijeni s* mijenjaju isti dio svakog cilja, što je potrebno kada je
  stablo premješteno.

*Učini relativnom* i *Učini apsolutnom* prepisuju cilj svake odabrane veze na drugi način, tako da dosegne istu
datoteku. *Odaberi prekinute veze* označava svaku vezu u ploči koja nikamo ne pokazuje: one označene znakom `!` u
popisu kada ne prikazuje ikone.

### Svi nazivi datoteke

Datoteka s čvrstim vezama ima više naziva, možda u različitim mapama. *Datoteka > Veze > Prikaži čvrste veze*
pronalazi sve nazive koje datoteka pod pokazivačem ima na svojem datotečnom sustavu i ispisuje ih u ploči, kao što
[Traženje datoteka](panels.md#pronađi-datoteku) ispisuje ono što je pronašlo; `Enter` na `..` vraća natrag. Mape koje ne
smijete čitati preskaču se, pa se može pronaći manje naziva nego što ih datoteka ima. Stupac *Veze* u
detaljnom prikazu pokazuje koliko naziva datoteka ima.

## Dijeljenje i spajanje

*Datoteka > Podijeli/spoji* djeluje na datoteku pod pokazivačem, a naziv datoteke određuje koju će od te dvije
radnje obaviti.

### Dijeljenje

Svaka obična datoteka dijeli se na dijelove nazvane `NAME.001`, `NAME.002` i tako dalje, u mapi koju navedete.

![Okvir za dijeljenje datoteke: kamo idu dijelovi, veličina dijela i mogućnost datoteke zbroja](shots/split.svg)

- *Vel. dijela* je veličina svakog dijela: broj bajtova ili broj iza kojeg slijedi `K`, `M` ili `G`, na primjer
  `100M` ili `1.44M`.
- *Zapiši datoteku zbroja (.crc)* zapisuje i `NAME.crc`, koja sadrži naziv, veličinu i kontrolni zbroj datoteke.
  Uz nju se spojena datoteka može provjeriti.

Datoteka koja nije veća od jednog dijela ne dijeli se. Total Commander, Double Commander i 7-Zip mogu spojiti te
dijelove.

### Spajanje

Na dijelu (`NAME.001`) ili na `NAME.crc` skupa naredba ponovno sastavlja datoteku u mapi koju navedete. Čita
dijelove redom dok jedan ne nedostaje. Uz `.crc` datoteku provjerava i rezultat; ako se kontrolni zbroj ne
podudara, datoteka se zadržava i o tome ste obaviješteni.

## UU kodiranje i dekodiranje

UU kodiranje pretvara bilo koju datoteku u običan tekst koji se može poslati tamo gdje je dopušten samo tekst.

### Kodiranje

`Ctrl+F7` kodira datoteku pod pokazivačem u `NAME.uue`. Velika se datoteka zapisuje u odjeljcima, svaki u
zasebnoj datoteci.

![Okvir UU kodiranja: datoteka koju treba zapisati, prefiksi, razina kontrole, redaka po odjeljku i završeci redaka](shots/uu-encode.svg)

- *Prefiksi* dodaju retke ispred podataka: datum i vrijeme datoteke, korištenu tablicu znakova i statistiku.
- *Razina kontrole* dodaje kontrolne zbrojeve kako bi se oštećenje moglo pronaći pri dekodiranju: nikakve, za
  cijelu datoteku, za svaki odjeljak, za svaki redak ili 64-bitni.
- *Redaka po odjeljku* je koliko redaka podataka ide u jedan odjeljak.
- *Format odredišta* bira kako se redci završavaju: kao u DOS-u ili kao u UNIX-u.

### Dekodiranje

`Ctrl+F8` dekodira datoteku pod pokazivačem u mapu koju navedete. Jedna datoteka može sadržavati više kodiranih
datoteka i njihove odjeljke bilo kojim redoslijedom.

- *Provjeri postojeće datoteke* pita prije zamjene datoteke koja već postoji.
- *Prikaži poruke o greškama* prikazuje svaku grešku pronađenu u podacima.
- *Spremi oštećene datoteke* zapisuje datoteku čak i kada su njezini podaci bili oštećeni.

## Kontrolni zbrojevi

Popis kontrolnih zbrojeva sadrži sažetak svake datoteke kako bi se datoteke kasnije mogle provjeriti zbog
oštećenja ili promjene.

![Okvir Izračunaj kontrolne zbrojeve: pet algoritama, jedan popis ili popis za svaku datoteku i naziv popisa](shots/checksums.svg)

*Datoteka > Kodiranje > Kontrolni zbrojevi > Izračunaj* računa sažetke označenih datoteka i svega unutar
označene mape.

- *Algoritam* je *MD5*, *SHA-1*, *SHA-256*, *SHA-512* ili *BLAKE2b*.
- *Jedan popis za sve datoteke* zapisuje jedan popis, nazvan u retku *Popis*. *Svaka datoteka vlastiti popis*
  zapisuje popis uz svaku datoteku.

*Provjeri* čita označene popise ili popis pod pokazivačem, ponovno računa sažetke datoteka koje oni navode i
izvješćuje koliko ih se podudaralo. Datoteke koje se nisu podudarale ili nedostaju navedene su pod *Problemi*.

Popisi su oni koje pišu i provjeravaju `md5sum`, `sha256sum` i srodni programi, pa jedna strana može provjeriti
drugu. Algoritam popisa prepoznaje se po njegovu nazivu, poput `.sha256sum`, `.sha256` ili `SHA256SUMS`, a inače
po duljini sažetaka.

## Šifriranje

*Datoteka > Kodiranje > Šifriranje* šifrira i dešifrira datoteke pomoću GnuPG-a (`gpg`) ili programa `age`.
Program koji nije instaliran prikazan je sivo.

![Okvir Šifriraj datoteke: program, lozinka ili ključevi primatelja i dvije mogućnosti](shots/encryption.svg)

*Šifriraj* djeluje na označene datoteke i sve unutar označene mape. Svaka se datoteka zapisuje uz sebe kao
`NAME.gpg` ili `NAME.age`.

- *Program* je *GnuPG (gpg)* ili *age*.
- *Šifriraj za* *Lozinka*, upisanu dvaput, ili za *Ključevi primatelja*. Primatelji se odvajaju razmacima: ID-ovi
  ključeva ili otisci za gpg, ključevi ili datoteke ključeva za age. *Ključevi* bira među gpg ključevima.
- *ASCII armor* zapisuje šifrirane datoteke kao tekst; gpg ih naziva `NAME.asc`.
- *Izbriši izvornike* uklanja svaku datoteku nakon što je zapisana njezina šifrirana kopija.

*Dešifriraj* djeluje na označene šifrirane datoteke ili na onu pod pokazivačem i zapisuje svaku natrag uz sebe
pod nazivom bez nastavka. Lozinka se traži samo kada je neka datoteka treba, i to jednom za sve.

## Pretvori tekst

*Datoteka > Kodiranje > Pretvori tekst* prepisuje označene tekstualne datoteke, ili onu pod pokazivačem, u drugom
kodiranju ili s drugim završecima redaka. Svaka se datoteka mijenja na mjestu.

![Okvir Pretvori tekstualne datoteke: kodiranje u koje se piše, kako čitati ostale datoteke i završeci redaka](shots/convert-text.svg)

- *Kodiranje* je kodiranje u kojem se datoteke zapisuju.
- *Čitaj ne-UTF-8 kao* je kodiranje koje se pretpostavlja za datoteku koja nije UTF-8 i nema oznaku redoslijeda
  bajtova. Ako nijedno nije izabrano, takva se datoteka ostavlja na miru.
- *Završeci redaka*: *Zadrži od svakog retka*, *LF (Unix)*, *CRLF (DOS, Windows)* ili *CR (klasični Mac)*.
- *Zadrži vremena datoteka* daje svakoj prepisanoj datoteci vrijeme koje je imala.

Datoteka koja izgleda binarno, ona čiji tekst izabrano kodiranje ne može zapisati i vrlo velika datoteka ostavljaju
se na miru, a o razlogu ste obaviješteni. Datoteka koja bi ispala nepromijenjena ne zapisuje se.

## Otvori pomoću

*Datoteka > Otvori pomoću* otvara datoteku pod pokazivačem u jednoj od aplikacija radne površine, izabranoj s
popisa onih koje rukuju njezinom vrstom, uobičajena na prvom mjestu.

- *Ostale aplikacije* navodi sve ostale instalirane aplikacije.
- *Postavi zadano* bira aplikaciju u kojoj se ta vrsta otvara ubuduće i ne otvara ništa.
- *Naredba* traži vlastiti naredbeni redak. `!.!` u njemu označava datoteku; bez toga se naziv datoteke dodaje na
  kraj. Naredba se izvodi u konzoli, a svaki nastavak pamti povijest korištenih naredbi.

Treba mu `gio` radne površine ili KDE-ovi alati; vidi *Integracija s radnom površinom* na stranici
[Komunikacija](settings.md#komunikacija) u postavkama. Datoteka na poslužitelju prvo se dohvaća. Ono što
aplikacija promijeni ne šalje se natrag; ono što promijeni *Naredba* šalje se, kada naredba završi.

`Enter` na datoteci koju nijedan unos u `extensions.ini` ne preuzima također je otvara u aplikaciji radne
površine, dok je na stranici [Ploče datoteka](settings.md#ploče-datoteka) označeno *Ostale datoteke radnoj površini*.

## Ispis

`Ctrl+F9` ili *Datoteka > Ispis* nakon pitanja ispisuje odabrane datoteke. Idu na pisač sustava preko `lp`, ili
`lpr` gdje nema `lp`, koji ispisuju na `$PRINTER` ili zadani pisač. Mape se preskaču, a svakoj se datoteci
uklanja oznaka čim ode na pisač. Uređivač svoj tekst ispisuje s `F8`.
