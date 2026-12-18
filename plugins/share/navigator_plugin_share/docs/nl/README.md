# Delen via het web

De plugin share stuurt bestanden naar een telefoon, een tablet of een andere computer op hetzelfde netwerk, zonder
kabels, cloud of apps: Navigator biedt de bestanden aan op een tijdelijke webpagina, en het andere apparaat opent die
door een QR-code te scannen.

## Delen

Selecteer bestanden (en mappen) en kies `Hulpmiddelen > Plugins > Delen via het web...`, of
*Delen op het netwerk...* in het rechtsklikmenu (onder *Plugins*). Er opent een venster met:

- een QR-code: scan die met de camera van de telefoon om de pagina te openen;
- het adres, om in de browser van een andere computer te typen (*Adres kopiëren* zet het op het klembord);
- hoe vaak er iets is gedownload, in de titel en naast het adres.

De pagina somt op wat gedeeld wordt: elk bestand om te downloaden, elke map als een zip van wat erin zit, en, bij
meer dan één, alles samen als één zip. Sluit het venster, of druk op *Delen stoppen*, om het delen te beëindigen; het
eindigt ook wanneer Navigator afsluit. U kunt in Navigator doorwerken terwijl het deelt.

## Wat goed is om te weten over veiligheid

- Het adres bevat een willekeurige code. Een apparaat zonder die code – of met een verkeerde – krijgt *not found*
  (niet gevonden), en er wordt nooit iets anders aangeboden: alleen wat u selecteerde, nooit andere bestanden van de
  computer. Een koppeling in een gedeelde map die naar buiten die map leidt, wordt uit de zip ervan weggelaten.
- Het delen gebeurt alleen op het lokale netwerk, en duurt alleen zolang het venster open is.
- De pagina is gewoon HTTP, geen HTTPS: iedereen op hetzelfde netwerk die het adres ziet, zou de bestanden kunnen
  ophalen. Gebruik het op een netwerk dat u vertrouwt (thuis, niet op de wifi van een café).
- Een firewall op deze computer kan andere apparaten tegenhouden: sta de poort uit het adres toe, of stel een vaste
  poort in (zie hieronder) en sta die toe.

## Bestanden ontvangen

Met `allow_upload` aan heeft de pagina ook *Send files here* (Stuur bestanden hierheen): bestanden die vanaf de
telefoon worden gestuurd, komen in de map van het paneel terecht, onder hun eigen naam (genummerd als de naam al
bestaat), elk niet groter dan de limiet. Aanvankelijk uit.

## Instellingen

In `navigator.ini`, onder `[plugin_share]`:

| Instelling | Wat het doet |
|---|---|
| `allow_upload` | De pagina neemt bestanden aan die ernaartoe worden gestuurd (aanvankelijk uit) |
| `max_upload_mib` | Het grootste bestand dat kan worden gestuurd, in MiB (2048) |
| `address` | Het adres waarop gedeeld wordt; leeg: het adres van deze computer op het lokale netwerk |
| `port` | De poort; 0 (aanvankelijk): een willekeurige vrije |

De QR-code heeft het Python-pakket `segno` nodig; zonder dat toont het venster alleen het adres.
