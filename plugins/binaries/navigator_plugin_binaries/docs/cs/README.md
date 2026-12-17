# Binární soubory

Zásuvný modul binaries ukazuje, co je spustitelný soubor nebo knihovna zač. `F3` na takovém souboru jej otevře jako
strom, stejně jako `F3` zobrazuje data souboru JSON: větev otevřete klávesou `Enter` nebo `Right`, hledáte klávesou
`F7`, hodnotu zkopírujete klávesami `Ctrl+Shift+C`. `Shift+F3` přepne na bajty souboru a `Alt+F3` zobrazí bajty hned
od začátku.

Soubor se pozná podle prvních bajtů, ne podle názvu, takže se otevře i program bez přípony:

| Druh | Odkud pochází |
|---|---|
| ELF | Linux, systémy BSD a většina dalších unixových systémů: programy, knihovny `.so`, objekty `.o`, moduly jádra |
| PE | Windows a EFI: `.exe`, `.dll`, `.sys`, `.efi` |
| Mach-O | macOS a iOS, včetně univerzálních souborů, které obsahují několik architektur |

## Co strom obsahuje

- **Soubor**: cesta, velikost a druh.
- **Hlavička**: 32 nebo 64 bitů, pořadí bajtů, procesor, typ (program, knihovna, objekt), vstupní bod. U ELF také
  interpret programu (dynamický linker).
- **Programové hlavičky**, **Sekce** (ELF, PE), **Zaváděcí příkazy** a **Segmenty** (Mach-O): kde je každá část v
  souboru a v paměti.
- **Dynamické** (ELF): knihovny, které potřebuje, jeho vlastní soname a jeho cesty pro běh.
- **Potřebné knihovny**: každá knihovna, kterou načítá, a kde by byla na tomto počítači nalezena, nebo *nenalezeno*. U
  ELF je to přesně to, co by udělal dynamický linker: cesty pro běh, `LD_LIBRARY_PATH`, `/etc/ld.so.cache` a výchozí
  adresáře, přičemž se bere jen knihovna pro stejný procesor a stejnou bitovou šířku. **Všechny načtené knihovny**
  sleduje i to, co potřebují samy knihovny, jako to dělá `ldd`, aniž by cokoli spouštěl. U souboru pro Windows se hledá
  jen v jeho vlastním adresáři.
- **Symboly**, **Dynamické symboly** (ELF, Mach-O), **Importy** a **Exporty** (PE): každý název, jeho druh a jeho
  adresa, nebo *nedefinováno*, když jej poskytuje jiná knihovna.
- **Řetězce**: úseky čitelného textu v souboru, jak je najde `strings`, každý pod svým posunem.
- **Problémy**: co se nepodařilo přečíst, když je soubor poškozený nebo zkrácený. Co se přečíst podařilo, se přesto
  zobrazí.

Velký soubor se čte pod oknem *Čtení souboru*, které `Esc` zruší. Takto se čtou jen soubory na disku; na jiné jednotce
`F3` zobrazí bajty.

Místní nabídka panelu má (pod *Zásuvné moduly*) na spustitelném souboru nebo knihovně položku *Informace o binárním
souboru*, která otevře strom i tehdy, když je `F3` nastaveno na zobrazení bajtů.

## Nastavení

`Volby > Nastavení > Binární soubory`:

| Nastavení | Co dělá |
|---|---|
| *F3 otevře informace o spustitelném souboru* | Když je vypnuto, `F3` zobrazí bajty binárního souboru jako u kteréhokoli souboru; místní nabídka (pod *Zásuvné moduly*) strom stále otevře |
| *Nejkratší řetězec* | Nejmenší počet znaků za sebou, který se počítá jako řetězec (zpočátku 6) |
| *Max. počet řetězců* | Největší počet řetězců, které strom obsahuje (zpočátku 50000); 0 nevypíše žádný a čte rychleji |
