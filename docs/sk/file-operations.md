# Operácie so súbormi

Kopírovanie, presun, vytváranie odkazov, rozdeľovanie a kódovanie pracujú s výberom: s označenými súbormi aktívneho
panela, alebo so súborom pod kurzorom, ak nie je nič označené. Väčšina z nich sa otvára s adresárom druhého panela
ako miestom, kam sa uloží výsledok.

## Kopírovanie a presun

`F5` skopíruje výber a `F6` ho premenuje alebo presunie. Obe otvoria rovnaké dialógové okno: riadok s cieľom,
režimy kopírovania a štyri voľby.

![Dialógové okno Kópia: kam kopírovať, čo robiť so súbormi, ktoré tam už sú, a štyri voľby](shots/copy.svg)

### Kam

O tom, čo sa stane, rozhoduje to, čo napíšete do riadka:

| Čo napíšete | Čo to znamená |
|---|---|
| Existujúci adresár, alebo názov končiaci znakom `/` | Súbory sa uložia do tohto adresára |
| Názov so znakom `*` alebo `?` | Každý súbor sa premenuje podľa masky tam, kde sa nachádza |
| Akýkoľvek iný názov, pri jednom vybranom súbore | Nový názov súboru |
| Akýkoľvek iný názov, pri viacerých vybraných súboroch | Adresár, ktorý sa vytvorí a do ktorého sa kopíruje |

Maska sa použije na názov a príponu zvlášť: `*.bak` dá každému súboru príponu `bak`. Maska bez bodky pokrýva celý
názov, takže `*` ponechá každý názov taký, aký je.

`F10` alebo tlačidlo *Strom* vyberie adresár zo stromu. `Down` v riadku otvorí históriu miest, kam ste už kopírovali.

### Čo robiť so súbormi, ktoré tam už sú

| Režim | Čo robí |
|---|---|
| *Prepísať všetky existujúce súbory* | Nahradí ich bez pýtania |
| *Dopísať do všetkých existujúcich* | Pridá každý súbor na koniec toho, ktorý tam už je |
| *Pýtať sa pri prepise* | Pýta sa pri každom. Odpoveď môže platiť aj pre všetky ostatné |
| *Preskočiť všetky existujúce súbory* | Nechá ich na pokoji a skopíruje ostatné |
| *Obnoviť staré súbory* | Nahradí súbor, len ak je kopírovaný súbor novší |

Keď sa program pýta, tlačidlo *Premenovať* vám umožní dať kópii namiesto toho iný názov.

### Voľby

- *Skontrolovať voľné miesto* zastaví kopírovanie ešte pred jeho začiatkom, ak je na cieli príliš málo miesta.
- *Zachovať atribúty* ponechá kópiám oprávnenia, vlastníka a časy. To, čo sa zachovať nepodarilo, sa oznámi;
  samotné kopírovanie sa napriek tomu podarí.
- *Nasledovať odkazy* skopíruje to, na čo odkaz ukazuje, nie samotný odkaz.
- *Odstrániť zdroje* zmaže originály po ich skopírovaní, čím sa kopírovanie zmení na presun.

Režim a voľby sa pamätajú, kým neukončíte Navigator.

### Počas behu

Okno priebehu ukazuje rýchlosť a zostávajúci čas. Tlačidlo *Pozadie* odošle kopírovanie do pozadia, aby ste mohli
pracovať ďalej: v lište ponúk sa objaví percento a kliknutie naň vráti okno späť. Ak má kopírovanie v pozadí
otázku, percento zobrazí `?` a čaká na vás. Tlačidlo *Stop* sa pred prerušením kopírovania opýta.

Skopírované súbory strácajú označenie; preskočené súbory si ho ponechávajú.

