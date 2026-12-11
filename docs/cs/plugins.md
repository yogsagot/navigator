# Zásuvné moduly

Zásuvný modul je kód, který napsal někdo jiný než autoři Navigatoru a který Navigator načte při spuštění. Zásuvný
modul může přidat příkazy, položky nabídek, okna, nastavení, sloupce panelů, spojení a formáty archivů, nebo odmítnout
operaci (zásuvný modul může například zabránit smazání určitých souborů). Zásuvné moduly nejsou součástí DOS
Navigatoru, který žádné neměl.

**Zásuvný modul běží s vašimi právy**: může číst a měnit vše, co můžete vy. Instalujte zásuvné moduly z katalogu,
jehož moduly někdo přečetl, nebo od lidí, kterým důvěřujete.

Každá změna zásuvných modulů se projeví při příštím spuštění Navigatoru. Navigator nikdy nenačítá ani neuvolňuje
zásuvný modul, zatímco běží.

## Kam zásuvné moduly přidávají do nabídek

Zásuvné moduly nabídky Navigatoru neprodlužují. Hra je v `≡ > Hry`, které nahradí položku *Hra*, jakmile je
nainstalován herní zásuvný modul, a vlastní hra Navigatoru je první. Co zásuvný modul přidá do jiné nabídky, je v
podnabídce *Zásuvné moduly* té nabídky (`Nástroje > Zásuvné moduly`, `Disk > Zásuvné moduly`), stejně jako to, co
přidá do nabídky pravého tlačítka, je v podnabídce *Zásuvné moduly* té nabídky. Každá se objeví, jen když do ní nějaký
zásuvný modul něco vložil.

