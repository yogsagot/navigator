# PDF-hulpmiddelen

De PDF-hulpmiddelen werken op de PDF-bestanden die in het paneel zijn geselecteerd: de gemarkeerde, of het bestand
onder de cursor. Ze staan onder `Hulpmiddelen > Plugins > PDF-hulpmiddelen`; *Pagina's draaien* en
*Pagina's extraheren* staan ook in het rechtsklikmenu van een PDF (onder *Plugins*).

Elk nieuw bestand komt naast het origineel, in dezelfde map, en een bestaand bestand wordt nooit overschreven: een naam
die al bezet is, krijgt een nummer, zoals in `merged (2).pdf`. De enige uitzondering is *Pagina's draaien* met
*Het origineel vervangen*. Een bestand wordt in zijn geheel geschreven of helemaal niet, en een lange bewerking toont
de voortgang en kan worden gestopt.

## Samenvoegen

`Samenvoegen...` zet de pagina's van de geselecteerde PDF's (twee of meer) achter elkaar in een nieuw bestand. Het
venster toont ze in de volgorde waarin hun pagina's zullen volgen: verplaats er een met *Omhoog* en *Omlaag*, en geef
het nieuwe bestand een naam (eerst `merged.pdf`).

## Opsplitsen in pagina's

Elke pagina van elke geselecteerde PDF wordt een eigen bestand: `report.pdf` geeft `report-001.pdf`, `report-002.pdf`
enzovoort.

## Pagina's extraheren

Vraagt welke pagina's en schrijft ze daarna, in de opgegeven volgorde, naar een nieuw bestand dat naar die pagina's is
genoemd: `report-p1-3,5.pdf`. Pagina's worden opgegeven zoals in een afdrukvenster: `1-3, 5, 8-` is pagina 1 tot en
met 3, pagina 5 en pagina 8 tot het einde; `3,1` zet pagina 3 vóór pagina 1.

## Pagina's draaien

Vraagt welke pagina's (eerst alle) en welke kant op: 90 graden met de klok mee, 180 graden of 90 graden tegen de klok
in. Het resultaat gaat naar `report-rotated.pdf`, of, met *Het origineel vervangen*, over het bestand zelf heen.

## Versleutelen en ontsleutelen

`Versleutelen...` vraagt twee keer om een wachtwoord en schrijft `report-encrypted.pdf`, dat bij het openen om dat
wachtwoord vraagt. Het gebruikt AES-256 als het Python-pakket `cryptography` is geïnstalleerd; zonder dat pakket wordt
het zwakkere RC4 gebruikt en krijgt u daar een melding van.

`Ontsleutelen...` vraagt om het wachtwoord van de geselecteerde versleutelde PDF's en schrijft `report-decrypted.pdf`
zonder wachtwoord.

Een PDF die een wachtwoord vereist, kan niet worden samengevoegd, opgesplitst of gedraaid, en er kunnen geen pagina's
uit worden geëxtraheerd: ontsleutel hem eerst.
