# Dodaci

Dodatak je kôd koji je napisao netko drugi, a ne autori Navigatora, i koji Navigator učitava pri pokretanju. Dodatak
može dodati naredbe, stavke izbornika, prozore, postavke, stupce ploča, veze i formate arhiva, ili odbiti neku
operaciju (dodatak može, primjerice, spriječiti brisanje određenih datoteka). Dodaci nisu dio DOS Navigatora, koji
ih nije imao.

**Dodatak radi s vašim pravima**: može čitati i mijenjati sve što možete i vi. Instalirajte dodatke iz kataloga,
čije je dodatke netko pročitao, ili od ljudi kojima vjerujete.

Svaka promjena dodataka stupa na snagu pri sljedećem pokretanju Navigatora. Navigator nikada ne učitava niti
uklanja dodatak dok radi.

## Gdje dodaci dodaju u izbornike

Dodaci ne produljuju izbornike Navigatora. Igra je u `≡ > Igre`, koje zauzima mjesto stavke *Igra* čim se
instalira dodatak s igrom, a vlastita igra Navigatora je prva. Ono što dodatak doda u neki drugi izbornik nalazi se
u podizborniku *Dodaci* tog izbornika (`Alati > Dodaci`, `Disk > Dodaci`), kao što je i ono što doda u izbornik
desnog klika u podizborniku *Dodaci* tog izbornika. Svaki se pojavljuje tek kad neki dodatak nešto stavi u njega.