Funkce, která byla součástí Navigatoru, než se stala jedním z [vlastních zásuvných modulů Navigatoru](#vlastní-zásuvné-moduly-navigatoru), si
ponechává své staré místo: *Soubor > Projekty*, *Soubor > Kódování > Šifrování*, *Editor > Nastavení > Rozdělený náhled*, *Editor > Jazykový server*, *Disk > Velikosti adresářů* a
položky *Nástroje > Spojení* a *Nástroje > Vzdálený shell*.

## Vlastní zásuvné moduly Navigatoru

I tyto zásuvné moduly píšou autoři Navigatoru, ale nejsou součástí balíčků Navigatoru: nainstalujte je z
[katalogu](#katalog) nebo příkazem `nav plugin install ID`. Po instalaci je jeho příručka uvedena pod *Zásuvné
moduly* na konci obsahu nápovědy.

| Zásuvný modul | Co přidává |
|---|---|
| `ftp`, `smb`, `s3`, `rclone` | Servery FTP a FTPS, sdílené složky Windows a Samba, Amazon S3 a kompatibilní úložiště a každé vzdálené úložiště, které rclone zná |
| `containers`, `k8s` | Kontejnery Docker a Podman, zařízení s Androidem přes adb, pody Kubernetes |
| `documents` | reStructuredText, PDF, EPUB, Word, OpenDocument a další zobrazené klávesou `F3` jako stránka |
| `encryption` | *Soubor > Kódování > Šifrování*, pomocí GnuPG nebo age |
| `dirsizes` | *Disk > Velikosti adresářů*: co zabírá místo pod adresářem |
| `preview` | *Editor > Nastavení > Rozdělený náhled*: Zobrazit text Markdown nebo HTML vykreslený vedle sebe |
| `lsp` | *Editor > Jazykový server*: Otevřít text na jazykovém serveru, který pro něj určuje lsp.ini |
| `api` | *Nástroje > Zásuvné moduly > Klient API*: požadavky HTTP odesílané a uchovávané tak jako v Bruno, s prostředími a historií; import z Postmanu, OpenAPI a cURL |
| `irc` | *Nástroje > Zásuvné moduly > Klient IRC*: IRC tak, jak jím mluví mIRC, karta pro každý kanál a soukromý rozhovor, se záznamy a přenosy souborů přes DCC |
| `projects` | *Soubor > Projekty*: strom složky vedle editoru, její soubory na kartách |
| `processes`, `services` | Seznam procesů a monitor systému; služby systému |
| `git`, `vcs` | Log, commity a větve gitu; stavová písmena pro git, Mercurial, Subversion a Jujutsu |

Ostatní uvádí katalog: zálohy, snímky, trezory, štítky, fotografie, hudba, nástroje pro PDF, hudební přehrávač, úlohy
cronu, webové sdílení, asistent a hry.

## Okno Zásuvné moduly

`Volby > Zásuvné moduly` uvádí každý zásuvný modul s jeho verzí a stavem:

| Stav | Co znamená |
|---|---|
| Běžící | Načtený a funkční |
| Vypnuto | Zakázaný; Navigator ho nenačítá |
| Selhalo | Při načítání nebo spouštění vyvolal chybu a byl vynechán. Řádky pod seznamem nejprve říkají proč; [`Proč`](#když-zásuvný-modul-selže) ukáže celou zprávu |
| Pro jiný Navigator | Byl napsán pro jinou verzi Navigatoru nebo jeho rozhraní pro zásuvné moduly a nenačítá se |
| Zapnut po restartu, Vypnut po restartu, Odstraněn po restartu, *verze* po restartu | Změna, která čeká na další spuštění Navigatoru |

Řádky pod seznamem se týkají zásuvného modulu pod kurzorem: proč selhal nebo je vynechán, pokud ano, pak jeho popis,
kategorie a štítky, a pak odkud pochází: nainstalovaný Navigatorem, nainstalovaný pomocí pip, nebo adresář v
`plugins/` vedle `navigator.ini`.

| Tlačítko | Co dělá |
|---|---|
| Povolit, Zakázat | Zapne nebo vypne zásuvný modul od příštího spuštění. Zapisuje se to do `navigator.ini`, pod `[plugins]` |
| Odstranit | Odstraní zásuvný modul, který nainstaloval Navigator, a zeptá se, zda odstranit i jeho nastavení, jeho tabulky v databázi a jeho soubory. Modul nainstalovaný pomocí pip se odstraňuje pomocí pip; modul v `plugins/` smazáním jeho adresáře |
| Instalovat | Nainstaluje zásuvný modul ze souboru nebo z adresy (viz níže) |
| Katalog | Otevře [katalog](#katalog) |
| Nastavení | Otevře stránku zásuvného modulu v `Volby > Nastavení`, u běžícího modulu, který ji má |
| Proč | U modulu, který selhal nebo je vynechán: [proč](#když-zásuvný-modul-selže), celé |
| Restartovat | Znovu spustí Navigator a ponechá okna na ploše, aby se změny projevily. Na neuložené texty a práci na pozadí se ptá stejně jako při ukončení |
| Zavřít | Zavře okno. Co tlačítka udělala, zůstává |

## Když zásuvný modul selže

`Proč` otevře okno s důvodem, proč zásuvný modul selhal, a pod ním zprávu, kterou Navigator zapsal do `errors.log`
(vedle své databáze), když modul vyvolal chybu při importu, registraci nebo spuštění: chybu a řádky kódu, ze kterých
pochází, poslední řádek je chyba sama. `Kopírovat` vloží důvod a zprávu do schránky, abyste je mohli poslat tomu, kdo
zásuvný modul udržuje. Modul vynechaný dřív, než běžel jakýkoli jeho kód (jeho `plugin.toml` nešlo přečíst, nebo je
pro jiný Navigator), žádnou zprávu nemá: důvod je vše, co existuje.

Časté důvody:

| Důvod | Co dělat |
|---|---|
| `loading: ModuleNotFoundError: No module named ...` | Zásuvný modul potřebuje knihovnu, která není nainstalována. Nainstalujte ho znovu z katalogu, který nainstaluje, co potřebuje, nebo nainstalujte knihovnu |
| `... is not an installed package` | Vstupní bod jmenuje balíček, který Python nenajde: zásuvný modul odstraněný pomocí pip, ale ne úplně. Nainstalujte ho znovu nebo ho odstraňte pomocí pip |
| `... has the id` | Dva zásuvné moduly mají stejné id; načte se ten nalezený jako první a druhý se vynechá |

## Katalog

`Katalog` přečte index zásuvných modulů, seznam modulů, které správci Navigatoru přečetli, a zobrazí je v mřížce tak
velké, jak obrazovka dovolí. Pište do `Hledat` (nebo prostě do mřížky), abyste ponechali moduly, které mají každé
napsané slovo ve svém názvu, popisu nebo štítcích. `Kategorie` ponechá moduly jednoho druhu: soubory a disky,
prohlížeče a dokumenty, vývoj, systém, multimédia, produktivita, AI, hry, nebo všechny. Každý řádek ukazuje:

| Sloupec | Co ukazuje |
|---|---|
| Stav | *Nainstalováno*, *Aktualizace* (vyšla novější verze než vaše), *Nedostupné* (žádná verze nevyhovuje tomuto Navigatoru, Pythonu nebo počítači), nebo nic: nenainstalováno |
| Zásuvný modul, Název | Id zásuvného modulu a jeho název |
| Kategorie | Jaký druh zásuvného modulu to je (na dost široké obrazovce; jinak se zobrazí pod mřížkou) |
| Nejnovější | Jeho nejnovější verze, která vyhovuje tomuto Navigatoru, Pythonu a počítači |
| Nainstalováno | Verze, kterou máte, pokud nějakou |
| Popis | Co dělá (na dost široké obrazovce; jinak se zobrazí pod mřížkou) |

Nainstalované moduly se kreslí zvýrazňovací barvou seznamu, aktualizace tučně a nedostupné bledě. Klepnutím na název
sloupce podle něj seřadíte, dalším klepnutím pořadí obrátíte. Řádek nad mřížkou počítá uvedené moduly, kolik jich je
nainstalováno a kolik má aktualizaci. Pod mřížkou je popis modulu pod kurzorem, jeho kategorie a štítky a co z něj je
nainstalováno.

Tlačítko vedle říká, co udělá: `Nainstalovat` nainstaluje nejnovější vhodnou verzi, `Aktualizovat` jí nahradí vaši
verzi, a když máte nejnovější, má nápis `Nainstalováno` (a nic nedělá). Dvojité klepnutí na řádek nebo Enter na něm
udělá totéž. Katalog zůstane otevřený a jeho řádek se změní na *Nainstalováno*, takže můžete pokračovat dalším
modulem. `Aktualizovat vše` nahoře aktualizuje každý modul, který má aktualizaci, jeden po druhém pod ukazatelem
průběhu; `Storno` zastaví, jakmile je instalovaný modul hotov, a modul, který selže, je uveden na konci, zatímco
ostatní se přesto aktualizují. Co je nainstalováno, běží od příštího spuštění Navigatoru: zavřením katalogu se vrátíte
do okna Zásuvné moduly, kde to zařídí `Restartovat`.

Každý zásuvný modul a každá knihovna, kterou potřebuje, se stáhne a ověří proti kontrolnímu součtu, který uvádí index;
soubor, který se liší, je odmítnut. Index je podepsaný a Navigator podpis ověřuje, je-li nainstalován `gpg`. Když
řádek dole v katalogu říká, že index není ověřen, Navigator ho nemohl ověřit a spoléhá se na zabezpečené spojení a
kontrolní součty.

## Instalace ze souboru

`Instalovat` se zeptá na wheel zásuvného modulu (soubor `.whl`), `.zip` jeho balíčku, nebo adresu `https://` jednoho
z nich. Zásuvný modul nainstalovaný tímto způsobem nikdo neprověřil, proto se Navigator před instalací zeptá.

## Z příkazové řádky

Příkaz `nav plugin` dělá totéž bez otevření Navigatoru:

```
nav plugin list                    každý zásuvný modul a jeho stav
nav plugin search WORDS            moduly z katalogu s těmito slovy (--category ID: jednoho druhu)
nav plugin install NAME            modul z katalogu (NAME==VERSION pro jednu verzi)
nav plugin install FILE.whl        modul ze souboru nebo z adresy https://, po dotazu
nav plugin update                  novější verze toho, co nainstaloval katalog
nav plugin disable NAME            a enable
nav plugin remove NAME             --purge odstraní i jeho nastavení, tabulky a soubory
nav plugin info NAME               co modul říká sám o sobě a kde je
```

`nav --no-plugins` spustí Navigator bez jakéhokoli zásuvného modulu, což pomůže, když zásuvný modul brání Navigatoru
v práci.

## Kde jsou zásuvné moduly uloženy

Navigator ukládá zásuvné moduly, které instaluje, do `~/.local/share/navigator/plugins/` (pod `$XDG_DATA_HOME`, je-li
nastavena) a vlastní soubory zásuvného modulu do `~/.local/share/navigator/plugin-data/`. Navigator nenačte žádný
zásuvný modul z adresáře, který může měnit jiný uživatel. Stránky nápovědy zásuvného modulu jsou uvedeny na stránce
obsahu této nápovědy pod *Zásuvné moduly*.
