# Archivy

Navigator zobrazuje archiv jako adresář: `Enter` na souboru zip nebo tar vstoupí dovnitř a soubory v něm lze
prohlížet a kopírovat ven jako jakékoli jiné. Tato stránka popisuje otevírání, vytváření a rozbalování archivů.

## Otevření archivu

![Soubor zip otevřený v panelu v podrobném zobrazení: jeho adresáře a soubory s velikostí, zabalenou velikostí, poměrem a datem a zabalená velikost a poměr souboru pod kurzorem](shots/open-archive.svg)

`Enter` nebo `Ctrl+PgDn` na archivu vstoupí dovnitř; `..` na jeho nejvyšší úrovni vede zpět ven. `Enter` pozná
archiv podle názvu: `.zip`, `.tar.gz`, `.7z`, `.deb` a podobně. *Soubor > Archiv > Otevřít archiv* nebo
`Ctrl+PgDn` otevře soubor pod kurzorem jako archiv bez ohledu na jeho název; tak se dá nahlédnout do statické
knihovny (`.a`) nebo do AppImage, kterou by `Enter` spustil. Když je na stránce [Souborové
panely](settings.md#souborové-panely) v nastavení zrušeno zaškrtnutí volby *ENTER otevře archiv*, umí to jen
`Ctrl+PgDn`.

Uvnitř `F5` kopíruje soubory ven. Kde lze formát měnit, `F8` maže soubory a soubory lze i kopírovat dovnitř.
Podrobné zobrazení ukazuje zabalenou velikost každého souboru a míru, do jaké byl zabalen.

| Formát | Co potřebuje | Lze měnit |
|---|---|---|
| ZIP, TAR a TAR zabalený pomocí gzip, bzip2 nebo xz | Nic | Ano |
| Jeden soubor zabalený pomocí gzip, bzip2, xz nebo lzma | Nic | Jen ten jeden soubor |
| TAR nebo jeden soubor zabalený pomocí zstd | Program `zstd`, před Pythonem 3.14 | Ano; u jednoho souboru jen ten soubor |
| 7Z | 7-Zip (`7z`, `7zz` nebo `7za`) | Ano |
| RAR | `unrar`, nebo `7z` či `7zz` ze 7-Zip | Jen s programem `rar` od RARLAB |
| Balíčky Debianu a RPM, CPIO, statické knihovny (`.a`) | Nic | Ne |
| Obrazy SquashFS a AppImage | `unsquashfs` z balíku squashfs-tools | Ne |

Když program chybí, `Enter` místo spuštění souboru řekne, který program nainstalovat. Archiv s heslem se na ně
zeptá.

## Test archivu

*Soubor > Archiv > Otestovat archiv* uvnitř archivu přečte celé vybrané soubory a každý zkontroluje, nebo celý
archiv, když je kurzor na `..` a nic není označeno. Soubor, který kontrolou neprojde, je jmenován. Volba *Pouze
otestovat* v dialogovém okně [Rozbalit](#rozbalení-souborů) dělá totéž zvenčí.

## Vytvoření archivu

`Shift+F1` nebo *Soubor > Archiv > Vytvořit archiv* zabalí výběr do nového archivu.

![Dialogové okno Vytvořit archiv: název archivu, jeho typ, komprese a tři volby](shots/create-archive.svg)

- *Archivovat do* je název archivu. Řádek se otevře s adresářem druhého panelu; název bez adresáře vytvoří archiv
  v aktuálním adresáři. *Strom* vybere adresář ze stromu. Pokud archiv už existuje, budete dotázáni, zda do něj
  přidat, nebo jej nahradit.
- *Typ archivu* volí formát. Koncovka názvu se řídí typem a napsáním koncovky se zvolí typ. Typ, který potřebuje
  program, jenž nemáte nainstalován, je zašedlý a řádek nad tlačítky říká, který program to je.
- *Komprese* vyvažuje čas a velikost, od *Žádná* po *Ultra*. Úrovně, které formát nemá, jsou zašedlé; prostý TAR
  nemá žádnou.
- *Heslo* zašifruje archiv. Je k dispozici pro ZIP a 7Z, když je nainstalován 7-Zip, a pro RAR. Budete požádáni,
  abyste je napsali podruhé.

Volby:

- *Ukládat cesty* uloží do archivu adresáře každého souboru, ne jen jeho název.
- *Přesunout soubory* smaže soubory, jakmile jsou v archivu.
- *Následovat odkazy* zabalí to, na co odkaz ukazuje, ne odkaz samotný.

## Rozbalení souborů

![Dialogové okno Rozbalit soubory: kam rozbalit, zaškrtnutá volba Rozbalit s cestami, Pouze otestovat a tlačítka OK, Storno, Strom a Nápověda](shots/extract.svg)

`Shift+F2` na archivu nebo *Soubor > Archiv > Rozbalit archiv* jej rozbalí do adresáře, který zadáte. Uvnitř
archivu rozbalí výběr položka *Rozbalit do*.

- *Rozbalit s cestami* vytvoří adresáře archivu. Bez této volby jde každý soubor přímo do cílového adresáře.
- *Pouze otestovat* zkontroluje archiv na chyby a nic nezapíše.

*Strom* vybere cílový adresář ze stromu.
