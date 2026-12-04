# Postavke

*Mogućnosti > Postavke* sadrži sve postavke na petnaest stranica. `Ctrl+PgUp` i `Ctrl+PgDn` mijenjaju stranice;
stavke pod *Mogućnosti > Konfiguracija* i *Mogućnosti > Upravitelj datoteka* otvaraju okvir na njihovoj stranici.
Zadržite li pokazivač miša na mogućnosti, prikazat će se što ona radi.

*OK* odmah primjenjuje promjene i zapisuje ih u `navigator.ini`. *Odustani* ih odbacuje.

![Okvir Postavke na stranici Potvrde, s karticama stranica pri vrhu](shots/settings.svg)

## Sustav

![Okvir Postavke na stranici Sustav: mogućnosti, privremena mapa, što učiniti pri neočekivanoj pogrešci, prijava zastoja i root pristup](shots/settings-system.svg)

- *Unutarnji uređivač* i *Unutarnji preglednik*: `F4` i `F3` koriste Navigatorov vlastiti uređivač i preglednik.
  Isključeno, pokreću program naveden u `$EDITOR` i `$PAGER`.
- *Koristi sustavski međuspremnik*: kopiranje u međuspremnik radne površine i lijepljenje iz njega. Isključeno,
  Navigator vodi vlastiti međuspremnik.
- *Prikaži skrivene datoteke*: nova ploča prikazuje skrivene datoteke. `Ctrl+H` to mijenja za jednu ploču.
- *Sync nakon kopiranja*: svaka kopirana datoteka upisuje se na disk prije nego što se smatra gotovom.
- *Unutarnji terminal*: `Ctrl+O` prikazuje konzolu unutar Navigatora. Isključeno, cijeli terminal predaje ljusci.
- *Prozori naredbi uvećani* i *Prozori naredbi modalni*: kako se otvara naredba pokrenuta u vlastitom prozoru.
- *Privremena mapa*: kamo idu privremene datoteke. Prazno znači `$TMPDIR`.
- *Neočekivane pogreške*: neočekivana pogreška ili prikazuje poruku s pojedinostima, ili zatvara Navigator i ispisuje
  ih.
- *Prijavi zastoj nakon*: koliko sekundi Navigator smije prestati odgovarati prije nego što se razlog zapiše u
  `errors.log`.
- *Root pristup*: kako se korak kojem je odbijeno dopuštenje može ponoviti kao root: preko `sudo`, preko `pkexec`
  ili nikako.
- *Drži root otvoren*: koliko minuta root pristup ostaje otvoren nakon zadnje uporabe. Vidi [Rad kao root](as-root.md).

## Pokretanje

![Okvir Postavke na stranici Pokretanje: mogućnosti pokretanja i zatvaranja](shots/settings-startup.svg)

- *Automatski pokreni korisnički izbornik*: korisnički izbornik (`F2`) otvara se kad se Navigator pokrene.
- *Očisti povijest*: stavke povijesti koje nisu prikvačene uklanjaju se pri svakom pokretanju.
- *Izađi nakon sata neaktivnosti*: Navigator se zatvara nakon sat vremena bez tipke ili klika.
- *Automatski spremi radnu površinu*: prozori se spremaju pri izlasku i vraćaju pri sljedećem pokretanju.
- *Zadrži mapu*: aktivna ploča zadržava svoju mapu nakon naredbe i u vraćenoj radnoj površini.

## Sučelje

![Okvir Postavke na stranici Sučelje: mogućnosti zaslona, veličina povijesti i odgoda savjeta, te jezik, boje, znakovi, oznake, smjer, kartice i traka prozora](shots/settings-interface.svg)

- *Sat*, *Sakrij traku izbornika*, *Sakrij redak stanja*: sat na traci izbornika, sama traka izbornika do `F10` i
  traka tipki u donjem retku.
- *ESC za korisnički zaslon*: `Esc` na praznom naredbenom retku prikazuje konzolu do sljedeće tipke.
- *Sakrij naredbeni redak* i *Automatski sakrij naredbeni redak*: sakrij naredbeni redak uvijek ili dok je prazan.
- *Blok pokazivač pri umetanju*: blok pokazivač u naredbenom retku.
- *Zapamti položaj uređivača* i *Zapamti položaj preglednika*: datoteka se ponovno otvara u prozoru i na mjestu na
  kojem je ostavljena.
- *Prati povijest uređivanja*, *Prati povijest pregleda*, *Prati mape*: vode popise koje prikazuju `Alt+PgUp`,
  `Alt+PgDn` i `Alt+Backspace`.
