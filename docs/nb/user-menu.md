# Brukermenyen og filtilknytninger

## Brukermenyen

`F2` åpner en meny med dine egne kommandoer. Navigator leter etter en fil som heter `.navigator-menu.ini` i
panelets mappe og i hver mappe over den; det er den *lokale* menyen. Finnes ingen, brukes den *globale*,
`menu.ini` i Navigators konfigurasjonsmappe.

![Brukermenyen som følger med Navigator: fire kommandoer og fem undermenyer](shots/user-menu.svg)

I menyen bytter `F2` mellom den lokale og den globale menyen, og `F4` åpner den som vises i redigereren.
*Alternativer > Global menydefinisjon* og *Lokal menydefinisjon* redigerer dem også.

### Skrive en meny

```ini
# A comment
~S~how the file = less !.!

[Archive]
~P~ack this file = tar czf !.tar.gz !.!
-
~L~ist = tar tf !.!
```

- `Tekst = kommando` er et valg. Innrykkede linjer under det er flere kommandoer for det samme valget.
- `[Navn]` starter en undermeny, og `[Navn/Indre]` en inne i den.
- En linje med bare `-` er en skillelinje.
- `~` foran en bokstav gjør den til valgets hurtigtast. En tekst som begynner med `F1` til `F12` og et mellomrom,
  velges med den tasten.

Disse står for filen under markøren i det aktive panelet:

| Du skriver | Det blir |
|---|---|
| `!` | Navnet uten filendelsen |
| `.!` | Filendelsen, med punktum |
| `!.!` | Hele navnet |
| `!\` | Mappen, som slutter på `/` |
| `!/` | Mappen, uten den siste `/` |
| `!!` | En `!` |

Det samme med `$` i stedet for `!` står for filen i det andre panelet, så skriv `$$` for en egen `$`. `%1` er en
fil som lister de merkede navnene i det aktive panelet, og `%2` de i det andre panelet.

`%3` til `%9` er ord du blir spurt om når valget kjøres. En linje `<Tittel` gir spørsmålet en tittel, og
`<=tekst` fyller inn et svar å starte fra.

Navn settes i anførselstegn for skallet der det trengs, så ikke sett anførselstegn rundt dem. Kommandoene kjører i
konsollens skall, som om du hadde skrevet dem selv.

## Filtilknytninger

Fem filer til i konfigurasjonsmappen bestemmer hvordan hver filtype behandles. Hver har en seksjon per
filmaske.

| Fil | Hva den bestemmer | Redigeres fra |
|---|---|---|
| `extensions.ini` | Hva `Enter` kjører for en fil | *Alternativer > Rediger endelsesfil* |
| `viewers.ini` | Hva `F3` kjører i stedet for visningen | *Alternativer > Visninger* |
| `editors.ini` | Hva `F4` kjører i stedet for redigereren | *Alternativer > Redigerere* |
| `quickrun.ini` | Hva `Ctrl+Shift+F1` til `Ctrl+Shift+F10` kjører | *Alternativer > Rediger quickrun-fil* |
| `highlight.ini` | Hvordan redigereren og visningen farger en fil, og redigererens valg for den | *Alternativer > Rediger fargingsfil* |

`Alt+F3` bruker alltid Navigators egen visning. `Alt+F4` bruker programmet i `editors.ini` mens `F4` bruker
Navigators redigerer, og omvendt; se [redigereren](editor.md#åpne-en-fil). Hver fil skrives med eksempler første
gang Navigator starter. `highlight.ini` er beskrevet under [Syntaksfarging](editor.md#syntaksfremheving).
