# Git

Zásuvný modul git prináša git do Navigatora: stav každého súboru a vetvu v paneloch a nástroje gitu z PyCharmu --
históriu repozitára s jeho vetvami, okno na pripravenie a commitnutie zmien a dialóg vetiev. Pracuje s repozitárom, v
ktorom je aktívny panel, a sám spúšťa príkaz `git`, takže potrebuje len nainštalovaný git.

| Príkaz | Kláves | Čo otvorí |
|---|---|---|
| `Nástroje > Zásuvné moduly > Git > História` | `Ctrl+Shift+G` | [História](#história) |
| `Nástroje > Zásuvné moduly > Git > Commit...` | `Alt+Shift+G` | [Okno Commit](#okno-commit) |
| `Nástroje > Zásuvné moduly > Git > Vetvy...` | `Ctrl+Shift+B` | [Vetvy](#vetvy) |

Kláves, ktorý už používa iný zásuvný modul alebo vaše vlastné klávesové skratky, zostane voľný;
`Možnosti > Konfigurácia > Klávesové skratky` uvádza klávesy okien pod položkami *História Git* a *Git commit*. Mimo
repozitára sú príkazy sivé a ponuka povie prečo. Kontextová ponuka súboru v paneli (pod *Zásuvné moduly*) obsahuje
*Git: história tohto súboru*, ktorá otvorí Históriu len pre tento súbor.

## História

Vľavo sú vetvy: *Všetky vetvy*, aktuálne prepnutá vetva (*HEAD*), miestne vetvy, vzdialené vetvy podľa vzdialeného
repozitára a tagy. `Enter` na vetve zobrazí jej históriu.

Vpravo sú commity, najnovšie navrchu, každý s grafom commitov, vetvami a tagmi, ktoré naň ukazujú, predmetom, autorom,
dátumom a krátkym hashom. Písanie ide do riadka *Filter* nad nimi, ktorý ponechá commity, ktorých predmet, autor alebo
hash obsahuje každé napísané slovo. História načíta toľko commitov, koľko určuje `Možnosti > Nastavenia > Git` (spočiatku
1000).

Pod commitmi je commit pod kurzorom (jeho hash, autor, dátum a celá správa) a súbory, ktoré zmenil. `Enter` alebo `F3`
na súbore ho zobrazí vedľa jeho verzie pred commitom.

| Kláves | Čo robí |
|---|---|
| `Tab`, `Shift+Tab` | Presun medzi vetvami, commitmi a súbormi |
| `Enter` | Na vetve zobrazí jej históriu; na commite prejde na jeho súbory; na súbore zobrazí jeho zmeny |
| `F3` | Súbor pod kurzorom vedľa jeho verzie pred commitom |
| `Ctrl+A` | História všetkých vetiev |
| `Ctrl+R` | Znova načítať repozitár |
| `Esc` | Zatvoriť okno |

## Okno Commit

Zmeny v pracovnom strome pod skupinami *Konflikty*, *Pripravené*, *Zmeny* a *Nesledované*, každý súbor s písmenom, ktoré
mu dávajú panely: `M` zmenený, `A` pridaný, `D` odstránený, `R` premenovaný, `?` nesledovaný, `U` v konflikte. Súbor
zmenený v pripravenom stave aj po ňom je uvedený dvakrát.

| Kláves | Čo robí |
|---|---|
| `Space`, `Ins` | Pripraví súbor pod kurzorom, alebo ho z prípravy vyberie, ak je pripravený; na nadpise skupiny celú skupinu. Pripravenie súboru v konflikte ho označí ako vyriešený |
| `Gray +`, `Gray -` | Pripraviť všetky zmeny, všetko z prípravy vybrať |
| `Enter`, `F3` | Súbor vedľa jeho druhej verzie: pripravený súbor vedľa verzie z HEAD, ostatné vedľa pripravenej |
| `F4` | Upraviť súbor |
| `Ctrl+Enter` | Commit |
| `Ctrl+R` | Znova načítať pracovný strom |

Správu napíšte do riadka *Správa*, alebo celú v editore Navigatora tlačidlom *Správa*: uložte ju tam a okno si ju vezme
späť. Zaškrtnite *Opraviť*, ak chcete namiesto vytvorenia nového commitu zmeniť posledný; prázdna správa sa potom
vyplní správou posledného commitu. Tlačidlo *Commit* je sivé, kým nie je nič pripravené a nie je napísaná správa.
*Vrátiť* po otázke vráti zmeny súboru pod kurzorom (alebo celej skupiny, na jej nadpise); súbory, ktoré git nesleduje,
zostanú nedotknuté.

Okno znova načíta pracovný strom vždy, keď Navigator uloží súbor alebo dokončí kopírovanie, presun či mazanie.

Iné zásuvné moduly môžu do ponuky *Git* okna pridať ďalšie spôsoby písania správy: položka *Navrhnúť správu (Asistent)*
zásuvného modulu assistant napíše správu podľa toho, čo je pripravené.

## Vetvy

Dialóg s vetvami: jeho titulkom je aktuálne prepnutá vetva, nasledujú *Nová vetva*, *Prepnúť na tag alebo revíziu*,
miestne vetvy a vzdialené. Výber vetvy otvorí, čo sa s ňou dá urobiť:

- *Prepnúť* na ňu prepne. Vzdialená vetva sa prepne ako nová miestna vetva, ktorá ju sleduje.
- *Nová vetva z* vytvorí vetvu začínajúcu tam a prepne na ňu.
- *Zlúčiť do aktuálnej* ju zlúči do aktuálne prepnutej vetvy. Keď sa zlúčenie zastaví na konfliktoch, oznámi to
  dialóg: vyriešte ich, pripravte súbory v okne Commit a urobte commit.
- *Premenovať* premenuje miestnu vetvu.
- *Odstrániť* po otázke odstráni miestnu vetvu. Vetva, ktorej commity nie sú na žiadnej inej vetve, sa odstráni až po
  druhej otázke.

Keď git odmietne (napríklad pre zmeny v pracovnom strome, ktoré by prepnutie prepísalo), zobrazí sa jeho vlastná
správa. Po každej zmene panely a otvorené okná zásuvného modulu znova načítajú repozitár.

## Stav v paneloch

V pracovnom strome gitu sa každý súbor a adresár, ktorý panel zobrazuje, končí písmenom vo farbách položiek *VCS* z
`Možnosti > Farby`:

| Písmeno | Význam |
|---|---|
| `M` | Zmenený |
| `A` | Pridaný (pripravený) |
| `D` | Odstránený |
| `R` | Premenovaný alebo skopírovaný |
| `?` | Nesledovaný |
| `!` | Ignorovaný |
| `U` | Nezlúčený: konflikt na vyriešenie |

Adresár dostane najsilnejšie písmeno z toho, čo sa pod ním zmenilo (`U`, potom `M`, `D`, `R`, `A`, `?`); ignorovaný
súbor o svojom adresári nič nehovorí. Titulok panela uvádza vetvu a o koľko je pred svojou upstream vetvou a za ňou
(`main ↑2↓1`; odpojená HEAD ukazuje svoj commit) a bublinová nápoveda titulku hovorí to isté slovami. Vetva ustúpi
skôr, než by cesta bola skrátená tak, že by sa nedala prečítať.

Git sa načíta po každom výpise, vo vlastnom vlákne zásuvného modulu, takže pomalý `git status` nikdy nezdrží panel. Keď
je zapnuté *Automaticky obnovovať panely* (`Možnosti > Správca súborov > Nastavenie`), `git add` alebo `git commit`
urobený mimo Navigatora je vidieť hneď. Načítava sa len miestny disk, nikdy archív ani výpis *Hľadať:*.

## Nastavenia

`Možnosti > Nastavenia > Git`:

| Nastavenie | Čo robí |
|---|---|
| *Commitov načítaných naraz* | Koľko commitov História načíta |
| *Kresliť graf commitov* | Graf vedľa predmetov |
| *Otvárať históriu všetkých vetiev* | História začne históriou všetkých vetiev, inak aktuálne prepnutou vetvou |
| *Stav Git* | Písmeno každého súboru a vetva v paneloch ([Stav v paneloch](#stav-v-paneloch)) |
