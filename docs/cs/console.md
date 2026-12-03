# Příkazový řádek a konzole

Pod panely je příkazový řádek a za okny je konzole: terminál, ve kterém běží váš shell.

## Příkazový řádek

Cokoli napíšete, zatímco má klávesnici panel, jde na příkazový řádek. `Enter` to spustí v shellu, v adresáři
aktivního panelu, a výstup se objeví v konzoli.

![Příkazový řádek s napsaným „cat s“ a seznamem dvou názvů, které jej doplňují](shots/completion.svg)

| Klávesa | Co dělá |
|---|---|
| `Enter` | Spustí příkaz |
| `Ctrl+Enter` | Vloží na řádek název souboru pod kurzorem |
| `Ctrl+E`, `Ctrl+X` | Vyvolá předchozí a další příkaz |
| `Tab` | Doplní rozepsané slovo, když řádek obsahuje text |
| `Esc` | Vymaže řádek |

Dokud řádek obsahuje text, upravují jej klávesy `Left`, `Right`, `Home` a `End`. `Enter` na programu v panelu jej
spustí.

Po příkazu panely znovu načtou své adresáře a aktivní panel následuje shell, pokud příkaz změnil adresář.

## Konzole

`Ctrl+O` skryje okna a zobrazí konzoli; další `Ctrl+O` je vrátí zpět. Dokud jsou okna skrytá, jdou klávesy do
shellu nebo do programu, který v něm běží.

![Konzole: dva příkazy napsané na výzvě shellu, ls -l a git status --short, s jejich výstupem, a dole příkazový řádek](shots/console.svg)

`Shift+PgUp` a `Shift+PgDn` posouvají zpět tím, co konzole zobrazila, a `Shift+Up` a `Shift+Down` posouvají
o řádek.

Dokud v konzoli běží program, dostává každou klávesu, včetně `F1` a `F10`; nejprve program ukončete jeho vlastním
způsobem.

## Příkaz v okně

Příkaz může běžet ve vlastním okně, vedle panelů, místo v konzoli. Začněte příkazový řádek znakem `&`, nebo
stiskněte `Shift+Enter` místo `Enter`.

![Vzdálený shell v okně s titulkem ssh backup@files.example.org: uvítání serveru a příkaz df s jeho výstupem](shots/command-window.svg)

Program v okně dostává každou klávesu kromě těch, které přenesou dopředu jiné okno. Když skončí, okno si ponechá
jeho výstup a jeho titulek říká, jak program skončil; `Esc` nebo `Enter` okno zavře. Zavřením okna, dokud program
běží, se program ukončí.

*Nástroje > Vzdálený shell* otevře v takovém okně shell na serveru, v kontejneru nebo na zařízení.

## Spuštění příkazu

*Soubor > Spustit příkaz OS* se zeptá na příkaz na řádku, který sdílí historii s příkazovým řádkem.

- *V okně* jej spustí ve vlastním okně, ne v konzoli.
- *Zvětšené* otevře toto okno přes celou plochu.
- *Modální* drží klávesnici v tomto okně, dokud se nezavře.

## Historie příkazů

`Alt+F8` nebo *Nástroje > Historie příkazů* vypíše příkazy, které jste napsali, nejnovější poslední.

![Dialogové okno Historie příkazů: šest příkazů, první označený jako uchovaný, a tlačítka Spustit, Vložit, Editovat, Odstranit a Storno](shots/command-history.svg)

- *Spustit* nebo `Enter` spustí příkaz pod kurzorem.
- *Vložit* jej umístí na příkazový řádek, aniž by se spustil.
- *Editovat* jej změní v dialogovém okně; změněný příkaz se stane nejnovějším.
- *Odstranit* nebo `Del` jej odebere z historie.

Psaní v seznamu jde do řádku *Filtr* nad ním a seznam ukazuje jen příkazy, které text obsahují, bez ohledu na velikost písmen; `Esc` jej vymaže a *X* vedle něj také.

*Nástroje > Fuzzy hledání v historii*, `Alt+Shift+F8`, prohledá příkazy napsané zde i v shellu pomocí `fzf`.

## Historie souborů

`Alt+PgDn` vypíše dříve prohlížené soubory a `Alt+PgUp` dříve upravované soubory; v nabídce *Nástroje* jsou to
*Historie zobrazení souborů* a *Historie úprav souborů*. *Otevřít* znovu otevře soubor pod kurzorem a
*Odstranit záznam* jej odebere ze seznamu.
