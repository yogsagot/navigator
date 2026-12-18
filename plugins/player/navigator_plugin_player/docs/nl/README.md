# Speler

De plugin player speelt muziek op de achtergrond terwijl u werkt: selecteer nummers of hele mappen in een paneel en
speel ze af, en een klein venster toont de wachtrij. Hij gebruikt [mpv](https://mpv.io), dat geïnstalleerd moet zijn
(pakket `mpv`); zonder mpv zijn de opdrachten grijs en zeggen ze dat.

## Afspelen

`Hulpmiddelen > Plugins > Afspeelwachtrij`, of het rechtsklikmenu (onder *Plugins*) van een geluidsbestand of een map:

| Opdracht | Wat het doet |
|---|---|
| *Selectie afspelen* | Speelt de geselecteerde bestanden (of dat onder de cursor) nu af, in plaats van wat in de wachtrij stond |
| *Aan wachtrij toevoegen* | Voegt ze toe na wat in de wachtrij staat; speelt ze af als er niets speelt |
| *Speler tonen* | Opent het venster van de wachtrij |
| *Stoppen* | Stopt het afspelen en maakt de wachtrij leeg |

Een map wordt in zijn geheel afgespeeld, met alles erin. Afspeellijsten (`.m3u`, `.pls`, `.cue`) worden afgespeeld
als de lijst die ze zijn.

## De speler

Het venster toont wat er speelt, hoe ver het is, het volume en de wachtrij (`▶` markeert het nummer dat speelt).
Sluiten laat de muziek doorspelen; *Speler tonen* opent het weer. De toetsen:

| Toets | Wat hij doet |
|---|---|
| `Space` | Pauzeren, of weer afspelen |
| `Enter` | Het nummer onder de cursor afspelen |
| `Ctrl+Right` / `Ctrl+Left` | Volgend / vorig nummer |
| `Right` / `Left` | Vooruit / terug spoelen (5 seconden) |
| `Gray +` / `Gray -` | Volume hoger / lager |
| `Ins` | De selectie van het paneel aan de wachtrij toevoegen |
| `Del` | Het nummer onder de cursor uit de wachtrij verwijderen |

Dezelfde staan in het menu *Speler* van het venster, en kunnen anders gebonden worden in
`Opties > Configuratie > Toetsenbindingen`.

## Als Navigator afsluit

De muziek stopt. Met `stop_on_exit` uit speelt ze door, en de volgende Navigator neemt dezelfde wachtrij over.

## Instellingen

In `navigator.ini`, onder `[plugin_player]`:

| Instelling | Wat het doet |
|---|---|
| `enter_plays` | `Enter` op een geluidsbestand speelt het af, in plaats van wat `extensions.ini` zegt (aanvankelijk uit) |
| `stop_on_exit` | De muziek stopt als Navigator afsluit (aanvankelijk aan) |
| `mpv_options` | Waarmee mpv gestart wordt (aanvankelijk `--no-video`: alleen geluid) |
| `seek_seconds` | Hoe ver `Left` en `Right` spoelen (5) |