`Ctrl+Z` vezme kopírovanie späť; pozrite si [Vrátenie](#vrátenie).

## Vytvorenie adresára

`F7` vytvorí adresár v aktívnom paneli. Napíšte cestu, napríklad `a/b/c`, a vytvoria sa všetky adresáre na ceste,
alebo viac názvov oddelených znakom `;`, a vytvorí sa ich viac.

![Dialógové okno Vytvoriť adresár s riadkom pre názov](shots/make-directory.svg)

## Rýchle premenovanie

`Shift+F6` alebo *Súbor > Nástroje premenovania > Rýchle premenovanie* sa v malom dialógovom okne opýta na nový
názov súboru pod kurzorom. Premenuje jeden súbor tam, kde je; na presun súboru alebo na premenovanie viacerých
podľa masky použite `F6`.

## Hromadné premenovanie

`Alt+A` alebo *Súbor > Nástroje premenovania > Hromadné premenovanie* premenuje označené súbory podľa jedného
vzoru. Zoznam v dolnej polovici ukazuje každý nový názov skôr, než sa čokoľvek vykoná, a riadok pod ním hovorí, čo
je zlé, keď sa názov nedá použiť: prázdny názov, názov so znakom `/`, dva súbory s rovnakým názvom alebo názov,
ktorý je už obsadený.

![Dialógové okno Hromadné premenovanie: masky, hľadanie a nahradenie, voľby, počítadlo a zoznam starých a nových názvov](shots/multi-rename.svg)

Nový názov vzniká v troch krokoch.

**Masky.** *Maska názvu* vytvára názov a *Maska prípony* príponu. Text sa preberie tak, ako je, a zástupný znak
v hranatých zátvorkách sa nahradí:

| Zástupný znak | Čo zastupuje |
|---|---|
| `[N]` | Starý názov bez prípony |
| `[N3]` | Jeho tretí znak |
| `[N2-5]` | Jeho druhý až piaty znak |
| `[N2-]` | Od druhého znaku ďalej |
| `[N2,4]` | Štyri znaky od druhého |
| `[N-3-]` | Posledné tri znaky |
| `[E]` | Stará prípona, vyrezaná rovnakými spôsobmi |
| `[P]` | Názov adresára, v ktorom súbor je, vyrezaný rovnakými spôsobmi |
| `[C]` | Počítadlo podľa *Počítadlo*, *Krok* a *Číslice* |
| `[C10+5:3]` | Počítadlo, ktoré začína od 10, rastie po 5 a má tri číslice: 010, 015, 020 |
| `[Y]` `[M]` `[D]` `[h]` `[m]` `[s]` | Dátum a čas zmeny súboru |
| `[[]` `[]]` | Znak `[` a znak `]` |

Prázdna maska prípony nechá názov bez bodky.

**Hľadanie a nahradenie.** *Hľadať* a *Nahradiť čím* pracujú s celým názvom, ktorý vytvorili masky.

- *Regulárny výraz* vezme hľadaný text ako regulárny výraz; náhrada potom môže použiť `\1` pre skupinu.
- *Rozlišovať veľkosť* rozlišuje veľké a malé písmená.
- *Iba prvá zhoda* nahradí v každom názve jednu zhodu, nie všetky.

**Veľkosť písmen.** *Bez zmeny*, *malé*, *VEĽKÉ*, *Slová Veľkými* alebo *Iba prvé*.

*Upratať názvy* opraví názvy pred týmito tromi krokmi: bajty, ktoré nie sú UTF-8, sa prečítajú v *Kódová stránka*,
ktorú zvolíte, riadiace znaky sa zmenia na `_` a názvy v jednom adresári, ktoré sa líšia iba veľkosťou písmen, sa
očíslujú.

Súbor, ktorého názov vyjde rovnaký, sa nechá na pokoji. Názvy, ktoré si súbory vymieňajú, `a` na `b` a `b` na `a`,
sa premenujú správne.

### Názvy, ktoré treba upratať

*Súbor > Nástroje premenovania > Vybrať zlé názvy* označí každý súbor v paneli, ktorého názov by *Upratať názvy*
zmenilo: názov, ktorý nie je platné UTF-8, názov zapísaný v rozloženom tvare Unicode, názov s riadiacim znakom a
názvy, ktoré sa od iného líšia iba veľkými písmenami. `Alt+A` so zaškrtnutým *Upratať názvy* ich potom premenuje.

## Zmazanie

`F8` alebo `Del` pri prázdnom príkazovom riadku zmaže výber po opýtaní. `Shift+F8`, `Shift+Del` alebo *Súbor >
Odstrániť jeden súbor* zmaže súbor pod kurzorom bez ohľadu na to, čo je označené.

![Dialógové okno Odstrániť s otázkou, či zmazať súbor, a voľbou Rekurzívne zmazať](shots/erase.svg)

- *Rekurzívne zmazať* zmaže adresáre so všetkým, čo obsahujú, bez pýtania sa na každý z nich.
- *Presunúť do koša* sa zobrazí, keď sa používa [Kôš](drives.md#kôš). Bez zaškrtnutia sa súbory zmažú
  natrvalo.

Bez *Rekurzívne zmazať* sa program pýta na adresár, ktorý nie je prázdny, a na súbory, do ktorých nemôžete
zapisovať; na každú otázku možno odpovedať aj za všetky ostatné. Ktoré otázky sa kladú, určuje stránka
[Potvrdenia](settings.md#potvrdenia) v nastaveniach.

Dlhé mazanie možno odoslať do pozadia, rovnako ako kopírovanie.

## Vrátenie

`Ctrl+Z` alebo *Súbor > Vrátiť operáciu so súbormi* vezme späť poslednú operáciu so súbormi a ďalším stlačením
tú pred ňou, až päťdesiat operácií. Povie, čo chce urobiť, a najprv sa opýta.

| Operácia | Čo urobí vrátenie |
|---|---|
| Kopírovanie, `F5` alebo vloženie | Odstráni to, čo kopírovanie vytvorilo, ale iba súbory, ktoré sa odvtedy nezmenili: na disku do koša, inde natrvalo |
| Presun, `F6` alebo vystrihnutie a vloženie | Presunie súbory späť |
| Premenovanie, `F6`, `Alt+F6`, `Shift+F6` alebo `Alt+A` | Vráti staré názvy |
| Zmazanie do [koša](drives.md#kôš) | Obnoví súbory z koša |
| Nový adresár z `F7` | Odstráni ho, ak je ešte prázdny |

Súbor, ktorý kopírovanie alebo presun nahradili, je navždy preč a otázka povie, koľko ich bolo. Natrvalé zmazanie,
atribúty a odkazy sa vrátiť nedajú, rovnako ako kopírovanie alebo presun do archívu alebo z neho. Zoznam operácií
trvá, kým Navigator neskončí, a zdieľa ho každé okno správcu súborov. Kým je v príkazovom riadku text, `Ctrl+Z`
patrí príkazovému riadku.

## Atribúty súborov

`Alt+E` zmení atribúty výberu. Použije sa iba to, čo zmeníte, takže súbory, ktoré sa líšia v iných veciach, si
tieto rozdiely ponechajú. *Rekurzívne* použije zmenu aj na všetko vnútri adresárov.

![Dialógové okno Atribúty súborov na stránke Režim: bity oprávnení, osmičkový režim, používateľ, skupina a dátum](shots/file-attributes.svg)

- *Režim* obsahuje oprávnenia: mriežku čítania, zápisu a spustenia pre vlastníka, skupinu a ostatných, ktorá je
  rovnaká ako osmičkové číslo, ďalej vlastníka a skupinu a dátum a čas. V mriežke `R`, `W` a `X` zaškrtnú celý
  riadok.
- *ACL* uvádza položky zoznamu riadenia prístupu nad rámec režimu a umožňuje ich pridávať, upravovať a odstraňovať.
- *Xattrs* uvádza rozšírené atribúty.
- *Príznaky* obsahuje príznaky súborového systému, napríklad nemenný a len na pripájanie.

Políčko, ktoré ukazuje `?`, znamená, že sa súbory v tom líšia; nechajte ho tak, aby si každý súbor ponechal svoju
hodnotu.

### Položky ACL

*Pridať* a *Upraviť* na stránke *ACL* otvoria jednu položku. *Typ* určuje, či ide o používateľa alebo skupinu,
*Názov* vyberá ktorého a *Oprávnenia* sú *Čítanie*, *Zápis* a *Spustenie*. *Predvolená, dedia ju nové súbory* z nej
urobí predvolenú položku adresára: dedí ju všetko, čo sa v adresári vytvorí.

### Rozšírené atribúty

*Pridať* a *Upraviť* na stránke *Xattrs* otvoria jeden atribút, jeho *Názov* a jeho *Hodnotu*. Hodnota je text,
alebo `0x` a za ním hexadecimálne číslice, alebo `0s` a za ním base64. Úvodzovky okolo hodnoty ju ponechajú ako text.

## Odkazy

`Shift+F5` vytvorí odkazy na výber v adresári, ktorý určíte.

![Dialógové okno Vytvoriť odkaz: kam odkaz patrí, symbolický alebo pevný, a voľba Relatívny odkaz](shots/links.svg)

- *Symbolický odkaz* vytvorí malý súbor obsahujúci cestu k originálu. Môže ukazovať na adresár aj na iný disk.
- *Pevný odkaz* dá súboru druhý názov. Funguje iba pre súbory a iba v rámci rovnakého súborového systému.
- *Relatívny odkaz* zapíše cestu relatívne k odkazu, takže odkaz a originál možno presúvať spolu. Platí iba pre
  symbolické odkazy.

*Súbor > Odkazy* ponúka viac: úpravu cieľa odkazu, premenu odkazov na relatívne alebo absolútne, označenie pokazených
odkazov a zobrazenie každého názvu súboru s pevnými odkazmi.

### Zmena cieľa odkazov

*Súbor > Odkazy > Upraviť cieľ odkazu* zmení vybrané symbolické odkazy.

- Pri jednom vybranom odkaze riadok obsahuje jeho cieľ na úpravu. *Relatívny odkaz* zapíše nový cieľ relatívne
  k odkazu.
- Pri viacerých *Hľadať* a *Nahradiť čím* zmenia rovnakú časť každého cieľa, čo je to, čo potrebuje presunutý strom.

*Urobiť relatívnym* a *Urobiť absolútnym* prepíšu cieľ každého vybraného odkazu opačným spôsobom, pričom sa dostanú
k tomu istému súboru. *Vybrať pokazené odkazy* označí každý odkaz v paneli, ktorý nikam neukazuje: tie, ktoré sú vo
výpise označené `!`, keď nezobrazuje ikony.

### Každý názov súboru

Súbor s pevnými odkazmi má viac názvov, možno v rôznych adresároch. *Súbor > Odkazy > Zobraziť pevné odkazy* nájde
každý názov, ktorý súbor pod kurzorom má na svojom súborovom systéme, a vypíše ich v paneli, tak ako ich vypisuje
[Hľadanie súborov](panels.md#hľadanie-súboru); `Enter` na `..` sa vráti späť. Adresáre, ktoré nesmiete čítať, sa
vynechajú, takže sa môže nájsť menej názvov, než súbor má. Stĺpec *Odkazy* v podrobnom zobrazení ukazuje, koľko
názvov súbor má.

## Rozdelenie a spojenie

*Súbor > Rozdeliť/spojiť* pracuje so súborom pod kurzorom a názov súboru rozhoduje, ktorú z týchto dvoch vecí urobí.

### Rozdelenie

Každý bežný súbor sa rozdelí na časti s názvami `NAME.001`, `NAME.002` a tak ďalej, v adresári, ktorý určíte.

![Dialógové okno Rozdeliť súbor: kam idú časti, veľkosť časti a voľba súboru kontrolného súčtu](shots/split.svg)

- *Veľkosť časti* je veľkosť každej časti: počet bajtov, alebo číslo nasledované `K`, `M` alebo `G`, napríklad
  `100M` alebo `1.44M`.
- *Zapísať súbor kontrol. súčtu (.crc)* zapíše aj `NAME.crc`, ktorý obsahuje názov, veľkosť a kontrolný súčet
  súboru. S ním možno spojený súbor skontrolovať.

Súbor, ktorý nie je väčší ako jedna časť, sa nerozdelí. Tieto časti dokážu spojiť Total Commander, Double Commander
a 7-Zip.

### Spojenie

Na časti (`NAME.001`) alebo na `NAME.crc` sady príkaz poskladá súbor späť v adresári, ktorý určíte. Číta časti
postupne, kým jedna nechýba. So súborom `.crc` skontroluje aj výsledok; ak kontrolný súčet nesedí, súbor sa
ponechá a dostanete správu.

## Kódovanie a dekódovanie UU

Kódovanie UU zmení ľubovoľný súbor na čistý text, ktorý možno poslať tam, kde je povolený iba text.

### Kódovanie

`Ctrl+F7` zakóduje súbor pod kurzorom do `NAME.uue`. Veľký súbor sa zapíše po sekciách, každá do jedného súboru.

![Dialógové okno Kódovanie UU: súbor na zápis, predpony, úroveň kontroly, riadky na sekciu a konce riadkov](shots/uu-encode.svg)

- *Predpony* pridajú pred dáta riadky: dátum a čas súboru, použitú tabuľku znakov a štatistiku.
- *Úroveň kontroly* pridá kontrolné súčty, aby sa poškodenie dalo nájsť pri dekódovaní: žiadny, celého súboru,
  každej sekcie, každého riadka alebo 64-bitový.
- *Riadkov na sekciu* je počet riadkov dát v jednej sekcii.
- *Formát cieľa* určuje, ako riadky končia: ako v DOS alebo ako v UNIX.

### Dekódovanie

`Ctrl+F8` dekóduje súbor pod kurzorom do adresára, ktorý určíte. Jeden súbor môže obsahovať viac zakódovaných
súborov a ich sekcií v ľubovoľnom poradí.

- *Kontrolovať existujúce súbory* sa opýta pred nahradením súboru, ktorý tam už je.
- *Zobrazovať chybové hlásenia* ukáže každú chybu nájdenú v dátach.
- *Uložiť poškodené súbory* zapíše súbor aj vtedy, keď boli jeho dáta poškodené.

## Kontrolné súčty

Zoznam kontrolných súčtov obsahuje odtlačok každého súboru, aby sa súbory dali neskôr skontrolovať na poškodenie
alebo zmenu.

![Dialógové okno Vypočítať kontrolné súčty: päť algoritmov, jeden zoznam alebo zoznam pre každý súbor a názov zoznamu](shots/checksums.svg)

*Súbor > Kódovanie > Kontrolné súčty > Vypočítať* vypočíta odtlačky označených súborov a všetkého vnútri označeného
adresára.

- *Algoritmus* je *MD5*, *SHA-1*, *SHA-256*, *SHA-512* alebo *BLAKE2b*.
- *Jeden zoznam pre všetky súbory* zapíše jeden zoznam s názvom z riadka *Súbor zoznamu*. *Každý súbor vlastný
  zoznam* zapíše zoznam vedľa každého súboru.

*Overiť* prečíta označené zoznamy, alebo zoznam pod kurzorom, znova vypočíta odtlačky súborov, ktoré uvádzajú, a
oznámi, koľko sa zhodovalo. Súbory, ktoré sa nezhodovali alebo chýbajú, sú uvedené v *Problémy*.

Zoznamy sú tie, ktoré zapisujú a kontrolujú `md5sum`, `sha256sum` a im podobné, takže každá strana môže overiť
druhú. Algoritmus zoznamu sa pozná podľa jeho názvu, napríklad `.sha256sum`, `.sha256` alebo `SHA256SUMS`, a inak
podľa dĺžky odtlačkov.

## Šifrovanie

*Súbor > Kódovanie > Šifrovanie* šifruje a dešifruje súbory pomocou GnuPG (`gpg`) alebo `age`. Program, ktorý nie
je nainštalovaný, je zosivený.

![Dialógové okno Šifrovať súbory: program, heslová fráza alebo kľúče príjemcov a dve voľby](shots/encryption.svg)

*Šifrovať* pracuje s označenými súbormi a všetkým vnútri označeného adresára. Každý súbor sa zapíše vedľa seba ako
`NAME.gpg` alebo `NAME.age`.

- *Program* je *GnuPG (gpg)* alebo *age*.
- *Šifrovať pre* *Heslová fráza*, zadaná dvakrát, alebo *Kľúče príjemcov*. Príjemcovia sa oddeľujú medzerami:
  ID kľúčov alebo odtlačky pre gpg, kľúče alebo súbory kľúčov pre age. *Kľúče...* vyberie z kľúčov gpg.
- *ASCII armor* zapíše šifrované súbory ako text; gpg ich pomenuje `NAME.asc`.
- *Odstrániť originály* odstráni každý súbor po zapísaní jeho šifrovanej kópie.

*Dešifrovať* pracuje s označenými šifrovanými súbormi alebo so súborom pod kurzorom a zapíše každý späť vedľa seba
pod názvom bez koncovky. Heslová fráza sa pýta iba vtedy, keď ju súbor potrebuje, a raz pre všetky.

## Previesť text

*Súbor > Kódovanie > Previesť text* prepíše označené textové súbory, alebo súbor pod kurzorom, do iného kódovania
alebo s inými koncami riadkov. Každý súbor sa zmení na mieste.

![Dialógové okno Previesť textové súbory: kódovanie na zápis, ako čítať iné súbory a konce riadkov](shots/convert-text.svg)

- *Kódovanie* je kódovanie, v ktorom sa súbory zapíšu.
- *Čítať ne-UTF-8 ako* je kódovanie predpokladané pre súbor, ktorý nie je UTF-8 a nemá značku poradia bajtov.
  Ak nie je zvolené žiadne, taký súbor sa nechá na pokoji.
- *Konce riadkov*: *Ponechať každý riadok*, *LF (Unix)*, *CRLF (DOS, Windows)* alebo *CR (klasický Mac)*.
- *Zachovať časy súborov* dá každému prepísanému súboru čas, ktorý mal.

Súbor, ktorý vyzerá ako binárny, súbor, ktorého text zvolené kódovanie nedokáže zapísať, a veľmi veľký súbor sa
nechajú na pokoji a dostanete vysvetlenie. Súbor, ktorý by vyšiel nezmenený, sa nezapíše.

## Otvoriť pomocou

*Súbor > Otvoriť pomocou* otvorí súbor pod kurzorom v jednej z aplikácií pracovného prostredia, vybranej zo zoznamu
tých, ktoré zvládajú jeho typ, obvyklá je prvá.

- *Iné aplikácie* uvádza všetky ostatné nainštalované aplikácie.
- *Nastaviť predvolené* zvolí aplikáciu, v ktorej sa typ odteraz otvára, a nič neotvorí.
- *Príkaz...* sa opýta na vlastný príkazový riadok. `!.!` v ňom zastupuje súbor; bez neho sa názov súboru pridá na
  koniec. Príkaz sa spustí v konzole a každá prípona si pamätá históriu použitých príkazov.

Vyžaduje `gio` pracovného prostredia alebo nástroje KDE; pozrite si *Integrácia s prostredím* na stránke
[Komunikácia](settings.md#komunikácia) v nastaveniach. Súbor na serveri sa najprv stiahne. To, čo aplikácia
zmení, sa nepošle späť; to, čo zmení *Príkaz...*, sa pošle po skončení príkazu.

`Enter` na súbore, ktorý neberie žiadna položka v `extensions.ini`, ho tiež otvorí v aplikácii pracovného
prostredia, ak je na stránke [Panely súborov](settings.md#panely-súborov) zaškrtnuté *Posielať iné súbory prostrediu*.

## Tlač

`Ctrl+F9` alebo *Súbor > Tlačiť* vytlačí vybrané súbory po opýtaní. Idú na tlačiareň systému cez `lp`, alebo cez
`lpr`, ak `lp` nie je, ktoré tlačia na `$PRINTER` alebo na predvolenú tlačiareň. Adresáre sa vynechajú a každý súbor
stratí označenie, keď odíde na tlačiareň. Editor tlačí svoj text pomocou `F8`.
