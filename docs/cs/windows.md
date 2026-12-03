# Okna

Správci souborů, prohlížeče, editory a nástroje se otevírají každý ve vlastním okně na ploše. Nabídka *Okno* je
uspořádává.

## Práce s okny

| Klávesa | Co dělá |
|---|---|
| `F9` | Přejde na další okno |
| `Shift+F9` | Přejde na předchozí okno |
| `Alt+0` | Vypíše okna |
| `Alt+Z` | Zvětší okno na celou plochu a zpět |
| `Ctrl+F5` | Posune okno šipkami nebo změní jeho velikost klávesou `Shift` se šipkami; `Enter` je ponechá, `Esc` je vrátí |
| `Ctrl+F4` | Zavře okno |

*Okno > Dlaždice* a *Kaskáda* uspořádají všechna okna najednou a *Zavřít vše* je všechna zavře. Myší okno
přetáhnete za horní okraj, jeho velikost změníte za pravý dolní roh a kliknutím na okno je přenesete dopředu.

Každé okno má číslo, které se zobrazuje v seznamu oken.

## Dva pohledy na jeden text

*Okno > Nový pohled*, neboli *Editor > Soubor > Nový pohled*, otevře druhé okno s textem editoru, který je vpředu.
Obě okna zobrazují stejný text: co napíšete v jednom, objeví se v druhém, a mají společnou historii vracení zpět a
společné ukládání. Každé má vlastní kurzor, posouvání a blok, takže můžete pracovat na dvou místech dlouhého
souboru zároveň.

## Operace na pozadí

Kopírování, přesun nebo mazání lze poslat na pozadí tlačítkem *Na pozadí* v jeho okně průběhu. Procento na liště
nabídek pak ukazuje, jak daleko je, a `?`, že čeká na odpověď. *Okno > Operace na pozadí*, nebo kliknutí na
procento, okno průběhu znovu vyvolá; běží-li více operací, nejprve je vypíše, nejstarší první, s kurzorem na té,
která čeká na odpověď.

## Uložení plochy

*Volby > Uložit plochu* uchová otevřená okna: každého správce souborů s adresáři, zobrazeními a řazením jeho
panelů, každý editor na jeho souboru a místě, každý prohlížeč na jeho souboru a místě, každou tabulku na jejím
záznamu, okno stromu, okno Svazky, kalkulačku, kalendář a umístění každého okna. *Volby > Obnovit plochu* zavře
právě otevřená okna a vrátí ta uchovaná; aktivní panel zůstane v adresáři, ve kterém je teď, pokud není na stránce
[Spuštění](settings.md#spuštění) v nastavení zaškrtnuta volba *Zachovat adresář*. Když je tam zaškrtnuta volba
*Automaticky uložit plochu*, plocha se při ukončení uloží a při dalším spuštění obnoví; adresáře zadané na
[příkazovém řádku](command-line.md) mají přednost před uloženými.

## Seznam oken

`Alt+0`, neboli *Okno > Seznam*, vypíše otevřená okna, to vpředu jako první.

![Dialogové okno Správce oken se čtyřmi okny: editorem, prohlížečem, kalkulačkou a správcem souborů](shots/window-list.svg)

- *OK*, nebo `Enter`, přejde na okno pod kurzorem.
- Číslice přejde rovnou na okno s tímto číslem.
- *Zavřít* zavře okno pod kurzorem. Seznam zůstane otevřený, takže můžete zavřít několik oken.
- *Storno* nechá vše tak, jak je.

## Paleta příkazů

`Alt+Shift+P`, neboli *Paleta příkazů* v nabídce `≡`, vypíše všechny příkazy, které platí tam, kde jste: položky
nabídek, mezi nimi i vlastní položky aktivního okna, a příkazy, které spouští jen klávesa. Každý se zobrazuje se
svou klávesou a ten, který nyní spustit nelze, je zašedlý.

![Paleta příkazů se zadaným „copy“ a třemi odpovídajícími příkazy](shots/command-palette.svg)

Napište několik písmen příkazu, v pořadí, a seznam se zúží. `Enter` spustí příkaz pod kurzorem a `Esc` seznam
zavře.
