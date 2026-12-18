# Klondike-patience

Het patiencespel voor één speler. Kies `≡ > Spellen > Klondike-patience`.

## De regels

De kaarten worden in zeven kolommen gelegd, de laatste kaart van elke kolom open; de rest is de pot, linksboven. Breng alle 52 kaarten naar de vier basisstapels rechtsboven: elke stapel begint met een aas en wordt in één kleur opgebouwd tot de koning.

- In de kolommen gaat een kaart op een kaart die één hoger is en van de andere kleur (een rode 7 op een zwarte 8). Een zo opgebouwde reeks verhuist in zijn geheel.
- Een lege kolom neemt alleen een koning (met wat erop is opgebouwd).
- Wanneer de open kaarten van een kolom zijn weggehaald, wordt de kaart eronder omgedraaid.
- De pot deelt op de open stapel ernaast, één kaart tegelijk of drie (zie Instellen); alleen de bovenste kaart van de open stapel kan gespeeld worden. Is de pot leeg, dan neemt hij de open stapel terug en deelt opnieuw.

## Spelen

Met de muis: klik op een kaart om haar op te pakken, samen met de kaarten erop; klik op een stapel om ze daar neer te leggen. Een klik op de pot trekt. Een dubbelklik stuurt een kaart naar haar basisstapel.

| Toets | Wat hij doet |
|---|---|
| `Left`, `Right` | Verplaatst de cursor van stapel naar stapel |
| `1`–`7` | Gaat naar die kolom |
| `Up`, `Down` | In een kolom: de kaart die opgepakt wordt (en daarmee de kaarten eronder) |
| `Enter` | Pakt op, of legt neer op de stapel van de cursor |
| `Esc` | Legt terug wat u opgepakt hebt (als u niets hebt opgepakt: sluit het venster) |
| `Space` | Trekt van de pot |
| `F`, `Ins` | Stuurt de kaart onder de cursor naar haar basisstapel |
| `Ctrl+Z`, `Alt+Backspace` | Ongedaan maken |
| `F3` | Rest afleggen: zodra alle kaarten open liggen, gaat alles wat over is vanzelf naar boven |
| `F2` | Nieuw spel |
| `F4` | Resultaten |
| `F5` | Instellen |

Wat u opgepakt hebt, wordt geel weergegeven. De dichte kaarten van een kolom zijn samengevouwen tot één kaart met hun aantal erop. De zetten en de tijd staan boven de tafel; de klok start bij uw eerste zet en staat stil zolang u in een ander venster bent.

## Resultaten

Voor elke manier van trekken: de gespeelde en gewonnen spellen, de snelste overwinning en de overwinning met de minste zetten. Een spel telt als gespeeld zodra u er een zet in hebt gedaan.

## Instellen

*Trekken*: *Één kaart tegelijk* of *Drie kaarten tegelijk (moeilijker)*. OK deelt opnieuw. Het wordt in `navigator.ini` bewaard als `draw` onder `[plugin_klondike]`.
