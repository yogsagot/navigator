# Snímky

Zásuvný modul snímok zobrazuje staršie verzie adresára alebo súboru zo snímok, ktoré váš súborový systém už uchováva:

| Druh | Odkiaľ pochádzajú |
|---|---|
| snapper | Snímky Btrfs, ktoré vytvára snapper (openSUSE, Fedora a ďalšie), s ich dátumami a popismi |
| Timeshift | Snímky Timeshiftu, v režime Btrfs aj v režime rsync (aj na inom disku) |
| ZFS | Snímky dátovej sady ZFS |
| `.snapshot` | Snímky, ktoré ponúka NetApp alebo iný súborový server cez NFS alebo SMB |

Nič sa nemení: snímky sa iba čítajú a získanie niečoho späť je obyčajné kopírovanie.

## Predchádzajúce verzie

`Disk > Zásuvné moduly > Predchádzajúce verzie...` uvádza snímky, ktoré obsahujú adresár aktívneho panela, od najnovšej, s dátumom, druhom, názvom a popisom. Pri snímke vytvorenej skôr, ako adresár existoval, stojí *(vtedy neexistoval)*. Vyberte jednu: aktívny panel prejde do adresára v stave, v akom bol v tej snímke, a druhý panel do adresára v súčasnom stave. Ak chcete súbor obnoviť, skopírujte ho na druhú stranu klávesom `F5`.

Keď je panel už vnútri snímky, zoznam začína položkou *Aktuálna verzia*, ktorá ho vráti do adresára v súčasnom stave.

## Porovnať so snímkou

`Disk > Zásuvné moduly > Porovnať so snímkou...` sa rovnakým spôsobom opýta na snímku, postaví panely vedľa seba a otvorí okno *Synchronizovať*: každý súbor, ktorý sa líši medzi snímkou a súčasným stavom, v oboch stromoch do hĺbky. Jeho `F5` skopíruje zvolenú stranu na druhú, ako v `Porovnať adresáre`.

## Verzie súboru

*Verzie tohto súboru* v kontextovej ponuke súboru (pod *Zásuvné moduly*) uvádza kópiu tohto súboru v každej snímke, ktorá ju obsahuje, od najnovšej. Ich veľkosti a dátumy ukážu, ktoré sa líšia. `F3` jednu zobrazí, `F5` ju skopíruje späť a `..` sa vráti do adresára.

## Keď sa nič nenájde

- Adresár je na súborovom systéme bez snímok (ext4, XFS bez snímok LVM): nie je čo zobraziť.
- Snímky patria používateľovi root. V openSUSE môže `/.snapshots` čítať iba root a zásuvný modul to oznámi namiesto toho, aby nič nenašiel. Ak ich chcete vidieť, spustite Navigator ako root alebo dovoľte svojmu používateľovi snímky čítať.
- Snímky ZFS sa uvádzajú podľa názvu bez toho, aby sa do nich nahliadlo, takže snímka vytvorená skôr, ako adresár existoval, sa ukáže až pri jej otvorení.