- *Povijest*: koliko stavki čuva svaki popis povijesti.
- *Savjeti (ms)*: koliko dugo miš miruje prije prikaza savjeta; 0 za bez savjeta.
- *Jezik*: jezik naziva i poruka.
- *Boje*: koliko se boja šalje terminalu.
- *Znakovi*: koje znakove font terminala treba imati: obični ASCII, Unicode ili ikone Nerd Fonta.
- *Priguši iza dijaloga*: ono što je iza dijaloga crta se prigušeno.
- *Oznake*: kako se crtaju potvrdni okviri i izborni gumbi.
- *Smjer teksta*: slijeva udesno, zdesna ulijevo ili kako jezik traži.
- *Kartice*: gdje ovaj okvir prikazuje svoje kartice.
- *Traka prozora*: jesu li otvoreni prozori navedeni na traci izbornika, brojem ili s naslovima.

## Potvrde

Svaki okvir tjera Navigator da pita prije radnje: brisanja jedne datoteke, brisanja više datoteka, brisanja mape koja
nije prazna, brisanja datoteka samo za čitanje, stvaranja mape koju imenuje kopiranje, povuci-i-ispusti, izlaska,
spremanja u uređivaču, brisanja knjižne oznake i zatvaranja prozora naredbe čija se naredba još izvršava.

## Čuvari

![Okvir Postavke na stranici Čuvari: odabrani i dostupni čuvari zaslona te vrijeme prije pokretanja](shots/settings-savers.svg)

Čuvar zaslona preuzima zaslon nakon određenog vremena bez tipke ili klika.

- *Odabrani* čuvari izmjenjuju se. *Dodaj* prebacuje jednog iz *Dostupni*, a *Ukloni* ga vadi.
- *Vrijeme* je koliko dugo treba čekati, ili *Nikad*.
- *Čuvar pozivaj mišem*: pomicanje pokazivača u gornji desni kut odmah pokreće čuvara; dok je u donjem desnom kutu,
  nijedan se ne pokreće.

## Zemlja

![Okvir Postavke na stranici Zemlja: oblik datuma, vrijeme, prvi dan tjedna, kalendar i primjer](shots/settings-country.svg)

- *Oblik datuma*: redoslijed u kojem se pišu datumi, ili *Vlastiti* s oblikom ispisanim u retku *Vlastiti oblik*.
- *Vrijeme*: 12-satni ili 24-satni sat.
- *Tjedan počinje*: prvi dan tjedna u kalendarima.
- *Kalendarski sustav* i *Prikaz*: koji kalendar prikazuje prozor Kalendar i stoji li uz gregorijanski.

*Primjer* prikazuje datum i vrijeme ispisane kako je odabrano.

## Uređivač/Preglednik

![Okvir Postavke na stranici Uređivač/Preglednik: mogućnosti uređivača i preglednika, margine, veličina tabulatora, završeci redaka i pričuvno kodiranje](shots/settings-editor-viewer.svg)

Čime počinje novi prozor uređivača ili preglednika. Većina mogućnosti uređivača može se za jedan prozor promijeniti u
njegovu izborniku *Mogućnosti*.

Mogućnosti uređivača:

- *Stvaraj sigurnosne kopije*: spremanje s `F2` zadržava staru datoteku kao `NAME.bak`.
- *Backspace izvlači*: `Backspace` u početnim razmacima vraća na uvlaku retka iznad.
- *Automatske zagrade*: upisivanje `(`, `{` ili `[` upisuje i njihov par.
- *Auto uvlačenje*: `Enter` uvlači novi redak kao onaj iznad.
- *Auto prijelom* i *Poravnaj pri prijelomu*: redak upisan preko desne margine prelama se, a ostavljeni se redak
  proširuje do margine.
- *Okomiti blokovi*: blokovi se označavaju kao stupci.
- *Optimalno punjenje*: razmaci koji dosežu tabulatorsku točku zapisuju se kao tabulator.
- *Istakni redak* i *Istakni stupac*: ističu se redak i stupac pokazivača.
- *Trajni blokovi*: blok ostaje označen kad se pokazivač pomakne. *Prepiši blokove*, kad je to isključeno:
  tipkanje i lijepljenje zamjenjuju blok.
