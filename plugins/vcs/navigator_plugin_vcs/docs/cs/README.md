# Správa verzí

Zásuvný modul správy verzí označuje soubory v panelech pro pracovní kopie Mercurialu, Subversionu a Jujutsu, tak jako je
zásuvný modul git označuje pro git. V adresáři pracovní kopie dostane každá změněná položka za svým jménem písmeno v
barvách položek *VCS* v `Volby > Barvy`:

| Písmeno | Význam |
|---|---|
| `M` | Změněný |
| `A` | Přidaný |
| `D` | Smazaný nebo chybějící na disku |
| `R` | Přejmenovaný nebo nahrazený |
| `U` | V konfliktu |
| `?` | Nesledovaný (Mercurial a Subversion; Jujutsu sleduje každý soubor) |
| `!` | Ignorovaný, je-li to v nastavení požadováno |

Adresář dostane nejsilnější písmeno z toho, co je pod ním změněno, takže změnu lze sledovat shora dolů.

Písmena se načítají spuštěním `hg status`, `svn status` nebo `jj diff --summary` na pozadí, když panel načítá svůj
adresář: panel na ně nečeká a objeví se o chvíli později. Načtou se znovu pokaždé, když se znovu načte panel (`Ctrl+R`,
po kopírování, při uložení souboru). Do pracovní kopie se nic nezapisuje a na nic se neptá žádný server: stav Subversionu
je jen stavem pracovní kopie. Jujutsu nejprve zaznamená změny pracovní kopie, jako to dělá každý příkaz `jj`.

Příkaz pro každý druh musí být nainstalován (`hg`, `svn`, `jj`); bez něj pracovní kopie toho druhu prostě žádná písmena
neukazují.

## Jujutsu a git společně

Repozitář Jujutsu vytvořený pomocí `jj git init --colocate` je zároveň repozitářem gitu a zobrazují se v něm písmena
zásuvného modulu git. Zásuvný modul takový repozitář přenechává gitu, pokud není nastaveno *colocated_jj*; pak se
zobrazí i písmeno Jujutsu, vlevo od písmena gitu.

## Nastavení

V `navigator.ini`, v sekci `[plugin_vcs]`:

| Nastavení | Co dělá |
|---|---|
| `mercurial`, `subversion`, `jujutsu` | Každý druh zapnutý nebo vypnutý (zpočátku všechny zapnuté) |
| `colocated_jj` | Písmena Jujutsu v repozitáři, který je zároveň repozitářem gitu (zpočátku vypnuto) |
| `show_ignored` | Označit ignorované soubory písmenem `!` (zpočátku vypnuto: ve velkých pracovních kopiích je to pomalejší) |
