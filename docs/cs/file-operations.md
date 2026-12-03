# Operace se soubory

Kopírování, přesouvání, odkazy, dělení a kódování pracují s výběrem: s označenými soubory aktivního panelu, nebo se
souborem pod kurzorem, když není nic označeno. Většina z nich nabídne jako místo pro výsledek adresář druhého panelu.

## Kopírování a přesun

`F5` kopíruje výběr a `F6` jej přejmenuje nebo přesune. Obě otevřou stejné dialogové okno: řádek s cílem, režimy
kopírování a čtyři volby.

![Dialogové okno Kopírovat: kam kopírovat, co udělat se soubory, které už v cíli jsou, a čtyři volby](shots/copy.svg)

### Kam

O tom, co se stane, rozhoduje to, co napíšete na řádek:

| Napíšete | Co to znamená |
|---|---|
| Existující adresář, nebo název končící na `/` | Soubory se přesunou či zkopírují do tohoto adresáře |
| Název se znakem `*` nebo `?` | Každý soubor se v cíli přejmenuje podle této masky |
| Jakýkoli jiný název, když je vybrán jeden soubor | Nový název souboru |
| Jakýkoli jiný název, když je vybráno více souborů | Adresář, který se vytvoří a do kterého se kopíruje |

Maska se uplatní zvlášť na název a zvlášť na příponu: `*.bak` dá každému souboru příponu `bak`. Maska bez tečky
pokrývá celý název, takže `*` ponechá každý název tak, jak je.

`F10` nebo tlačítko *Strom* vybere adresář ze stromu. `Down` na řádku otevře historii míst, kam jste dříve
kopírovali.

### Co udělat se soubory, které už v cíli jsou

| Režim | Co dělá |
|---|---|
| *Přepsat všechny existující soubory* | Nahradí je bez ptaní |
| *Připojit ke všem existujícím souborům* | Připojí každý soubor na konec toho, který už v cíli je |
| *Dotázat se na přepsání* | Zeptá se na každý z nich. Odpověď lze nechat platit pro všechny zbývající |
| *Přeskočit všechny existující soubory* | Ponechá je beze změny a zkopíruje ostatní |
| *Obnovit starší soubory* | Nahradí soubor jen tehdy, když je kopírovaný soubor novější |

Když se ptá, tlačítko *Přejmenuj* vám místo toho dovolí dát kopii jiný název.

### Volby

- *Kontrolovat volné místo* zastaví operaci před kopírováním, když je v cíli málo místa.
- *Zachovat atributy* ponechá kopiím oprávnění, vlastníka a časy. Co se zachovat nepodařilo, je ohlášeno; samotné
  kopírování přesto uspěje.
- *Následovat odkazy* kopíruje to, na co odkaz ukazuje, ne odkaz samotný.
- *Smazat zdrojové* po zkopírování odstraní originály, čímž se z kopírování stane přesun.

Režim i volby si Navigator pamatuje, dokud jej neukončíte.

### Během operace

Okno průběhu ukazuje rychlost a zbývající čas. Tlačítko *Na pozadí* pošle kopírování pryč, abyste mohli dál
pracovat: na liště nabídek se objeví procenta a kliknutím na ně se okno vrátí. Pokud má kopírování během běhu na
pozadí otázku, procenta ukážou `?` a čekají na vás. Tlačítko *Zastavit* se před zrušením kopírování zeptá.

Zkopírované soubory ztratí označení; přeskočené soubory si je ponechají.

