# Avustaja

Avustajalaajennus pyytää Claudea, Anthropicin tekoälymallia, selittämään tiedostoja, kirjoittamaan kuvaamaasi tehtävään shell-komennon ja kirjoittamaan commit-viestejä. Se lähettää jotain vain, kun valitset jonkin sen komennoista, ja se kertoo ennen istunnon ensimmäistä pyyntöä, mitä se lähettää.

Tarvitset Anthropicin API-avaimen Claude Consolesta (`console.anthropic.com`). Aseta se kohdassa `Valinnat > Asetukset > Avustaja` painikkeella *API-avain...* tai ympäristömuuttujassa `ANTHROPIC_API_KEY`. Jos Anthropicin komentorivityökalu on kirjautunut sisään (`ant auth login`), sitä käytetään, kun avainta ei ole asetettu. Pyynnöt laskutetaan avaimen tililtä.

## Komennot

| Komento | Missä | Mitä se tekee |
|---|---|---|
| *Selitä tämä tiedosto* | `Työkalut > Laajennukset > Avustaja`, tiedoston hiiren oikean painikkeen valikko (kohdassa *Laajennukset*) | Lähettää kohdistimen alla olevan tiedoston ja avaa Clauden selityksen katselimeen: mikä tiedosto on, miten se on rakennettu, mikä siinä erottuu |
| *Tiivistä tämä tiedosto* | Samat | Tiedoston ydin muutamalla lauseella ja sen pääkohdat |
| *Komento kuvauksesta...* | `Työkalut > Laajennukset > Avustaja` | Kysyy, mitä komennon pitää tehdä, ja asettaa Clauden kirjoittaman komennon komentoriville huomautuksen kanssa, joka kertoo, mitä komento tekee. **Sitä ei suoriteta**: lue se, muuta sitä tarvittaessa ja paina `Enter` itse |
| *Ehdota viestiä (Avustaja)...* | Git-laajennuksen Commit-ikkuna, valikko `Git` | Lähettää valmistellun (`git diff --cached`) ja asettaa Clauden kirjoittaman viestin viestiriville. Muokkaa sitä ennen commitointia |

Vastaukset komentoihin *Selitä* ja *Tiivistä* ovat Markdown-sivuja, jotka säilytetään Navigatorin välimuistihakemistossa, joten voit avata ne uudelleen kohdasta `Katseluhistoria`.

## Mitä lähetetään

- *Selitä* ja *Tiivistä*: tiedoston nimi ja sen teksti. Asetusten rajaa (aluksi 256 KiB) suuremmasta tiedostosta kysytään: voit lähettää sen alkuosan tai ei mitään. Binääritiedostoja ei lähetetä.
- *Komento kuvauksesta*: kirjoittamasi teksti, aktiivisen paneelin hakemiston polku, shellisi nimi ja käyttöjärjestelmäsi nimi. Ei tiedostojen nimiä eikä tiedostojen sisältöä.
- *Ehdota viestiä*: valmistellut muutokset samaan rajaan asti.

Jokaisen Navigator-istunnon ensimmäinen pyyntö kysyy ennen lähettämistä ja kertoo, mitä lähetetään ja mikä malli on käytössä. Mitään ei lähetetä, kun Navigator käynnistyy, kun hakemisto luetellaan tai kun katselet tiedostoa.

Kun malli kieltäytyy vastaamasta, siitä kerrotaan sinulle. Opuksen ja Sonnetin kanssa pyyntö sisältää Anthropicin palvelinpuolen varajärjestelyn: jos malli kieltäytyy turvallisuussyistä, sen sijaan vastaa toinen, Anthropicin valitsema malli saman pyynnön aikana.

## Asetukset

`Valinnat > Asetukset > Avustaja`:

| Asetus | Mitä se tekee |
|---|---|
| *Malli* | Claude Opus 5.5 (kyvykkäin, aluksi), Sonnet 5.5 (nopeampi, puolet hinnasta) tai Haiku 5.5 (nopein ja edullisin) |
| *Panostus* | Kuinka paljon malli ajattelee ennen vastaamista. Aluksi *Keskitaso*; *Suuri* on hitaampi ja maksaa enemmän, *Vähäinen* on nopeampi |
| *Tiedostosta lähetetään enintään* | Raja KiB:nä, jota suuremmasta tiedostosta kysytään |
| *Kysy ennen istunnon ensimmäistä pyyntöä* | Pois päältä: mitään ei kysytä, ellei tiedosto ole liian suuri |
| *API-avain...* | Asettaa avaimen, joka säilytetään työpöydän avainnipussa, kun *Tallenna avainnippuun* on valittuna, muuten tiedostossa `navigator.ini` selväkielisenä tekstinä. Tyhjä avain poistaa sen. Viereinen rivi kertoo, mistä käytössä oleva avain tulee |
