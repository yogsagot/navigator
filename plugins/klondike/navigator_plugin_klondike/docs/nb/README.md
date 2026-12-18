# Klondike-kabal

Kabalen for én spiller. Velg `≡ > Spill > Klondike-kabal`.

## Reglene

Kortstokken legges ut i sju kolonner, det siste kortet i hver med forsiden opp; resten er talongen, øverst til venstre. Flytt alle 52 kortene opp til de fire grunnbunkene, øverst til høyre: hver begynner med et ess og bygges opp i én farge til kongen.

- I kolonnene legges et kort på et kort som er én verdi høyere og av den andre fargen (en rød 7 på en svart 8). En rekke bygd på den måten flyttes samlet.
- En tom kolonne tar bare imot en konge (med det som er bygd på den).
- Når en kolonnes kort med forsiden opp flyttes bort, snus kortet under dem.
- Talongen gir til kastebunken ved siden av, ett kort om gangen eller tre (se Oppsett); bare det øverste kortet i kastebunken kan spilles. Når talongen er tom, tar den kastebunken tilbake og gir på nytt.

## Spille

Med musen: klikk på et kort for å ta det opp, sammen med kortene som ligger på det; klikk på en bunke for å legge dem der. Et klikk på talongen trekker. Et dobbeltklikk sender et kort til grunnbunken sin.

| Tast | Hva den gjør |
|---|---|
| `Left`, `Right` | Flytter markøren fra bunke til bunke |
| `1`–`7` | Går til den kolonnen |
| `Up`, `Down` | I en kolonne: kortet som skal tas opp (og med det kortene under det) |
| `Enter` | Tar opp, eller legger ned på bunken markøren står på |
| `Esc` | Legger tilbake det du tok opp (har du ikke tatt opp noe: lukker vinduet) |
| `Space` | Trekker fra talongen |
| `F`, `Ins` | Sender markørens kort til grunnbunken sin |
| `Ctrl+Z`, `Alt+Backspace` | Angre |
| `F3` | Legg opp resten: når alle kortene ligger med forsiden opp, går alt som er igjen, opp av seg selv |
| `F2` | Ny runde |
| `F4` | Resultater |
| `F5` | Oppsett |

Det du har tatt opp, vises i gult. En kolonnes kort med baksiden opp er brettet sammen til ett kort med antallet på. Trekkene og tiden vises over bordet; klokken starter med ditt første trekk og stopper mens du er i et annet vindu.

## Resultater

For hver måte å trekke på: rundene som er spilt og vunnet, den raskeste seieren og seieren med færrest trekk. En runde regnes som spilt så snart du har gjort et trekk i den.

## Oppsett

*Trekk*: *Ett kort om gangen* eller *Tre kort om gangen (vanskeligere)*. OK gir på nytt. Det lagres i `navigator.ini` som `draw` under `[plugin_klondike]`.
