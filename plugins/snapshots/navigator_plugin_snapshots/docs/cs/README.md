# Snímky

Zásuvný modul Snímky ukazuje dřívější verze adresáře nebo souboru ze snímků, které váš souborový systém už uchovává:

| Druh | Odkud pocházejí |
|---|---|
| snapper | Snímky Btrfs pořízené nástrojem snapper (openSUSE, Fedora a další), s datem a popisem |
| Timeshift | Snímky nástroje Timeshift, v režimu Btrfs i v režimu rsync (také na jiném disku) |
| ZFS | Snímky datové sady ZFS |
| `.snapshot` | Snímky, které nabízí NetApp nebo jiný souborový server přes NFS nebo SMB |

Nic se nemění: snímky se jen čtou a získání něčeho zpět je obyčejné kopírování.

## Předchozí verze

`Disk > Zásuvné moduly > Předchozí verze...` vypíše snímky, které obsahují adresář aktivního panelu, od nejnovějšího,
s datem, druhem, názvem a popisem. U snímku pořízeného dříve, než adresář existoval, stojí *(tehdy neexistoval)*.
Vyberte jeden: aktivní panel přejde do adresáře, jak vypadal v tomto snímku, a druhý panel do adresáře, jak vypadá
nyní. Chcete-li soubor obnovit, zkopírujte ho na druhou stranu klávesou `F5`.

Je-li panel již uvnitř snímku, začíná seznam položkou *Aktuální verze*, která ho vrátí do adresáře, jak vypadá nyní.

## Porovnat se snímkem

`Disk > Zásuvné moduly > Porovnat se snímkem...` se stejným způsobem zeptá na snímek, postaví panely vedle sebe a
otevře okno *Synchronizovat*: každý soubor, který se liší mezi snímkem a současností, v celé hloubce obou stromů. Jeho
`F5` zkopíruje zvolenou stranu na druhou, jako v `Porovnat adresáře`.

## Verze souboru

*Verze tohoto souboru* v místní nabídce souboru (pravé tlačítko myši, pod *Zásuvné moduly*) vypíše kopii souboru
v každém snímku, který ji má, od nejnovější. Podle velikostí a dat poznáte, které se liší. `F3` jednu zobrazí, `F5` ji
zkopíruje zpět a `..` se vrátí do adresáře.

## Když se nic nenajde

- Adresář je na souborovém systému bez snímků (ext4, XFS bez snímků LVM): není co ukázat.
- Snímky patří uživateli root. V openSUSE může `/.snapshots` číst jen root a zásuvný modul to oznámí, místo aby nic
  nenašel. Chcete-li je vidět, spusťte Navigator jako root nebo svému uživateli povolte snímky číst.
- Snímky ZFS se vypisují podle názvu, aniž by se do nich nahlíželo, takže snímek pořízený dříve, než adresář
  existoval, se pozná až při jeho otevření.
