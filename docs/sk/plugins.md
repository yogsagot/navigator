# Zásuvné moduly

Zásuvný modul je kód, ktorý napísal niekto iný ako autori Navigatora a ktorý Navigator načíta pri spustení. Zásuvný
modul môže pridať príkazy, položky ponúk, okná, nastavenia, stĺpce panelov, pripojenia a formáty archívov, alebo
odmietnuť operáciu (zásuvný modul môže napríklad zabrániť zmazaniu určitých súborov). Zásuvné moduly nie sú súčasťou
DOS Navigatora, ktorý žiadne nemal.

**Zásuvný modul beží s vašimi právami**: môže čítať a meniť všetko, čo môžete vy. Inštalujte zásuvné moduly z
katalógu, ktorého moduly niekto prečítal, alebo od ľudí, ktorým dôverujete.

Každá zmena zásuvných modulov sa prejaví pri ďalšom spustení Navigatora. Navigator nikdy nenačíta ani neuvoľní
zásuvný modul, kým beží.

## Kam zásuvné moduly pridávajú do ponúk

Zásuvné moduly ponuky Navigatora nepredlžujú. Hra je v `≡ > Hry`, ktoré nahradí položku *Hra*, len čo je
nainštalovaný herný zásuvný modul, pričom vlastná hra Navigatora je prvá. Čo zásuvný modul pridá do inej ponuky, je v
podponuke *Zásuvné moduly* tej ponuky (`Nástroje > Zásuvné moduly`, `Disk > Zásuvné moduly`), rovnako ako to, čo pridá
do ponuky pravého tlačidla, je v podponuke *Zásuvné moduly* tej ponuky. Každá sa objaví, len keď do nej nejaký
zásuvný modul niečo vložil.

