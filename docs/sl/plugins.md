# Vtičniki

Vtičnik je koda, ki jo je napisal nekdo drug kot avtorji Navigatorja in ki jo Navigator naloži ob zagonu. Vtičnik
lahko doda ukaze, vnose v menijih, okna, nastavitve, stolpce plošč, povezave in oblike arhivov ali pa zavrne neko
operacijo (vtičnik lahko na primer prepreči brisanje določenih datotek). Vtičniki niso del DOS Navigatorja, ki jih ni
imel.

**Vtičnik teče z vašimi pravicami**: bere in spreminja lahko vse, kar lahko vi. Vtičnike nameščajte iz kataloga,
katerega vtičnike je nekdo prebral, ali od ljudi, ki jim zaupate.

Vsaka sprememba vtičnikov začne veljati ob naslednjem zagonu Navigatorja. Navigator med delovanjem nikoli ne naloži
ali odstrani vtičnika.

## Kam vtičniki dodajajo v menije

Vtičniki ne podaljšujejo Navigatorjevih menijev. Igra je v `≡ > Igre`, ki zasede mesto vnosa *Igra*, ko je
nameščen vtičnik z igro, Navigatorjeva lastna igra pa je prva. Kar vtičnik doda v drug meni, je v podmeniju
*Vtičniki* tega menija (`Orodja > Vtičniki`, `Disk > Vtičniki`), tako kot je tisto, kar doda v meni desnega klika,
v podmeniju *Vtičniki* tega menija. Vsak se pojavi šele, ko vanj kak vtičnik nekaj doda.

