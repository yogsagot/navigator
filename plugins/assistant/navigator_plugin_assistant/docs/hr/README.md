# Asistent

Dodatak assistant traži od Claudea, Anthropicova modela umjetne inteligencije, da objasni datoteke, da napiše naredbu
ljuske za ono što opišete i da napiše poruke commita. Šalje nešto samo kad odaberete neku od njegovih naredbi, a prije
prvog zahtjeva u sesiji kaže što šalje.

Potreban vam je Anthropicov API ključ, iz Claude Console (`console.anthropic.com`). Postavite ga u
`Mogućnosti > Postavke > Asistent` pomoću *API ključ...* ili u varijabli okruženja `ANTHROPIC_API_KEY`. Ako je
Anthropicov alat naredbenog retka prijavljen (`ant auth login`), on se koristi kad ključ nije postavljen. Zahtjevi se
naplaćuju računu kojemu ključ pripada.

## Naredbe

| Naredba | Gdje | Što radi |
|---|---|---|
| *Objasni ovu datoteku* | `Alati > Dodaci > Asistent`, izbornik desnog klika na datoteci (pod *Dodaci*) | Šalje datoteku pod pokazivačem i otvara Claudeovo objašnjenje u pregledniku: što je datoteka, kako je sastavljena, što se u njoj ističe |
| *Sažmi ovu datoteku* | Ista mjesta | Bit datoteke u nekoliko rečenica i njezine glavne točke |
| *Naredba iz opisa...* | `Alati > Dodaci > Asistent` | Pita što naredba treba raditi i stavlja naredbu koju Claude napiše u naredbeni redak, s napomenom o tome što radi. **Ne pokreće se**: pročitajte je, promijenite je ako treba i sami pritisnite `Enter` |
| *Predloži poruku (Asistent)...* | Izbornik `Git` prozora Commit dodatka git | Šalje ono što je pripremljeno (`git diff --cached`) i stavlja poruku koju Claude napiše u redak poruke. Uredite je prije commita |

Odgovori na *Objasni* i *Sažmi* su Markdown stranice, spremljene u Navigatorov direktorij predmemorije, pa ih možete
ponovno otvoriti iz `Povijest pregleda`.

## Što se šalje

- *Objasni* i *Sažmi*: naziv datoteke i njezin tekst. Za datoteku veću od ograničenja u postavkama (u početku 256 KiB)
  postavlja se pitanje: možete poslati njezin prvi dio ili ništa. Binarne datoteke ne šalju se.
- *Naredba iz opisa*: ono što ste upisali, putanja direktorija aktivne ploče, naziv vaše ljuske i vašeg operacijskog
  sustava. Nikakvi nazivi datoteka i nikakav sadržaj datoteka.
- *Predloži poruku*: pripremljene promjene, do istog ograničenja.

Prvi zahtjev svake Navigatorove sesije pita prije slanja i navodi što se šalje i koji model. Ništa se ne šalje kad se
Navigator pokrene, kad se ispisuje direktorij ni kad pregledavate datoteku.

Kad model odbije odgovoriti, to vam se kaže. Uz Opus i Sonnet zahtjev nosi Anthropicovu zamjenu na strani poslužitelja:
ako jedan model odbije iz sigurnosnih razloga, umjesto njega odgovara drugi koji odabere Anthropic, unutar istog
zahtjeva.

## Postavke

`Mogućnosti > Postavke > Asistent`:

| Postavka | Što radi |
|---|---|
| *Model* | Claude Opus 5.5 (najsposobniji, u početku), Sonnet 5.5 (brži, upola jeftiniji) ili Haiku 5.5 (najbrži i najjeftiniji) |
| *Trud* | Koliko model razmišlja prije nego što odgovori. U početku *Srednji*; *Visok* je sporiji i skuplji, *Nizak* je brži |
| *Najviše poslano iz datoteke* | Ograničenje iznad kojeg se za datoteku postavlja pitanje, u KiB |
| *Pitaj prije prvog zahtjeva sesije* | Kad je isključeno, ništa se ne pita osim ako je datoteka prevelika |
| *API ključ...* | Postavlja ključ, koji se čuva u privjesku ključeva radne površine kad je označeno *Spremi u privjesak ključeva*, a inače u `navigator.ini` kao običan tekst. Prazan ključ ga uklanja. Redak pokraj njega kaže odakle dolazi ključ koji se koristi |