Značajka koja je bila dio Navigatora prije nego što je postala jedan od [Navigatorovih vlastitih
dodataka](#navigatorovi-vlastiti-dodaci) zadržava staro mjesto: *Datoteka > Projekti*, *Datoteka > Kodiranje >
Šifriranje*, *Editor > Mogućnosti > Podijeljeni pregled*, *Editor > Jezični poslužitelj*, *Disk > Veličine mapa*, i stavke *Alati > Veza* i *Alati > Udaljena ljuska*.

## Navigatorovi vlastiti dodaci

I ove dodatke pišu autori Navigatora, ali oni nisu dio paketa Navigatora: instalirajte neki iz
[kataloga](#katalog) ili naredbom `nav plugin install ID`. Kad se instalira, njegov priručnik naveden je pod
*Dodaci* na kraju sadržaja pomoći.

| Dodatak | Što dodaje |
|---|---|
| `ftp`, `smb`, `s3`, `rclone` | FTP i FTPS poslužitelje, dijeljene mape Windowsa i Sambe, Amazon S3 i kompatibilna spremišta, i svako udaljeno spremište koje rclone ima |
| `containers`, `k8s` | Docker i Podman spremnike, Android uređaje preko adb-a, Kubernetes podove |
| `documents` | reStructuredText, PDF, EPUB, Word, OpenDocument i druge, koje `F3` prikazuje kao stranicu |
| `encryption` | *Datoteka > Kodiranje > Šifriranje*, s GnuPG-om ili age-om |
| `dirsizes` | *Disk > Veličine mapa*: što zauzima prostor u nekoj mapi |
| `preview` | *Editor > Mogućnosti > Podijeljeni pregled*: Prikaži Markdown ili HTML tekst iscrtan pokraj samog sebe |
| `lsp` | *Editor > Jezični poslužitelj*: Otvori tekst na jezičnom poslužitelju koji mu lsp.ini određuje |
| `api` | *Alati > Dodaci > API klijent*: HTTP zahtjevi poslani i čuvani onako kako ih čuva Bruno, s okruženjima i poviješću; uvoz iz Postmana, OpenAPI-ja i cURL-a |
| `irc` | *Alati > Dodaci > IRC klijent*: IRC onako kako ga govori mIRC, kartica za svaki kanal i privatni razgovor, s dnevnicima i prijenosom datoteka DCC-om |
| `projects` | *Datoteka > Projekti*: stablo mape pokraj uređivača, njezine datoteke u karticama |
| `processes`, `services` | Popis procesa i nadzor sustava; usluge sustava |
| `git`, `vcs` | Dnevnik, commitove i grane gita; slova stanja za git, Mercurial, Subversion i Jujutsu |

Katalog navodi ostale: sigurnosne kopije, snimke stanja, sefove, oznake, fotografije, glazbu, alate za PDF,
glazbeni reproduktor, cron zadatke, dijeljenje preko weba, asistenta i igre.

## Prozor dodataka

`Mogućnosti > Dodaci` navodi svaki dodatak, s njegovom inačicom i stanjem:

| Stanje | Što znači |
|---|---|
| Pokrenut | Učitan i radi |
| Isklj. | Onemogućen; Navigator ga ne učitava |
| Neuspjelo | Izazvao je pogrešku pri učitavanju ili pokretanju i izostavljen je. Retci ispod popisa najprije kažu zašto; [`Zašto`](#kad-dodatak-zakaže) prikazuje cijelo izvješće |
| Nije za ovaj Navigator | Napisan je za drugu inačicu Navigatora ili njegova sučelja za dodatke i ne učitava se |
| Uključen po restartu, Isključen po restartu, Uklonjen po restartu, *inačica* po restartu | Promjena koja čeka da se Navigator ponovno pokrene |

Retci ispod popisa govore o dodatku pod pokazivačem: zašto je zakazao ili je izostavljen, ako jest, zatim njegov
opis, kategorija i oznake, pa odakle potječe: instalirao ga je Navigator, instaliran je pipom, ili je mapa u
`plugins/` pokraj `navigator.ini`.

| Gumb | Što radi |
|---|---|
| Omogući, Onemogući | Uključuje ili isključuje dodatak od sljedećeg pokretanja. Zapisuje se u `navigator.ini`, pod `[plugins]` |
| Ukloni | Uklanja dodatak koji je instalirao Navigator i pita treba li ukloniti i njegove postavke, njegove tablice u bazi podataka i njegove datoteke. Dodatak instaliran pipom uklanja se pipom; onaj u `plugins/` brisanjem njegove mape |
| Instaliraj | Instalira dodatak iz datoteke ili s adrese (vidi niže) |
| Katalog | Otvara [katalog](#katalog) |
| Postavke | Otvara stranicu dodatka u `Mogućnosti > Postavke`, za pokrenut dodatak koji je ima |
| Zašto | Za dodatak koji je zakazao ili je izostavljen: [zašto](#kad-dodatak-zakaže), u cijelosti |
| Restartaj | Ponovno pokreće Navigator, zadržavajući prozore na radnoj površini, kako bi promjene stupile na snagu. Pita za nespremljene tekstove i posao u pozadini kao i pri izlasku |
| Zatvori | Zatvara prozor. Ono što su gumbi učinili ostaje |

## Kad dodatak zakaže

`Zašto` otvara prozor s razlogom zbog kojeg je dodatak zakazao i, ispod njega, izvješćem koje je Navigator zapisao
u `errors.log` (pokraj svoje baze podataka) kad je dodatak izazvao pogrešku dok je uvožen, registriran ili
pokretan: pogrešku i retke koda iz kojih je došla, a posljednji redak je sama pogreška. `Kopiraj` stavlja razlog i
izvješće u međuspremnik, da ih pošaljete onome tko održava dodatak. Dodatak izostavljen prije nego što se izvršio
ikoji njegov kôd (njegov `plugin.toml` nije se mogao pročitati, ili je za neki drugi Navigator) nema izvješća:
razlog je sve što postoji.

Česti razlozi:

| Razlog | Što učiniti |
|---|---|
| `loading: ModuleNotFoundError: No module named ...` | Dodatku treba biblioteka koja nije instalirana. Ponovno ga instalirajte iz kataloga, koji instalira sve što mu treba, ili instalirajte biblioteku |
| `... is not an installed package` | Ulazna točka navodi paket koji Python ne može pronaći: dodatak uklonjen pipom, ali ne potpuno. Ponovno ga instalirajte ili uklonite pipom |
| `... has the id` | Dva dodatka imaju isti id; učitava se prvi pronađeni, a drugi se izostavlja |

## Katalog

`Katalog` čita indeks dodataka, popis dodataka koje su održavatelji Navigatora pročitali, i prikazuje ih u mreži
velikoj koliko zaslon dopušta. Tipkajte u `Traži` (ili samo tipkajte u mreži) da ostanu dodaci koji u nazivu, opisu
ili oznakama imaju svaku utipkanu riječ. `Kategorija` zadržava one jedne vrste: datoteke i pogoni, preglednici i
dokumenti, razvoj, sustav, multimedija, produktivnost, UI, igre, ili sve. Svaki redak prikazuje:

| Stupac | Što prikazuje |
|---|---|
| Stanje | *Instalirano*, *Ažuriranje* (izašlo je izdanje novije od vašeg), *Nedostupno* (nijedno izdanje ne odgovara ovom Navigatoru, Pythonu ili računalu), ili ništa: nije instaliran |
| Dodatak, Naziv | id dodatka i njegov naziv |
| Kategorija | Koja je vrsta dodatka (na dovoljno širokom zaslonu; inače se prikazuje ispod mreže) |
| Najnovija | Njegovo najnovije izdanje koje odgovara ovom Navigatoru, Pythonu i računalu |
| Instalirano | Inačica koju imate, ako je imate |
| Opis | Što radi (na dovoljno širokom zaslonu; inače se prikazuje ispod mreže) |

Instalirani dodaci crtaju se bojom isticanja u popisu, ažuriranja podebljano, a nedostupni blijedo. Klik na naslov
stupca razvrstava po njemu, a još jedan obrće redoslijed. Redak iznad mreže broji navedene dodatke, koliko ih je
instalirano i koliko ima ažuriranje. Ispod mreže je opis dodatka pod pokazivačem, njegova kategorija i oznake, i
što je od njega instalirano.

Gumb pokraj nje kaže što će učiniti: `Instaliraj` instalira najnovije prikladno izdanje, `Ažuriranje` njime
zamjenjuje vašu inačicu, a na njemu piše `Instalirano` (i ništa ne radi) kad imate najnovije. Dvoklik na redak, ili
Enter na njemu, radi isto. Katalog ostaje otvoren, a njegov redak postaje *Instalirano*, pa možete prijeći na
sljedeći dodatak. `Ažuriraj sve`, na vrhu, ažurira svaki dodatak koji ima ažuriranje, jedan za drugim, uz traku
napretka; `Odustani` zaustavlja kad se dovrši dodatak koji se instalira, a dodatak koji zakaže navodi se na kraju,
dok se ostali ipak ažuriraju. Ono što je instalirano radi od sljedećeg pokretanja Navigatora: zatvaranje kataloga
vraća u prozor dodataka, gdje to čini `Restartaj`.

Svaki dodatak i svaka biblioteka koja mu treba preuzimaju se i provjeravaju prema kontrolnom zbroju koji daje
indeks; datoteka koja se razlikuje odbija se. Indeks je potpisan, a Navigator provjerava potpis kad je instaliran
`gpg`. Kad redak na dnu kataloga kaže da indeks nije provjeren, Navigator ga nije mogao provjeriti i oslanja se na
sigurnu vezu i kontrolne zbrojeve.

## Instaliranje iz datoteke

`Instaliraj` traži wheel dodatka (datoteku `.whl`), `.zip` njegova paketa, ili `https://` adresu jednog od njih.
Dodatak instaliran na ovaj način nitko nije pregledao, pa Navigator pita prije nego što ga instalira.

## Iz naredbenog retka

Naredba `nav plugin` radi isto bez otvaranja Navigatora:

```
nav plugin list                    svaki dodatak i njegovo stanje
nav plugin search WORDS            dodaci iz kataloga s tim riječima (--category ID: jedne vrste)
nav plugin install NAME            dodatak iz kataloga (NAME==VERSION za jedno izdanje)
nav plugin install FILE.whl        dodatak iz datoteke ili s https:// adrese, nakon pitanja
nav plugin update                  novija izdanja onoga što je katalog instalirao
nav plugin disable NAME            i enable
nav plugin remove NAME             --purge uklanja i njegove postavke, tablice i datoteke
nav plugin info NAME               što dodatak kaže o sebi, i gdje se nalazi
```

`nav --no-plugins` pokreće Navigator bez ijednog dodatka, što pomaže kad dodatak sprječava Navigator da radi.

## Gdje se čuvaju dodaci

Navigator čuva dodatke koje instalira u `~/.local/share/navigator/plugins/` (pod `$XDG_DATA_HOME` kad je ona
postavljena), a vlastite datoteke dodatka u `~/.local/share/navigator/plugin-data/`. Navigator ne učitava dodatak iz
mape koju drugi korisnik može mijenjati. Stranice pomoći nekog dodatka navedene su na stranici sadržaja ove pomoći,
pod *Dodaci*.
