# Panely

Správca súborov zobrazuje dva panely vedľa seba, každý so súbormi jedného adresára. Jeden z nich je aktívny:
má pruh kurzora, príkazy pracujú s jeho súbormi a ako miesto pre výsledok zvyčajne ponúkajú adresár druhého
panela.

![Panel: najprv adresáre, potom súbory s ich veľkosťami a tri riadky o súbore pod kurzorom](shots/panel.svg)

## Pohyb

| Kláves | Čo robí |
|---|---|
| `Tab` | Prepne na druhý panel |
| `Up`, `Down`, `PgUp`, `PgDn`, `Home`, `End` | Posúvajú kurzor |
| `Enter` | Vstúpi do adresára alebo archívu, spustí program alebo otvorí súbor |
| `Backspace`, `Ctrl+PgUp` | Prejde do nadradeného adresára |
| `Ctrl+\` | Prejde do koreňového adresára |
| `Ctrl+R` | Znova načíta adresár |
| `Alt+Backspace` | Zobrazí zoznam adresárov, v ktorých ste boli |
| `Alt+=` | Zobrazí ten istý adresár v druhom paneli |
| `Ctrl+U` | Vymení oba panely |

Písmená, ktoré napíšete, idú do príkazového riadka pod panelmi; pozrite [príkazový riadok](console.md).

Panel si adresár znova načíta sám, keď sa v ňom niečo zmení.

## Zobrazenia

`Ctrl+Y` prepína medzi tromi zobrazeniami panela:

![Panel v podrobnom zobrazení: názov, veľkosť, atribúty a dátum každého súboru v stĺpcoch](shots/panel-detailed.svg)

- *Jednoduchý*: názvy a veľkosti.
- *Podrobný*: názvy s veľkosťou, atribútmi, vlastníkom a dátumom v stĺpcoch. Stĺpce vyberá `Alt+K`.
- *Zoznam*: samotné názvy vo viacerých stĺpcoch.

V jednoduchom a podrobnom zobrazení `Left` a `Right` posúvajú dlhé názvy. V podrobnom zobrazení kliknutie na
záhlavie stĺpca zoradí podľa tohto stĺpca a ďalšie kliknutie obráti poradie.

`Ctrl+H` zobrazí alebo skryje skryté súbory a `Alt+I` zobrazí alebo skryje riadky pod výpisom.

## Zoraďovanie

`Alt+B` vyberie poradie panela: podľa názvu, prípony, veľkosti, času, atribútov, vlastníka alebo typu, každé v
oboch smeroch, alebo nezoradené. Adresáre sa vypisujú pred súbormi.

## Označovanie súborov

Príkazy pracujú s označenými súbormi, alebo so súborom pod kurzorom, ak nie je označený žiadny.

| Kláves | Čo robí |
|---|---|
| `Ins`, alebo `Space` pri prázdnom príkazovom riadku | Označí alebo zruší označenie súboru a presunie sa nižšie |
| `Gray +` | Označí súbory zodpovedajúce maske |
| `Gray -` | Zruší označenie súborov zodpovedajúcich maske |
| `Gray *` | Obráti označenie |
| `Ctrl+A` | Označí všetko |

Myšou označuje súbor stredné tlačidlo a ťahanie s ním označí všetky súbory, ktorými prejde. `Shift` alebo `Ctrl`
s kliknutím ľavým tlačidlom označí súbory od kurzora po kliknutý súbor.

Riadky pod výpisom hovoria, koľko súborov je označených a aká je ich celková veľkosť.

## Rýchle hľadanie

`Ctrl+S` spustí hľadanie podľa názvu: napíšte prvé písmená a kurzor skočí na prvý názov, ktorý nimi začína.
Ďalšie `Ctrl+S` skočí na nasledujúci. `Esc` hľadanie ukončí; ktorýkoľvek iný kláves ho ukončí a urobí to, čo
robí obvykle, takže `Enter` vstúpi priamo do nájdeného adresára.

## Kopírovanie cez schránku

`Ctrl+C` skopíruje výber a `Ctrl+X` ho vystrihne; `Ctrl+V` v inom adresári vloží súbory tam a pýta sa tak, ako
[Kopírovanie a presun](file-operations.md#kopírovanie-a-presun). `Esc` na súbory zabudne. Tieto klávesy pracujú s
panelom, kým je príkazový riadok prázdny.

## Druhá strana

Strana, ktorá nie je aktívna, môže na mieste panela zobrazovať niečo iné:

| Kláves | Čo zobrazí |
|---|---|
| `Ctrl+T` | Strom adresárov |
| `Ctrl+Q` | Rýchly náhľad súboru pod kurzorom |
| `Ctrl+L` | [Informácie](#informačný-panel) o adresári, disku a súbore pod kurzorom |

Rovnaký kláves vráti panel späť. `Ctrl+F1` a `Ctrl+F2` skryjú ľavú a pravú stranu, `Ctrl+P` skryje stranu, ktorá
nie je aktívna, a `Alt+Left` a `Alt+Right` posúvajú deliacu čiaru medzi stranami.

`Alt+F12` prepne na stĺpce Miller: rad úzkych stĺpcov, jeden pre každý adresár na ceste, s náhľadom toho, čo je
pod kurzorom.

![Stĺpce Miller: adresár src, v ňom adresár navkit so súborom widget.py pod kurzorom a začiatok textu súboru widget.py](shots/miller.svg)

## Informačný panel

`Ctrl+L` zobrazí informácie o aktívnom paneli na mieste druhého panela a ďalšie `Ctrl+L` panel vráti späť.
Informácie sledujú aktívny panel, keď sa pohybujete:

![Informačný panel: adresár a jeho súčty, súbor pod kurzorom s typom, veľkosťou, časmi, atribútmi, vlastníkom a odkazmi, veľkosť disku, voľné miesto a štítok a pamäť](shots/info-panel.svg)

- názov adresára, počet súborov v ňom a ich veľkosť;
- súbor pod kurzorom: jeho typ, veľkosť, časy, atribúty, vlastník, počet odkazov a inode. Obrázok, zvuk, video,
  PDF a program toho ukážu viac: veľkosť v pixeloch, dĺžku, prúdy, stránky alebo knižnice, ktoré program
  potrebuje. To, čo sa ukáže pre zvuk a video, vyžaduje `ffprobe` z FFmpeg;
- súborový systém, na ktorom adresár leží: jeho veľkosť, voľné miesto a zariadenie alebo štítok. Na serveri
  server a spôsob pripojenia; v archíve archív;
- pamäť počítača, čo ešte môžu programy použiť a koľko berie samotný Navigator;
- informačný súbor adresára, `DirInfo` alebo `File_ID.DIZ`, ak existuje.

Ak je toho viac, než sa zmestí, `Tab` presunie klávesnicu do panela, aby sa dal posúvať šípkami, `PgUp` a
`PgDn`; posúva ho aj koliesko myši. Stránka [Info panel](settings.md#info-panel) v nastaveniach vyberá, ktoré
riadky sa zobrazia.

## Viac než jeden správca súborov

`Ctrl+F3` otvorí ďalšie okno správcu súborov. Presun medzi oknami nájdete v časti [Okná](windows.md).

## Masky súborov

Viaceré dialógové okná prijímajú masku súborov. Maska je jeden alebo viac vzorov oddelených znakom `;`, kde `*`
zastupuje ľubovoľný text a `?` ľubovoľný jeden znak. Vzor, ktorý začína znakom `-`, vylúči to, čomu zodpovedá, a
rozhoduje posledný vzor, ktorému názov zodpovedá: `*;-*.bak` sú všetky súbory okrem záloh.

## Nastavenie panela

`Alt+S`, alebo *Panel > Nastavenie panela*, nastaví, ako aktívny panel vypisuje súbory. Rovnaké voľby pre každý
nový panel sú na stránke *Predvoľby panela* v [nastaveniach](settings.md#predvoľby-panela).

- *Poradie* vyberá zoradenie: podľa názvu, prípony, veľkosti, času, atribútov, vlastníka alebo typu, alebo
  nezoradené. *Opačné poradie* ho obráti.
- *Veľkosť adresára* spočíta veľkosť každého adresára a zobrazí ju.
- *Aktuálny súbor*, *Vybrané súbory*, *Súčty* a *Voľné miesto* vyberajú riadky zobrazené pod výpisom.
- *Farby súborov* vyfarbí súbory podľa ich typu.
- *Spustiteľné najprv* a *Archívy najprv* vypíšu tieto súbory pred ostatnými.
- *Maska* obmedzí panel na súbory zodpovedajúce [maske](#masky-súborov).

## Filter

`Alt+Del`, alebo *Panel > Výber > Rozšírený filter*, vyberá podľa prípon, ktoré súbory panel zobrazí. Okno
vypíše `*` a jednu masku pre každú príponu nájdenú v adresári.

![Okno Filter: jedna maska pre každú príponu v adresári, dve z nich označené](shots/filter.svg)

- `Space` alebo `Ins` označí masku a presunie sa na ďalšiu. `+` označí všetky, `-` žiadnu a `*` obráti označenie.
- *Ukáž* zobrazí v paneli označené masky, alebo masku pod kurzorom, ak nie je označená žiadna.
- *Skryť* ich v paneli vynechá.
- *Zavrieť* zatvorí okno. Po *Ukáž* a *Skryť* zostane otvorené, takže môžete vyberať ďalej.

Voľba `*` zobrazí znova všetko.

## Hľadanie súboru

`Alt+F7`, alebo *Súbor > Hľadať*, hľadá súbory podľa názvu a podľa obsahu.

![Okno Hľadať súbor: maska súborov, hľadaný text, voľby a rozsah](shots/find-file.svg)

- *Maska* určuje, aké názvy sa hľadajú. Obyčajné slovo bez `*` a bez bodky nájde každý názov, ktorý ním začína.
- *Hľadaný text* obmedzí hľadanie na súbory, ktoré tento text obsahujú. Nechajte ho prázdny, ak sa má hľadať iba
  podľa názvu.

### Voľby

- *Rozšírené hľadanie* uplatní aj obmedzenia nastavené tlačidlom *Rozšírené*.
- *Rozlišovať veľkosť* rozlišuje v texte veľké a malé písmená.
- *Rekurzívne hľadanie* hľadá aj v podadresároch.
- *Celé slová* preskočí text, ktorý je súčasťou dlhšieho slova.
- *Regulárny výraz* číta text ako regulárny výraz, hľadaný naprieč riadkami.

### Rozsah

- *Celý disk* prehľadá celý disk, na ktorom je panel.
- *Aktuálny adresár* prehľadá adresár panela.
- *Všetky jednotky* prehľadá každý disk.

### Výsledky

Nájdené súbory sa vypíšu v paneli s titulkom *Hľadať:* a maskou. Môžete ich tam prezerať, upravovať, kopírovať
a odstraňovať ako akékoľvek iné súbory; riadok pod panelom hovorí, v ktorom adresári je každý z nich. `Enter` na
`..` vráti do adresára, z ktorého ste hľadali.

### Rozšírené hľadanie

Tlačidlo *Rozšírené* nastavuje obmedzenia, ktoré platia, kým je *Rozšírené hľadanie* začiarknuté:

- *Dátum po* a *Dátum pred* obmedzujú súbory podľa času poslednej zmeny. Dátumy sa píšu v tvare
  rok-mesiac-deň, napríklad `2026-01-31`.
- *Veľkosť väčšia ako* a *Veľkosť menšia ako* ich obmedzujú podľa veľkosti.
- *Druh* ich obmedzí na spustiteľné súbory, symbolické odkazy, skryté súbory, súbory iba na čítanie alebo
  porušené odkazy.

*Vymazať* odstráni všetky obmedzenia.

### Nahradenie v súboroch

`Alt+Shift+F7` otvorí rovnaké okno s jedným riadkom navyše, *Nahradiť čím*. Súbory nájde rovnakým spôsobom a
nahradí text v každom z nich.

## Vytvorenie súboru zoznamu

`Alt+L`, alebo *Panel > Vytvoriť súbor zoznamu*, zapíše názvy označených súborov do textového súboru.

![Okno Vytvoriť súbor zoznamu: názov zoznamu, akcia pre každý súbor a dve voľby](shots/make-list.svg)

- *Názov* je súbor, do ktorého sa píše. Ak už existuje, program sa spýta, či ho nahradiť, alebo pripísať na jeho
  koniec.
- *Akcia*, ak je vyplnená, zmení zoznam na skript: jeden riadok pre každý súbor, pričom názov súboru sa vloží do
  zadaného textu. Viac riadkov pre jeden súbor sa oddeľuje znakom `;`.
- *Ukladať cesty do súboru zoznamu* zapíše celú cestu každého súboru, nielen jeho názov.
- *Určiť automaticky potrebu ciest* zapíše cestu iba pre súbor, ktorý nie je v adresári samotného súboru
  zoznamu.

V akcii zastupujú tieto znaky časti názvu každého súboru:

| Napíšete | Stane sa |
|---|---|
| `!` | Názov bez prípony |
| `.!` | Prípona s bodkou |
| `!\` | Adresár súboru, končiaci znakom `/` |
| `!/` | Adresár súboru, bez záverečného `/` |
| `!!` | Znak `!` |

Akcii, ktorá neobsahuje nič z toho, sa názov súboru pridá na koniec: `cp` sa stane `cp názov`.

## Výber skupiny

`Gray +` označí súbory panela zodpovedajúce [maske súborov](#masky-súborov) a `Gray -` ich označenie zruší. Sú to
aj položky *Vybrať skupinu* a *Zrušiť výber skupiny* v ponuke *Panel*.

![Okno Vybrať skupinu s maskou súborov a voľbou Okrem masky](shots/select-group.svg)

*Okrem masky* maskou obráti: označia sa alebo sa ich označenie zruší súbory, ktorým maska nezodpovedá.

## Nastavenie stĺpcov

`Alt+K`, alebo *Panel > Nastaviť stĺpce*, vyberá, čo podrobné zobrazenie ukazuje popri každom názve:
*Veľkosť*, *Atribúty*, *Odkazy*, *Vlastník* a *Dátum*.

![Okno Nastavenie stĺpcov so začiarknutými voľbami Veľkosť a Dátum](shots/columns-setup.svg)

- *OK* zobrazí stĺpce, ktoré sú začiarknuté.
- *Stručne* zobrazí samotné názvy.
- *Úplne* zobrazí všetky stĺpce okrem *Odkazy*.

Stĺpce, s ktorými nový panel začína, sú na stránke [Stĺpce](settings.md#stĺpce) v nastaveniach.

## Hľadanie duplikátov

*Panel > Nájsť duplikáty* hľadá pod adresárom panela súbory s rovnakým obsahom a vypíše ich v paneli, tak ako
hľadanie.

![Okno Nájsť duplikáty: maska súborov pre obrázky, minimálna veľkosť a začiarknuté Hľadať v podadresároch](shots/find-duplicates.svg)

- *Maska* vyberá, ktoré súbory sa porovnávajú.
- *Minimálna veľkosť* vynechá menšie súbory.
- *Hľadať v podadresároch* hľadá aj v adresároch pod ním.

Najprv idú skupiny, ktoré plytvajú najviac miesta, a súbory skupiny zostávajú pokope, nech je panel zoradený
akokoľvek. Nič sa neoznačuje: označte kópie, ktoré nechcete, a odstráňte ich klávesom `F8`. Symbolické odkazy sa
preskakujú a dva pevné odkazy toho istého súboru sa nepočítajú ako duplikáty.

## Príkaz do panela

`Alt+Y`, alebo *Panel > Príkaz do panela*, spustí príkaz shellu v adresári panela a súbory, ktoré vypíše, jeden
názov na riadok, zobrazí ako výpis panela. Je určený pre príkazy, ktoré odpovedajú na otázku „ktoré súbory?“:

![Okno Príkaz do panela s napísaným príkazom git ls-files --modified](shots/panelize.svg)

```sh
git ls-files -m
grep -l TODO *.py
```

Príkazový riadok, ktorý začína znakom `|`, urobí to isté bez okna.

## História adresárov

`Alt+BkSp`, alebo *Panel > História adresárov*, vypíše adresáre, v ktorých panely boli, naposledy navštívený
prvý. *Prejsť* otvorí adresár pod kurzorom v aktívnom paneli a *Odstrániť záznam* ho zo zoznamu odstráni.

![Okno História adresárov: sedem adresárov, naposledy navštívený prvý, a tlačidlá Prejsť, Odstrániť záznam a Zrušiť](shots/directory-history.svg)

## Zapamätanie adresára

*Panel > Zapamätať pre tento adresár* uchová zoradenie, zobrazenie a masku súborov, ktoré panel práve ukazuje, a
použije ich vždy, keď je panel v tomto adresári. *Aj pre jeho podadresáre* zobrazí každý adresár pod ním rovnako,
pokiaľ nemá zapamätané vlastné nastavenie.

*Zoznam zapamätaných adresárov* ukáže zapamätané adresáre. `Enter` prejde na niektorý a `Del` ho zabudne.
