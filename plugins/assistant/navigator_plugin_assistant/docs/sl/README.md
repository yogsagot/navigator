# Pomočnik

Vtičnik assistant prosi Claude, Anthropicov model umetne inteligence, da pojasnjuje datoteke, napiše ukaz lupine za
to, kar opišete, in piše sporočila uveljavitev. Kaj pošlje le, ko izberete enega od njegovih ukazov, pred prvo zahtevo
seje pa pove, kaj bo poslal.

Potrebujete ključ API za Anthropic iz Claude Console (`console.anthropic.com`). Nastavite ga v
`Možnosti > Nastavitve > Pomočnik` s *Ključ API...* ali v spremenljivki okolja `ANTHROPIC_API_KEY`. Če je
Anthropicovo orodje ukazne vrstice prijavljeno (`ant auth login`), se uporabi to, ko ključ ni nastavljen. Zahteve se
zaračunajo računu, ki mu ključ pripada.

## Ukazi

| Ukaz | Kje | Kaj naredi |
|---|---|---|
| *Pojasni to datoteko* | `Orodja > Vtičniki > Pomočnik`, priročni meni datoteke (pod *Vtičniki*) | Pošlje datoteko pod kazalcem in odpre Claudovo pojasnilo v pregledovalniku: kaj datoteka je, kako je sestavljena, kaj izstopa |
| *Povzemi to datoteko* | Enako | Bistvo datoteke v nekaj stavkih in njene glavne točke |
| *Ukaz iz opisa...* | `Orodja > Vtičniki > Pomočnik` | Vpraša, kaj naj ukaz naredi, in ukaz, ki ga napiše Claude, postavi v ukazno vrstico z opombo, kaj naredi. **Ne zažene se**: preberite ga, po potrebi ga spremenite in sami pritisnite `Enter` |
| *Predlagaj sporočilo (Pomočnik)...* | Okno Uveljavi vtičnika git, meni `Git` | Pošlje pripravljeno (`git diff --cached`) in sporočilo, ki ga napiše Claude, postavi v vrstico sporočila. Pred uveljavitvijo ga uredite |

Odgovori na *Pojasni* in *Povzemi* so strani Markdown, shranjene v Navigatorjevi mapi predpomnilnika, zato jih lahko
znova odprete iz `Zgodovina ogledov`.

## Kaj se pošlje

- *Pojasni* in *Povzemi*: ime datoteke in njeno besedilo. Za datoteko, večjo od omejitve v nastavitvah (na začetku
  256 KiB), vas vpraša: pošljete lahko njen prvi del ali nič. Binarne datoteke se ne pošljejo.
- *Ukaz iz opisa*: kar ste vtipkali, pot mape aktivne plošče, ime vaše lupine in vašega operacijskega sistema. Nobenih
  imen datotek in nobene vsebine datotek.
- *Predlagaj sporočilo*: pripravljene spremembe, do iste omejitve.

Prva zahteva vsake seje Navigatorja pred pošiljanjem vpraša in navede, kaj se pošlje, ter model. Nič se ne pošlje ob
zagonu Navigatorja, ob branju mape ali ob ogledu datoteke.

Ko model odkloni odgovor, vam to sporoči. Pri Opus in Sonnet zahteva nosi Anthropicovo nadomestno rešitev na strani
strežnika: če en model odkloni iz varnostnih razlogov, namesto njega v isti zahtevi odgovori drug, ki ga izbere
Anthropic.

## Nastavitve

`Možnosti > Nastavitve > Pomočnik`:

| Nastavitev | Kaj naredi |
|---|---|
| *Model* | Claude Opus 5.5 (najzmogljivejši, na začetku), Sonnet 5.5 (hitrejši, za pol cene) ali Haiku 5.5 (najhitrejši in najcenejši) |
| *Trud* | Koliko model razmišlja, preden odgovori. Na začetku *Srednji*; *Visok* je počasnejši in stane več, *Nizek* je hitrejši |
| *Največ poslanega iz datoteke* | Meja v KiB, nad katero vas vpraša za datoteko |
| *Vprašaj pred prvo zahtevo seje* | Izklopljeno: nič se ne vpraša, razen če je datoteka prevelika |
| *Ključ API...* | Nastavi ključ, shranjen v zbirki ključev namizja, ko je označeno *Shrani v zbirko ključev*, sicer v `navigator.ini` kot navadno besedilo. Prazen ključ ga odstrani. Vrstica poleg pove, od kod je ključ, ki je v rabi |