`Ctrl+Z` kopírování vezme zpět; viz [Zpět](#zpět).

## Vytvoření adresáře

`F7` vytvoří adresář v aktivním panelu. Napište cestu jako `a/b/c`, aby se vytvořily všechny adresáře na cestě,
nebo několik názvů oddělených znakem `;`, aby se jich vytvořilo několik.

![Dialogové okno Vytvořit adresář s řádkem pro název](shots/make-directory.svg)

## Rychlé přejmenování

`Shift+F6` nebo *Soubor > Nástroje přejmenování > Rychlé přejmenování* se v malém dialogovém okně zeptá na nový
název souboru pod kurzorem. Přejmenuje jeden soubor na místě; k přesunu souboru nebo k přejmenování více souborů
podle masky použijte `F6`.

## Hromadné přejmenování

`Alt+A` nebo *Soubor > Nástroje přejmenování > Hromadné přejmenování* přejmenuje označené soubory podle jednoho
vzoru. Seznam v dolní polovině ukazuje každý nový název dříve, než se cokoli provede, a řádek pod ním říká, co je
špatně, když název nelze použít: prázdný název, název obsahující `/`, dva soubory se stejným novým názvem nebo
název, který je už obsazen.

![Dialogové okno Hromadné přejmenování: masky, hledání a nahrazení, volby, počítadlo a seznam starých a nových názvů](shots/multi-rename.svg)

Nový název vzniká ve třech krocích.

**Masky.** *Maska názvu* sestaví název a *Maska přípony* příponu. Text se převezme tak, jak je, a zástupný symbol
v hranatých závorkách se nahradí:

| Zástupný symbol | Znamená |
|---|---|
| `[N]` | Starý název bez přípony |
| `[N3]` | Jeho třetí znak |
| `[N2-5]` | Jeho druhý až pátý znak |
| `[N2-]` | Od druhého znaku dál |
| `[N2,4]` | Čtyři znaky od druhého |
| `[N-3-]` | Poslední tři znaky |
| `[E]` | Stará přípona, zkrácená stejnými způsoby |
| `[P]` | Název adresáře, ve kterém soubor je, zkrácený stejnými způsoby |
| `[C]` | Počítadlo podle polí *Počítadlo*, *Krok* a *Číslic* |
| `[C10+5:3]` | Počítadlo, které začíná na 10, roste po 5 a má tři číslice: 010, 015, 020 |
| `[Y]` `[M]` `[D]` `[h]` `[m]` `[s]` | Datum a čas poslední změny souboru |
| `[[]` `[]]` | Znak `[` a znak `]` |

Prázdná maska přípony ponechá název bez tečky.

**Hledání a nahrazení.** Pole *Hledat* a *Nahradit za* pracují s celým názvem, který vytvořily masky.

- *Regulární výraz* bere hledaný text jako regulární výraz; náhrada pak může pro skupinu použít `\1`.
- *Rozlišovat velikost* rozlišuje velká a malá písmena.
- *Jen první shoda* nahradí v každém názvu jednu shodu, ne všechny.

**Velikost písmen.** *Bez změny*, *malá*, *VELKÁ*, *Každé Slovo* nebo *První velké*.

*Uklidit názvy* opraví názvy ještě před třemi kroky: bajty, které nejsou UTF-8, se přečtou v kódové stránce zvolené
v poli *Kódová stránka*, řídicí znaky se změní na `_` a názvy v jednom adresáři, které se liší jen
velikostí písmen, se očíslují.

Soubor, jehož název vyjde stejný, zůstane beze změny. Názvy, které se mezi soubory prohazují, `a` na `b` a `b` na
`a`, se přejmenují správně.

### Názvy, které je třeba uklidit

*Soubor > Nástroje přejmenování > Označit vadné názvy* označí v panelu každý soubor, jehož název by volba *Uklidit
názvy* změnila: název, který není platné UTF-8, název zapsaný v rozložené formě Unicode, název s řídicím znakem a
názvy, které se od jiného liší jen velikostí písmen. `Alt+A` se zaškrtnutou volbou *Uklidit názvy* je pak
přejmenuje.

## Mazání

`F8` nebo `Del` při prázdném příkazovém řádku smaže výběr po dotazu. `Shift+F8`, `Shift+Del` nebo *Soubor >
Odstranit jeden soubor* smaže soubor pod kurzorem bez ohledu na to, co je označeno.

![Dialogové okno Odstranit s dotazem, zda smazat soubor, a s volbou Odstranit rekurzivně](shots/erase.svg)

- *Odstranit rekurzivně* maže adresáře se vším, co obsahují, aniž by se ptalo na každý z nich.
- *Přesunout do Koše* se zobrazí, když se používá [Koš](drives.md#koš). Bez zaškrtnutí se soubory smažou
  natrvalo.

Bez volby *Odstranit rekurzivně* se Navigator zeptá na adresář, který není prázdný, a na soubory, do kterých
nemůžete zapisovat; každou otázku lze zodpovědět pro všechny zbývající. Které otázky se vůbec kladou, se nastavuje
na stránce [Potvrzení](settings.md#potvrzení) v nastavení.

Dlouhé mazání lze stejně jako kopírování poslat na pozadí.

## Zpět

`Ctrl+Z` nebo *Soubor > Vrátit operaci se soubory* vezme zpět poslední operaci se soubory a další stisk tu před
ní, až padesát operací. Nejprve řekne, co se chystá udělat, a zeptá se.

| Operace | Co udělá Zpět |
|---|---|
| Kopírování, `F5` nebo vložení | Odstraní, co kopírování vytvořilo, ale jen soubory, které se od té doby nezměnily: na disku do Koše, jinde natrvalo |
| Přesun, `F6` nebo vyjmutí a vložení | Přesune soubory zpět |
| Přejmenování, `F6`, `Alt+F6`, `Shift+F6` nebo `Alt+A` | Vrátí staré názvy |
| Mazání do [Koše](drives.md#koš) | Obnoví soubory z Koše |
| Nový adresář z `F7` | Odstraní jej, pokud je stále prázdný |

Soubor, který kopírování nebo přesun nahradily, je pryč natrvalo a otázka říká, kolik takových bylo. Trvalé
smazání, atributy a odkazy vzít zpět nelze, stejně jako kopírování či přesun do archivu nebo z něj. Seznam operací
trvá do ukončení Navigatoru a sdílejí jej všechna okna správce souborů. Dokud je v příkazovém řádku text, `Ctrl+Z`
patří příkazovému řádku.

## Atributy souborů

`Alt+E` mění atributy výběru. Uplatní se jen to, co změníte, takže soubory, které se liší v jiném ohledu, si své
rozdíly ponechají. *Rekurzivně* uplatní změnu i na vše uvnitř adresářů.

![Dialogové okno Atributy souboru na stránce Režim: bity oprávnění, osmičkový režim, uživatel, skupina a datum](shots/file-attributes.svg)

- *Režim* obsahuje oprávnění: mřížku čtení, zápisu a spuštění pro vlastníka, skupinu a ostatní, totéž jako
  osmičkové číslo, vlastníka a skupinu a datum a čas. V mřížce `R`, `W` a `X` zaškrtnou celý řádek.
- *ACL* vypisuje položky řízení přístupu nad rámec režimu a přidává, upravuje a odstraňuje je.
- *Xattrs* vypisuje rozšířené atributy.
- *Příznaky* obsahují příznaky souborového systému, například neměnný a jen pro připojování.

Pole, které ukazuje `?`, znamená, že se v něm soubory liší; ponechte jej beze změny, aby každý soubor zůstal, jaký
je.

### Položky ACL

Tlačítka *Přidat* a *Editovat* na stránce *ACL* otevřou jednu položku. *Typ* říká, zda jmenuje uživatele, nebo
skupinu, *Název* vybere kterého či kterou a *Oprávnění* jsou *Čtení*, *Zápis* a *Spuštění*. *Výchozí, dědí nové
soubory* z ní udělá výchozí položku adresáře: zdědí ji to, co se v adresáři vytvoří.

### Rozšířené atributy

Tlačítka *Přidat* a *Editovat* na stránce *Xattrs* otevřou jeden atribut: pole *Název* a
*Hodnota*. Hodnota je text, nebo `0x` následované šestnáctkovými číslicemi, nebo `0s` následované kódováním
base64. Uvozovky kolem hodnoty ji ponechají textem.

## Odkazy

`Shift+F5` vytvoří odkazy na výběr v adresáři, který zadáte.

![Dialogové okno Vytvořit odkaz: kam odkaz přijde, symbolický nebo pevný, a volba Relativní odkaz](shots/links.svg)

- *Symbolický odkaz* vytvoří malý soubor obsahující cestu k originálu. Může ukazovat na adresář i na jiný disk.
- *Pevný odkaz* dá souboru druhý název. Funguje jen pro soubory a jen na stejném souborovém systému.
- *Relativní odkaz* zapíše cestu relativně k odkazu, takže odkaz a originál lze přesunout spolu. Platí jen pro
  symbolické odkazy.

*Soubor > Odkazy* nabízí víc: úpravu cíle odkazu, převod odkazů na relativní či absolutní, označení nefunkčních
odkazů a zobrazení všech názvů, které má soubor s pevnými odkazy.

### Změna cíle odkazů

*Soubor > Odkazy > Upravit cíl odkazu* změní vybrané symbolické odkazy.

- Je-li vybrán jeden odkaz, řádek obsahuje jeho cíl k úpravě. *Relativní odkaz* zapíše nový cíl relativně
  k odkazu.
- Je-li jich vybráno více, pole *Hledat* a *Nahradit za* změní stejnou část každého cíle, což je to, co potřebuje
  strom, který se přesunul.

*Na relativní* a *Na absolutní* přepíšou cíl každého vybraného odkazu opačným způsobem, aby vedl ke stejnému
souboru. *Označit nefunkční odkazy* označí v panelu každý odkaz, který nikam nevede: ty, které jsou ve výpisu
bez ikon označeny `!`.

### Všechny názvy souboru

Soubor s pevnými odkazy má několik názvů, třeba v různých adresářích. *Soubor > Odkazy > Zobrazit pevné odkazy*
najde všechny názvy, které má soubor pod kurzorem na svém souborovém systému, a vypíše je v panelu tak, jak
[Hledat soubor](panels.md#hledání-souborů) vypisuje nalezené; `Enter` na `..` se vrátí. Adresáře, které nesmíte číst,
se přeskočí, takže se může najít méně názvů, než soubor má. Sloupec *Odkazy* podrobného zobrazení ukazuje, kolik
názvů soubor má.

## Rozdělení a spojení

*Soubor > Rozdělit/spojit* pracuje se souborem pod kurzorem a o tom, kterou z obou činností provede, rozhoduje
název souboru.

### Rozdělení

Každý obyčejný soubor se rozdělí na díly pojmenované `NAME.001`, `NAME.002` atd. v adresáři, který zadáte.

![Dialogové okno Rozdělit soubor: kam díly přijdou, velikost dílu a volba souboru kontrolního součtu](shots/split.svg)

- *Velikost dílu* je velikost každého dílu: počet bajtů, nebo číslo následované `K`, `M` nebo `G`, například
  `100M` nebo `1.44M`.
- *Zapsat soubor kontrolního součtu (.crc)* zapíše také `NAME.crc`, který obsahuje název, velikost a kontrolní
  součet souboru. Díky němu lze spojený soubor zkontrolovat.

Soubor, který není větší než jeden díl, se nerozdělí. Tyto díly umí spojit Total Commander, Double Commander
a 7-Zip.

### Spojení

Na dílu (`NAME.001`) nebo na souboru `NAME.crc` sady příkaz složí soubor zpět v adresáři, který zadáte. Čte díly
popořadě, dokud nenarazí na chybějící. Se souborem `.crc` zkontroluje i výsledek; pokud kontrolní součet nesouhlasí,
soubor se ponechá a dozvíte se to.

## UU kódování a dekódování

Kódování UU převede jakýkoli soubor na prostý text, který lze poslat tam, kde je povolen jen text.

### Kódování

`Ctrl+F7` zakóduje soubor pod kurzorem do `NAME.uue`. Velký soubor se zapíše po sekcích, každá do jednoho souboru.

![Dialogové okno UU kódování: soubor k zápisu, předpony, úroveň kontrolního součtu, řádky na sekci a konce řádků](shots/uu-encode.svg)

- *Předpony* přidají před data řádky: datum a čas souboru, použitou znakovou tabulku a statistiku.
- *Úroveň kontr. součtu* přidá kontrolní součty, aby se při dekódování dalo najít poškození: žádné, celého
  souboru, každé sekce, každého řádku, nebo ten 64bitový.
- *Řádků na sekci* je počet řádků dat v jedné sekci.
- *Formát souboru* volí, jak končí řádky: jako v DOS, nebo jako v UNIX.

### Dekódování

`Ctrl+F8` dekóduje soubor pod kurzorem do adresáře, který zadáte. Jeden soubor může obsahovat několik
zakódovaných souborů a jejich sekce v libovolném pořadí.

- *Kontrolovat existující soubory* se zeptá před nahrazením souboru, který už existuje.
- *Zobrazovat chybová hlášení* ukáže každou chybu nalezenou v datech.
- *Uložit poškozené soubory* zapíše soubor, i když byla jeho data poškozena.

## Kontrolní součty

Seznam kontrolních součtů obsahuje otisk každého souboru, aby bylo možné soubory později zkontrolovat, zda nejsou
poškozené nebo změněné.

![Dialogové okno Výpočet kontrolních součtů: pět algoritmů, jeden seznam nebo seznam pro každý soubor a název seznamu](shots/checksums.svg)

*Soubor > Kódování > Kontrolní součty > Vypočítat* spočítá haše označených souborů a všeho uvnitř označeného
adresáře.

- *Algoritmus* je *MD5*, *SHA-1*, *SHA-256*, *SHA-512* nebo *BLAKE2b*.
- *Jeden seznam všech souborů* zapíše jeden seznam pojmenovaný na řádku *Soubor seznamu*. *Každý soubor vlastní
  seznam* zapíše seznam vedle každého souboru.

*Ověřit* přečte označené seznamy, nebo seznam pod kurzorem, znovu spočítá haše souborů, které jmenují, a ohlásí,
kolik jich souhlasilo. Soubory, které nesouhlasily nebo chybějí, jsou vypsány pod nadpisem *Problémy*.

Seznamy jsou stejné, jaké zapisují a kontrolují `md5sum`, `sha256sum` a jejich příbuzní, takže každá strana umí
ověřit seznamy té druhé. Algoritmus seznamu se pozná podle jeho názvu, například `.sha256sum`, `.sha256` nebo
`SHA256SUMS`, a jinak podle délky jeho otisků.

## Šifrování

*Soubor > Kódování > Šifrování* šifruje a dešifruje soubory pomocí GnuPG (`gpg`) nebo `age`. Program, který není
nainstalován, je zašedlý.

![Dialogové okno Šifrovat soubory: program, heslo nebo klíče adresátů a dvě volby](shots/encryption.svg)

*Zašifrovat* pracuje s označenými soubory a se vším uvnitř označeného adresáře. Každý soubor se zapíše vedle sebe
jako `NAME.gpg` nebo `NAME.age`.

- *Program* je *GnuPG (gpg)* nebo *age*.
- *Šifrovat pro*: *Heslo*, zadané dvakrát, nebo *Klíče adresátů*. Adresáti se oddělují mezerami: ID klíčů nebo
  otisky pro gpg, klíče nebo soubory s klíči pro age. Tlačítko *Klíče* vybírá z klíčů gpg.
- *ASCII obal* zapíše zašifrované soubory jako text; gpg je pojmenuje `NAME.asc`.
- *Odstranit zdrojové* odstraní každý soubor, jakmile je zapsána jeho zašifrovaná kopie.

*Dešifrovat* pracuje s označenými zašifrovanými soubory, nebo se souborem pod kurzorem, a každý zapíše zpět vedle
sebe pod jeho názvem bez koncovky. Na heslo se ptá, jen když je soubor potřebuje, a jednou pro všechny.

## Převod textu

*Soubor > Kódování > Převést text* přepíše označené textové soubory, nebo soubor pod kurzorem, v jiném kódování
nebo s jinými konci řádků. Každý soubor se změní na místě.

![Dialogové okno Převod textových souborů: kódování k zápisu, jak číst ostatní soubory a konce řádků](shots/convert-text.svg)

- *Kódování* je kódování, ve kterém se soubory zapíšou.
- *Číst ne-UTF-8 jako* je kódování předpokládané pro soubor, který není v UTF-8 a nemá znak pořadí bajtů. Když
  není žádné zvoleno, takový soubor zůstane beze změny.
- *Konce řádků*: *Ponechat původní*, *LF (Unix)*, *CRLF (DOS, Windows)* nebo *CR (klasický Mac)*.
- *Zachovat časy souborů* dá každému přepsanému souboru čas, který měl.

Soubor, který vypadá jako binární, soubor, jehož text zvolené kódování neumí zapsat, a velmi velký soubor zůstanou
beze změny a dozvíte se proč. Soubor, který by vyšel nezměněný, se nezapisuje.

## Otevřít pomocí

*Soubor > Otevřít pomocí* otevře soubor pod kurzorem v některé z aplikací pracovní plochy, vybrané ze seznamu těch,
které jeho typ zpracují, s obvyklou aplikací na prvním místě.

- *Jiné aplikace* vypíše všechny ostatní nainstalované aplikace.
- *Nastavit výchozí* zvolí aplikaci, ve které se tento typ bude odteď otevírat, a nic neotevře.
- *Příkaz* se zeptá na vlastní příkazový řádek. `!.!` v něm zastupuje soubor; bez něj se název souboru přidá na
  konec. Příkaz běží v konzoli a každá přípona si pamatuje historii použitých příkazů.

Potřebuje `gio` pracovní plochy nebo nástroje KDE; viz volbu *Integrace s desktopem* na stránce
[Komunikace](settings.md#komunikace) v nastavení. Soubor na serveru se nejprve stáhne. Co změní aplikace, se
zpět neodešle; co změní *Příkaz*, ano, jakmile příkaz skončí.

`Enter` na souboru, který nepřebírá žádná položka v `extensions.ini`, jej také otevře v aplikaci pracovní plochy,
pokud je na stránce [Souborové panely](settings.md#souborové-panely) zaškrtnuta volba *Předat ostatní soubory desktopu*.

## Tisk

`Ctrl+F9` nebo *Soubor > Tisk* po dotazu vytiskne vybrané soubory. Jdou na systémovou tiskárnu přes `lp`, nebo
`lpr`, kde `lp` není, a ty tisknou na `$PRINTER` nebo na výchozí tiskárnu. Adresáře se přeskočí a každý soubor
ztratí označení, jakmile byl odeslán na tiskárnu. Editor tiskne svůj text pomocí `F8`.