Funkcija, ki je bila del Navigatorja, preden je postala eden od [Navigatorjevih lastnih
vtičnikov](#navigatorjevi-lastni-vtičniki), ohrani svoje staro mesto: *Datoteka > Projekti*, *Datoteka > Kodiranje >
Šifriranje*, *Editor > Možnosti > Predogled ob strani*, *Editor > Jezikovni strežnik*, *Disk > Velikosti map* ter vnosi v *Orodja > Povezava* in *Orodja > Oddaljena lupina*.

## Navigatorjevi lastni vtičniki

Tudi te vtičnike pišejo avtorji Navigatorja, vendar niso del Navigatorjevih paketov: namestite jih iz
[kataloga](#katalog) ali z `nav plugin install ID`. Ko je vtičnik nameščen, je njegov priročnik naveden pod
*Vtičniki* na koncu vsebine pomoči.

| Vtičnik | Kaj doda |
|---|---|
| `ftp`, `smb`, `s3`, `rclone` | Strežnike FTP in FTPS, skupne mape Windows in Samba, Amazon S3 in združljive shrambe ter vse oddaljene shrambe, ki jih ima rclone |
| `containers`, `k8s` | Vsebnike Docker in Podman, naprave Android prek adb, pode Kubernetes |
| `documents` | reStructuredText, PDF, EPUB, Word, OpenDocument in druge, ki jih `F3` prikaže kot stran |
| `encryption` | *Datoteka > Kodiranje > Šifriranje*, z GnuPG ali age |
| `dirsizes` | *Disk > Velikosti map*: kaj zaseda prostor v mapi |
| `preview` | *Editor > Možnosti > Predogled ob strani*: Prikaži besedilo Markdown ali HTML izrisano ob njem |
| `lsp` | *Editor > Jezikovni strežnik*: Odpri besedilo na jezikovnem strežniku, ki ga zanj določa lsp.ini |
| `api` | *Orodja > Vtičniki > Odjemalec API*: zahteve HTTP, poslane in hranjene tako, kot jih hrani Bruno, z okolji in zgodovino; uvoz iz Postmana, OpenAPI in cURL |
| `irc` | *Orodja > Vtičniki > Odjemalec IRC*: IRC tako, kot ga govori mIRC, zavihek za vsak kanal in zasebni pogovor, z dnevniki in prenosom datotek prek DCC |
| `projects` | *Datoteka > Projekti*: drevo mape ob urejevalniku, njene datoteke v zavihkih |
| `processes`, `services` | Seznam procesov in nadzornik sistema; storitve sistema |
| `git`, `vcs` | Dnevnik, uveljavitve in veje gita; črke stanja za git, Mercurial, Subversion in Jujutsu |

Katalog navaja ostale: varnostne kopije, posnetke stanja, trezorje, oznake, fotografije, glasbo, orodja za PDF,
predvajalnik glasbe, opravila cron, deljenje prek spleta, pomočnika in igre.

## Okno vtičnikov

`Možnosti > Vtičniki` navede vse vtičnike z njihovo različico in stanjem:

| Stanje | Kaj pomeni |
|---|---|
| Teče | Naložen in deluje |
| Izklop. | Onemogočen; Navigator ga ne naloži |
| Neuspešno | Med nalaganjem ali zagonom je sprožil napako in je bil izpuščen. Vrstice pod seznamom najprej povedo zakaj; [`Zakaj`](#ko-vtičnik-odpove) pokaže celotno poročilo |
| Ni za ta Navigator | Napisan je bil za drugo različico Navigatorja ali njegovega vmesnika za vtičnike in se ne naloži |
| Vklopljen po zagonu, Izklopljen po zagonu, Izbrisan po zagonu, *različica* po zagonu | Sprememba, ki čaka na naslednji zagon Navigatorja |

Vrstice pod seznamom se nanašajo na vtičnik pod kazalko: zakaj je odpovedal ali bil izpuščen, če se je to zgodilo,
nato njegov opis, kategorija in oznake, nato od kod izvira: namestil ga je Navigator, nameščen je s pipom ali je
mapa v `plugins/` ob `navigator.ini`.

| Gumb | Kaj naredi |
|---|---|
| Omogoči, Onemogoči | Vklopi ali izklopi vtičnik od naslednjega zagona. Zapiše se v `navigator.ini`, pod `[plugins]` |
| Izbriši | Odstrani vtičnik, ki ga je namestil Navigator, in vpraša, ali naj odstrani tudi njegove nastavitve, njegove tabele v podatkovni zbirki in njegove datoteke. Vtičnik, nameščen s pipom, se odstrani s pipom; tistega v `plugins/` z brisanjem njegove mape |
| Namesti | Namesti vtičnik iz datoteke ali z naslova (glejte spodaj) |
| Katalog | Odpre [katalog](#katalog) |
| Nastavitve | Odpre stran vtičnika v `Možnosti > Nastavitve`, za delujoč vtičnik, ki jo ima |
| Zakaj | Za vtičnik, ki je odpovedal ali bil izpuščen: [zakaj](#ko-vtičnik-odpove), v celoti |
| Znova zaženi | Znova zažene Navigator in ohrani okna na namizju, da spremembe začnejo veljati. Za neshranjena besedila in delo v ozadju vpraša tako kot ob izhodu |
| Zapri | Zapre okno. Kar so naredili gumbi, ostane |

## Ko vtičnik odpove

`Zakaj` odpre okno z razlogom, zakaj je vtičnik odpovedal, pod njim pa poročilo, ki ga je Navigator zapisal v
`errors.log` (ob svoji podatkovni zbirki), ko je vtičnik sprožil napako med uvozom, registracijo ali zagonom:
napako in vrstice kode, iz katerih je prišla, zadnja vrstica pa je napaka sama. `Kopiraj` da razlog in poročilo v
odložišče, da ju pošljete tistemu, ki vzdržuje vtičnik. Vtičnik, izpuščen, preden se je izvedla katerakoli njegova
koda (njegovega `plugin.toml` ni bilo mogoče prebrati ali pa je za drug Navigator), nima poročila: razlog je vse,
kar je.

Pogosti razlogi:

| Razlog | Kaj storiti |
|---|---|
| `loading: ModuleNotFoundError: No module named ...` | Vtičnik potrebuje knjižnico, ki ni nameščena. Znova ga namestite iz kataloga, ki namesti, kar potrebuje, ali namestite knjižnico |
| `... is not an installed package` | Vstopna točka imenuje paket, ki ga Python ne najde: vtičnik, odstranjen s pipom, a ne v celoti. Znova ga namestite ali ga odstranite s pipom |
| `... has the id` | Dva vtičnika imata isti id; naloži se prvi najdeni, drugi pa se izpusti |

## Katalog

`Katalog` prebere kazalo vtičnikov, seznam vtičnikov, ki so jih prebrali vzdrževalci Navigatorja, in jih prikaže v
mreži, tako veliki, kot dopušča zaslon. Tipkajte v `Išči` (ali kar v mreži), da ostanejo vtičniki, ki imajo vsako
natipkano besedo v imenu, opisu ali oznakah. `Kategorija` obdrži tiste ene vrste: datoteke in pogoni,
pregledovalniki in dokumenti, razvoj, sistem, večpredstavnost, produktivnost, UI, igre ali vse. Vsaka vrstica
prikaže:

| Stolpec | Kaj prikaže |
|---|---|
| Stanje | *Nameščeno*, *Posodobitev* (izšla je novejša izdaja od vaše), *Ni na voljo* (nobena izdaja ne ustreza temu Navigatorju, Pythonu ali računalniku) ali nič: ni nameščen |
| Vtičnik, Ime | id vtičnika in njegovo ime |
| Kategorija | Katere vrste je vtičnik (na dovolj širokem zaslonu; sicer je prikazana pod mrežo) |
| Najnovejša | Njegova najnovejša izdaja, ki ustreza temu Navigatorju, Pythonu in računalniku |
| Nameščeno | Različica, ki jo imate, če jo imate |
| Opis | Kaj naredi (na dovolj širokem zaslonu; sicer je prikazan pod mrežo) |

Nameščeni vtičniki so izrisani v barvi poudarka seznama, posodobitve krepko, nerazpoložljivi pa bledo. Klik na
naslov stolpca razvrsti po njem, še en klik obrne vrstni red. Vrstica nad mrežo prešteje navedene vtičnike, koliko
jih je nameščenih in koliko ima posodobitev. Pod mrežo je opis vtičnika pod kazalko, njegova kategorija in oznake
ter kaj je od njega nameščeno.

Gumb ob njej pove, kaj bo naredil: `Namesti` namesti najnovejšo ustrezno izdajo, `Posodobitev` z njo zamenja vašo
različico, `Nameščeno` (in ne naredi ničesar) pa piše, ko imate najnovejšo. Dvoklik na vrstico ali Enter na njej
naredi isto. Katalog ostane odprt, njegova vrstica pa postane *Nameščeno*, tako da lahko nadaljujete z naslednjim
vtičnikom. `Posodobi vse` na vrhu posodobi vse vtičnike, ki imajo posodobitev, enega za drugim pod vrstico
napredka; `Prekliči` ustavi, ko je vtičnik, ki se nameša, končan, vtičnik, ki odpove, pa je naveden na koncu,
medtem ko se ostali vseeno posodobijo. Kar je nameščeno, deluje od naslednjega zagona Navigatorja: zaprtje kataloga
vrne v okno vtičnikov, kjer to naredi `Znova zaženi`.

Vsak vtičnik in vsaka knjižnica, ki jo potrebuje, se prenese in preveri glede na kontrolno vsoto, ki jo da kazalo;
datoteka, ki se razlikuje, je zavrnjena. Kazalo je podpisano in Navigator preveri podpis, ko je nameščen `gpg`. Ko
vrstica na dnu kataloga pove, da kazalo ni preverjeno, ga Navigator ni mogel preveriti in se zanaša na varno
povezavo in kontrolne vsote.

## Nameščanje iz datoteke

`Namesti` vpraša za wheel vtičnika (datoteko `.whl`), `.zip` njegovega paketa ali naslov `https://` enega od njiju.
Vtičnika, nameščenega na ta način, ni nihče pregledal, zato Navigator vpraša, preden ga namesti.

## Iz ukazne vrstice

Ukaz `nav plugin` naredi isto, ne da bi odprl Navigator:

```
nav plugin list                    vsi vtičniki in njihovo stanje
nav plugin search WORDS            vtičniki iz kataloga s temi besedami (--category ID: ene vrste)
nav plugin install NAME            vtičnik iz kataloga (NAME==VERSION za eno izdajo)
nav plugin install FILE.whl        vtičnik iz datoteke ali z naslova https://, po vprašanju
nav plugin update                  novejše izdaje tega, kar je namestil katalog
nav plugin disable NAME            in enable
nav plugin remove NAME             --purge odstrani tudi njegove nastavitve, tabele in datoteke
nav plugin info NAME               kaj vtičnik pove o sebi in kje je
```

`nav --no-plugins` zažene Navigator brez vtičnikov, kar pomaga, ko vtičnik Navigatorju preprečuje delovanje.

## Kje so shranjeni vtičniki

Navigator hrani vtičnike, ki jih namesti, v `~/.local/share/navigator/plugins/` (pod `$XDG_DATA_HOME`, ko je ta
nastavljena), lastne datoteke vtičnika pa v `~/.local/share/navigator/plugin-data/`. Navigator ne naloži vtičnika
iz mape, ki jo lahko spreminja drug uporabnik. Strani pomoči vtičnika so navedene na strani z vsebino te pomoči,
pod *Vtičniki*.