Funkcia, ktorá bola súčasťou Navigatora, kým sa nestala jedným z [vlastných zásuvných modulov Navigatora](#vlastné-zásuvné-moduly-navigatora), si
zachováva svoje staré miesto: *Súbor > Projekty*, *Súbor > Kódovanie > Šifrovanie*, *Editor > Možnosti > Náhľad vedľa*, *Editor > Jazykový server*, *Disk > Veľkosti adresárov* a
položky *Nástroje > Pripojenie* a *Nástroje > Vzdialený shell*.

## Vlastné zásuvné moduly Navigatora

Aj tieto zásuvné moduly píšu autori Navigatora, ale nie sú súčasťou balíkov Navigatora: nainštalujte ich z
[katalógu](#katalóg) alebo príkazom `nav plugin install ID`. Po inštalácii je jeho príručka uvedená pod *Zásuvné
moduly* na konci obsahu Pomocníka.

| Zásuvný modul | Čo pridáva |
|---|---|
| `ftp`, `smb`, `s3`, `rclone` | Servery FTP a FTPS, zdieľané priečinky Windows a Samba, Amazon S3 a kompatibilné úložiská a každé vzdialené úložisko, ktoré pozná rclone |
| `containers`, `k8s` | Kontajnery Docker a Podman, zariadenia s Androidom cez adb, pody Kubernetes |
| `documents` | reStructuredText, PDF, EPUB, Word, OpenDocument a ďalšie zobrazené klávesom `F3` ako stránka |
| `encryption` | *Súbor > Kódovanie > Šifrovanie*, pomocou GnuPG alebo age |
| `dirsizes` | *Disk > Veľkosti adresárov*: čo zaberá miesto pod adresárom |
| `preview` | *Editor > Možnosti > Náhľad vedľa*: Zobraziť text Markdown alebo HTML vykreslený vedľa neho |
| `lsp` | *Editor > Jazykový server*: Otvoriť text na jazykovom serveri, ktorý preň určuje lsp.ini |
| `api` | *Nástroje > Zásuvné moduly > Klient API*: požiadavky HTTP odosielané a uchovávané tak ako v Bruno, s prostrediami a históriou; import z Postmanu, OpenAPI a cURL |
| `irc` | *Nástroje > Zásuvné moduly > Klient IRC*: IRC tak, ako ním hovorí mIRC, karta pre každý kanál a súkromný rozhovor, so záznamami a prenosmi súborov cez DCC |
| `projects` | *Súbor > Projekty*: strom priečinka vedľa editora, jeho súbory na kartách |
| `processes`, `services` | Zoznam procesov a monitor systému; služby systému |
| `git`, `vcs` | Log, commity a vetvy gitu; stavové písmená pre git, Mercurial, Subversion a Jujutsu |

Ostatné uvádza katalóg: zálohy, snímky, trezory, štítky, fotografie, hudba, nástroje na PDF, hudobný prehrávač, úlohy
cronu, webové zdieľanie, asistent a hry.

## Okno Zásuvné moduly

`Možnosti > Zásuvné moduly` uvádza každý zásuvný modul s jeho verziou a stavom:

| Stav | Čo znamená |
|---|---|
| Beží | Načítaný a funkčný |
| Vyp. | Zakázaný; Navigator ho nenačítava |
| Zlyhalo | Pri načítaní alebo spúšťaní vyvolal chybu a bol vynechaný. Riadky pod zoznamom najprv hovoria prečo; [`Prečo`](#keď-zásuvný-modul-zlyhá) ukáže celú správu |
| Pre iný Navigator | Bol napísaný pre inú verziu Navigatora alebo jeho rozhrania pre zásuvné moduly a nenačíta sa |
| Zapnutý po reštarte, Vypnutý po reštarte, Odstránený po reštarte, *verzia* po reštarte | Zmena, ktorá čaká na ďalšie spustenie Navigatora |

Riadky pod zoznamom sa týkajú zásuvného modulu pod kurzorom: prečo zlyhal alebo je vynechaný, ak áno, potom jeho
popis, kategória a štítky, a potom odkiaľ pochádza: nainštalovaný Navigatorom, nainštalovaný pomocou pip, alebo
adresár v `plugins/` vedľa `navigator.ini`.

| Tlačidlo | Čo robí |
|---|---|
| Povoliť, Zakázať | Zapne alebo vypne zásuvný modul od ďalšieho spustenia. Zapisuje sa to do `navigator.ini`, pod `[plugins]` |
| Odstrániť | Odstráni zásuvný modul, ktorý nainštaloval Navigator, a opýta sa, či odstrániť aj jeho nastavenia, jeho tabuľky v databáze a jeho súbory. Modul nainštalovaný pomocou pip sa odstraňuje pomocou pip; modul v `plugins/` zmazaním jeho adresára |
| Inštalovať | Nainštaluje zásuvný modul zo súboru alebo z adresy (pozri nižšie) |
| Katalóg | Otvorí [katalóg](#katalóg) |
| Nastaviť | Otvorí stránku zásuvného modulu v `Možnosti > Nastavenia`, pri bežiacom module, ktorý ju má |
| Prečo | Pri module, ktorý zlyhal alebo je vynechaný: [prečo](#keď-zásuvný-modul-zlyhá), celé |
| Reštartovať | Znova spustí Navigator a ponechá okná na pracovnej ploche, aby sa zmeny prejavili. Na neuložené texty a prácu na pozadí sa pýta rovnako ako pri ukončení |
| Zavrieť | Zavrie okno. Čo tlačidlá urobili, zostáva |

## Keď zásuvný modul zlyhá

`Prečo` otvorí okno s dôvodom, prečo zásuvný modul zlyhal, a pod ním správu, ktorú Navigator zapísal do `errors.log`
(vedľa svojej databázy), keď modul vyvolal chybu pri importe, registrácii alebo spustení: chybu a riadky kódu, z
ktorých pochádza, posledný riadok je chyba samotná. `Kopírovať` vloží dôvod a správu do schránky, aby ste ich mohli
poslať tomu, kto zásuvný modul udržiava. Modul vynechaný skôr, ako bežal akýkoľvek jeho kód (jeho `plugin.toml` sa
nedalo prečítať, alebo je pre iný Navigator), nemá žiadnu správu: dôvod je všetko, čo existuje.

Časté dôvody:

| Dôvod | Čo robiť |
|---|---|
| `loading: ModuleNotFoundError: No module named ...` | Zásuvný modul potrebuje knižnicu, ktorá nie je nainštalovaná. Nainštalujte ho znova z katalógu, ktorý nainštaluje, čo potrebuje, alebo nainštalujte knižnicu |
| `... is not an installed package` | Vstupný bod menuje balík, ktorý Python nenájde: zásuvný modul odstránený pomocou pip, ale nie úplne. Nainštalujte ho znova alebo ho odstráňte pomocou pip |
| `... has the id` | Dva zásuvné moduly majú rovnaké id; načíta sa ten nájdený ako prvý a druhý sa vynechá |

## Katalóg

`Katalóg` prečíta index zásuvných modulov, zoznam modulov, ktoré správcovia Navigatora prečítali, a zobrazí ich v
mriežke takej veľkej, ako obrazovka dovolí. Píšte do `Hľadať` (alebo jednoducho do mriežky), aby ste ponechali moduly,
ktoré majú každé napísané slovo vo svojom názve, popise alebo štítkoch. `Kategória` ponechá moduly jedného druhu:
súbory a disky, prehliadače a dokumenty, vývoj, systém, multimédiá, produktivita, AI, hry, alebo všetky. Každý riadok
ukazuje:

| Stĺpec | Čo ukazuje |
|---|---|
| Stav | *Nainštalované*, *Aktualizácia* (vyšla novšia verzia než vaša), *Nedostupné* (žiadna verzia nevyhovuje tomuto Navigatoru, Pythonu alebo počítaču), alebo nič: nenainštalované |
| Doplnok, Názov | Id zásuvného modulu a jeho názov |
| Kategória | Aký druh zásuvného modulu to je (na dosť širokej obrazovke; inak sa zobrazí pod mriežkou) |
| Najnovšia | Jeho najnovšia verzia, ktorá vyhovuje tomuto Navigatoru, Pythonu a počítaču |
| Nainštalované | Verzia, ktorú máte, ak nejakú |
| Popis | Čo robí (na dosť širokej obrazovke; inak sa zobrazí pod mriežkou) |

Nainštalované moduly sa kreslia zvýrazňovacou farbou zoznamu, aktualizácie tučne a nedostupné bledo. Kliknutím na
názov stĺpca podľa neho zoradíte, ďalším kliknutím poradie obrátite. Riadok nad mriežkou počíta uvedené moduly, koľko
je nainštalovaných a koľko má aktualizáciu. Pod mriežkou je popis modulu pod kurzorom, jeho kategória a štítky a čo z
neho je nainštalované.

Tlačidlo vedľa hovorí, čo urobí: `Nainštalovať` nainštaluje najnovšiu vhodnú verziu, `Aktualizovať` ňou nahradí vašu
verziu, a keď máte najnovšiu, má nápis `Nainštalované` (a nič nerobí). Dvojité kliknutie na riadok alebo Enter na ňom
urobí to isté. Katalóg zostane otvorený a jeho riadok sa zmení na *Nainštalované*, takže môžete pokračovať ďalším
modulom. `Aktualizovať všetko` hore aktualizuje každý modul, ktorý má aktualizáciu, jeden po druhom pod ukazovateľom
priebehu; `Zrušiť` zastaví, len čo je inštalovaný modul hotový, a modul, ktorý zlyhá, je uvedený na konci, zatiaľ čo
ostatné sa aj tak aktualizujú. Čo je nainštalované, beží od ďalšieho spustenia Navigatora: zatvorením katalógu sa
vrátite do okna Zásuvné moduly, kde to zariadi `Reštartovať`.

Každý zásuvný modul a každá knižnica, ktorú potrebuje, sa stiahne a overí proti kontrolnému súčtu, ktorý uvádza index;
súbor, ktorý sa líši, je odmietnutý. Index je podpísaný a Navigator podpis overuje, ak je nainštalovaný `gpg`. Keď
riadok dole v katalógu hovorí, že index nie je overený, Navigator ho nemohol overiť a spolieha sa na zabezpečené
pripojenie a kontrolné súčty.

## Inštalácia zo súboru

`Inštalovať` sa opýta na wheel zásuvného modulu (súbor `.whl`), `.zip` jeho balíka alebo adresu `https://` jedného z
nich. Zásuvný modul nainštalovaný týmto spôsobom nikto nepreveril, preto sa Navigator pred inštaláciou opýta.

## Z príkazového riadka

Príkaz `nav plugin` robí to isté bez otvorenia Navigatora:

```
nav plugin list                    každý zásuvný modul a jeho stav
nav plugin search WORDS            moduly z katalógu s týmito slovami (--category ID: jedného druhu)
nav plugin install NAME            modul z katalógu (NAME==VERSION pre jednu verziu)
nav plugin install FILE.whl        modul zo súboru alebo z adresy https://, po opýtaní
nav plugin update                  novšie verzie toho, čo nainštaloval katalóg
nav plugin disable NAME            a enable
nav plugin remove NAME             --purge odstráni aj jeho nastavenia, tabuľky a súbory
nav plugin info NAME               čo modul hovorí sám o sebe a kde je
```

`nav --no-plugins` spustí Navigator bez akéhokoľvek zásuvného modulu, čo pomôže, keď zásuvný modul bráni Navigatoru v
práci.

## Kde sú zásuvné moduly uložené

Navigator ukladá zásuvné moduly, ktoré inštaluje, do `~/.local/share/navigator/plugins/` (pod `$XDG_DATA_HOME`, ak je
nastavená) a vlastné súbory zásuvného modulu do `~/.local/share/navigator/plugin-data/`. Navigator nenačíta žiadny
zásuvný modul z adresára, ktorý môže meniť iný používateľ. Stránky Pomocníka zásuvného modulu sú uvedené na stránke
obsahu tohto Pomocníka pod *Zásuvné moduly*.
