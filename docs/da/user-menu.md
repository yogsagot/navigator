# Brugermenuen og filtilknytninger

## Brugermenuen

`F2` åbner en menu med dine egne kommandoer. Navigator leder efter en fil ved navn `.navigator-menu.ini` i
panelets mappe og i hver mappe over den; det er den *lokale* menu. Når der ingen er, bruges den *globale*,
`menu.ini` i Navigators konfigurationsmappe.

![Den brugermenu, Navigator leveres med: fire kommandoer og fem undermenuer](shots/user-menu.svg)

I menuen skifter `F2` mellem den lokale og den globale menu, og `F4` åbner den viste i editoren.
*Valg > Global menudefinition* og *Lokal menudefinition* redigerer dem også.

### Skrivning af en menu

```ini
# A comment
~S~how the file = less !.!

[Archive]
~P~ack this file = tar czf !.tar.gz !.!
-
~L~ist = tar tf !.!
```

- `Tekst = kommando` er et punkt. Indrykkede linjer under det er flere kommandoer til det samme punkt.
- `[Navn]` begynder en undermenu og `[Navn/Inderste]` en inde i den.
- En linje med kun `-` er en skillelinje.
- `~` før et bogstav gør det til punktets genvejstast. En tekst, der begynder med `F1` til `F12` og et mellemrum,
  vælges med den tast.

Disse står for filen under markøren i det aktive panel:

| Du skriver | Det bliver til |
|---|---|
| `!` | Navnet uden endelse |
| `.!` | Endelsen med dens punktum |
| `!.!` | Hele navnet |
| `!\` | Mappen, der ender på `/` |
| `!/` | Mappen uden det afsluttende `/` |
| `!!` | Et `!` |

De samme med `$` i stedet for `!` står for filen i det andet panel, så skriv `$$` for et `$` af din egen. `%1` er en fil, der viser de markerede
navne i det aktive panel, og `%2` dem i det andet panel.

`%3` til `%9` er ord, du bliver spurgt om, når punktet kører. En linje `<Titel` giver spørgsmålet en titel, og
`<=tekst` udfylder et svar at starte fra.

Navne sættes i citationstegn til shellen, hvor det er nødvendigt, så sæt ikke selv citationstegn om dem. Kommandoerne kører i
konsollens shell, som om du havde skrevet dem.

## Filtilknytninger

Fem filer mere i konfigurationsmappen angiver, hvordan hver slags fil håndteres. Hver har en sektion for hver filmaske.

| Fil | Hvad den bestemmer | Redigeres fra |
|---|---|---|
| `extensions.ini` | Hvad `Enter` kører for en fil | *Valg > Redigér endelsesfil* |
| `viewers.ini` | Hvad `F3` kører i stedet for fremviseren | *Valg > Fremvisere* |
| `editors.ini` | Hvad `F4` kører i stedet for editoren | *Valg > Editorer* |
| `quickrun.ini` | Hvad `Ctrl+Shift+F1` til `Ctrl+Shift+F10` kører | *Valg > Redigér quickrun-fil* |
| `highlight.ini` | Hvordan editoren og fremviseren farvelægger en fil, og editorens indstillinger for den | *Valg > Redigér farvningsfil* |

`Alt+F3` bruger altid Navigators egen fremviser. `Alt+F4` bruger programmet fra `editors.ini`, mens `F4` bruger Navigators
editor, og omvendt; se [editoren](editor.md#åbning-af-en-fil). Hver fil skrives med eksempler,
første gang Navigator starter. `highlight.ini` er beskrevet under [Syntaksfarvning](editor.md#syntaksfremhævning).