- *Zaključaj datoteku*: uređivač drži zaključavanje svoje datoteke koje drugi programi vide.
- *Tipka Tab umeće tab*: `Tab` umeće znak tabulatora, a ne razmake.
- *Brojevi redaka*: redci su numerirani s lijeve strane.
- *Jezični poslužitelj*: novi uređivač otvara svoj tekst na [jezičnom poslužitelju](editor.md#jezični-poslužitelji) koji
  mu `lsp.ini` imenuje. Zadano isključeno, jer pokreće program.
- *Traka mogućnosti*: donji okvir prikazuje mogućnosti prozora, a klik jednu od njih mijenja.

Mogućnosti preglednika: *Heks način* otvara datoteke heksadekadski, *Prelamaj retke* prelama duge retke, a *Traka
mogućnosti* je kao u uređivača.

- *Lijeva margina*, *Desna margina*, *Odlomak*: margine za [oblikovanje odlomaka](editor.md#margine).
- *Tabulator*: širina tabulatora.
- *Završeci (uređivač)*: završetak retka koji dobiva nova datoteka.
- *Pričuvno kodiranje*: kodiranje u kojem uređivač čita datoteku koja nije UTF-8.

## Vrste pregleda

![Okvir Postavke na stranici Vrste pregleda: svaka vrsta datoteke koju F3 prikazuje posebno, s okvirom za uključivanje i maskama datoteka](shots/settings-viewer-types.svg)

Koje datoteke `F3` prikazuje kao nešto drugo osim njihova teksta: Markdown, reStructuredText i HTML kao stranicu, PDF
kao njegov tekst, slike kao slike, CSV i TSV kao tablicu, a strukturirane datoteke (JSON, YAML, TOML, XML) kao
stablo. Svaka vrsta ima okvir za uključivanje i redak s [maskama datoteka](panels.md#maske-datoteka) koje kažu na koje se
datoteke odnosi. *SQLite baze* je maska za datoteke koje se otvaraju kao baza podataka.

## Ploče datoteka

![Okvir Postavke na stranici Ploče datoteka: ponašanje i mogućnosti prikaza ploča, desna tipka i pamćenje postavki mapa](shots/settings-file-manager.svg)

Ponašanje:

- *Automatski mijenjaj mapu*: ploča prati pokazivač u stablu pokraj nje.
- *Povuci-i-ispusti iz stupaca*: datoteke se mogu mišem povući iz ploče.
- *Zvučni signal nakon kopiranja*: zvono terminala oglasi se kad kopiranje završi.
- *ENTER otvara arhivu*: `Enter` na arhivi ulazi u nju kao u mapu.
- *ENTER montira slike diska*: `Enter` na datoteci `.iso` ili `.img` montira je i otvara.
- *RAZMAK mijenja odabir*, *DEL briše datoteke*, *BS - u nadređenu mapu*: te tipke djeluju na ploču dok je naredbeni
  redak prazan.
- *Koristi ←/→ tipke*: strelice, `Home` i `End` uređuju naredbeni redak koji ima tekst. Isključeno, to rade sa
  `Shift`.
- *Automatski osvježi ploče*: ploča ponovno čita svoju mapu kad se promijeni na disku.
- *F8 premješta u smeće*: `F8` premješta datoteke u Smeće umjesto da ih briše.
- *Ostale datoteke radnoj površini*: `Enter` na datoteci za koju nije postavljen nijedan program otvara je u aplikaciji
  radne površine.
- *Vrati na zadnji položaj*: povratak u mapu postavlja pokazivač onamo gdje je ostavljen.
- *Širina stupca Miller*: širina stupca u prikazu Miller.

Prikaz:

- *Naslovi stupaca*: redak naslova iznad stupaca.
- *Razdjelnik infa*: crta iznad zbrojeva ispod popisa.
- *Znak označavanja* i *Znak*: označena datoteka označava se znakom, i to kojim.
- *Redak cilja veze*: redak ispod ploče pokazuje kamo pokazuje simbolička veza.
- *Zastavice mogućnosti*: donji okvir prikazuje mogućnosti ploče, a klik jednu od njih mijenja.
- *Stanje Gita*: u git radnom stablu, stanje svake datoteke i grana u naslovu.

*Desna tipka* bira što desna tipka miša radi u ploči: otvara kontekstni izbornik ili označava datoteke. *Zapamti
postavke mape* bira koje mape zadržavaju svoj redoslijed, prikaz, stupce i masku datoteka.

## Info ploča

![Okvir Postavke na stranici Info ploča: retci koje prikazuje informacijska ploča, svi označeni](shots/settings-drive-info.svg)

Koje retke prikazuje informacijska ploča (`Ctrl+L`): naziv mape, njezine zbrojeve, datoteku pod pokazivačem, pojedinosti
o mediju, veličinu, slobodan prostor i oznaku volumena, memoriju računala i informacijsku datoteku mape.

## Zadano za ploče

![Okvir Postavke na stranici Zadano za ploče: redoslijed, reci ispod popisa, lijeva ploča i način ploče](shots/settings-panel-defaults.svg)

Kako počinju ploče novog upravitelja datoteka.

- *Razvrstaj po...* i *Obrnuti redoslijed*: redoslijed kojim se datoteke navode.
- *Veličina mape*: veličina svake mape izračunava se i prikazuje.
- *Trenutna datoteka*, *Odabrane datoteke*, *Zbrojevi*, *Slobodan prostor*: reci ispod popisa.
- *Boje datoteka*: datoteke se boje prema vrsti.
- *Izvršne prvo* i *Arhive prvo*: te se datoteke navode prije ostalih.
- *Lijeva ploča novog upravitelja bit će...*: ploča datoteka, informacijska ploča, stablo ili ništa.
- *Način ploče*: jednostavni, detaljni ili popisni prikaz.

## Stupci

![Okvir Postavke na stranici Stupci: stupci za disk, za traženje datoteka i za arhivu](shots/settings-column-defaults.svg)

Koje stupce ploča prikazuje u detaljnom prikazu, zasebno za tri vrste popisa. `Alt+K` ih mijenja za jednu ploču; vidi
[Postavljanje stupaca](panels.md#postavljanje-stupaca).

- *Disk*: mapa na disku ili poslužitelju. Stupci su *Veličina*, *Atributi*, *Veze* (koliko imena datoteka ima),
  *Vlasnik* i *Datum*.
- *Traženje*: popis kojim [Traženje datoteke](panels.md#pronađi-datoteku) puni ploču. Isti stupci.
- *Arhive*: unutar arhive. *Izv. veličina*, *Sažeto*, *Omjer* (koliko je sažeto), *Atributi*, *Vlasnik* i *Datum*.

## Isticanje

![Okvir Postavke na stranici Isticanje: maske datoteka pet skupina koje ploče boje](shots/settings-highlight-groups.svg)

[Maske datoteka](panels.md#maske-datoteka) pet skupina koje ploče boje: *Slike*, *Zvuk i video*, *Dokumenti*, *Izvorni
kod* i *Privremene*. Datoteka koja odgovara maski skupine navodi se bojom te skupine dok je za ploču označeno *Boje
datoteka*. Same boje pripadaju temi, a mijenjaju se pod *Mogućnosti > Boje* ([Boje](customizing.md#boje)).

Te skupine boje nazive u pločama; koje boje dobiva tekst unutar datoteke u pregledniku i uređivaču, postavlja se u
`highlight.ini` ([Isticanje sintakse](editor.md#isticanje-sintakse)).

## Komunikacija

![Okvir Postavke na stranici Komunikacija: vremena veza, dohvaćene datoteke, integracija s radnom površinom, ssh mogućnosti i obavijesti](shots/settings-remote.svg)

- *Keep-alive svakih*: koliko se često šalje poruka da veza s poslužiteljem ostane otvorena.
- *Spajanje čeka*: koliko dugo čekati da poslužitelj odgovori.
- *Zatvori neaktivnu vezu nakon*: koliko dugo neiskorištena veza ostaje otvorena.
- *Traži promjene svakih*: koliko se često provjerava je li se mapa poslužitelja promijenila.
- *Promijenjena dohvaćena datoteka ide natrag*: šalje li se takva datoteka ponovno: nakon pitanja, uvijek ili nikad.
- *Integracija s radnom površinom*: usluge koje radna površina nudi za volumene, veze i otvaranje datoteka.
- *ssh mogućnosti udaljene ljuske*: riječi dodane naredbi `ssh` svake udaljene ljuske.
- *Obavijesti kad dugi postupak završi bez nadzora*: kako se radnoj površini javlja da je dugi postupak završio dok je
  terminal bio u pozadini.

## Alati

![Okvir Postavke na stranici Alati: datoteke identiteta age te koliko često čitaju popis procesa, usluge i nadzor sustava](shots/settings-tools.svg)

- *Datoteke identiteta age*: datoteke ključeva kojima `age` dešifrira.
- *Popis procesa čita svakih*, *Usluge čitaju svakih*, *Nadzor sustava čita svakih*: koliko se često ti prozori
  osvježavaju.
- *Upravitelj usluga*: s kojim upraviteljem usluga razgovara prozor Usluge.
- *Retci žurnala za F3*: koliko dnevnika neke usluge `F3` otvara.
