# Cron

Cron-laajennus näyttää yhdessä ikkunassa kaiken, mikä tässä tietokoneessa suoritetaan aikataulun mukaan: oman
crontabisi, järjestelmän crontabit (`/etc/crontab` ja `/etc/cron.d`) sekä systemd:n ajastimet, järjestelmän omat ja
sinun omasi.

## Ikkuna

`Työkalut > Laajennukset > Cron-työt ja ajastimet...` avaa sen. Jokainen rivi on työ tai ajastin, ensimmäisenä se, joka
suoritetaan seuraavaksi:

| Sarake | Mitä se näyttää |
|---|---|
| *Seuraava* | Milloin se suoritetaan seuraavaksi, laskettuna aikataulusta (ajastimelle niin kuin systemd kertoo); `@reboot` työlle, joka suoritetaan käynnistyksessä |
| *Aikataulu* | Cronin aikataulu (`*/15 * * * *`, `@daily`) tai *ajastin* |
| *Käyttäjä* | Kenen nimissä se suoritetaan |
| *Lähde* | `crontab` omillesi, järjestelmätiedoston nimi tai ajastimen yksikkö (*(sinun)* omillesi) |
| *Komento* | Mitä suoritetaan, tai palvelu, jonka ajastin käynnistää |

Rivin työkaluvihje kertoo, milloin ajastin viimeksi suoritettiin ja minkä tiedoston millä rivillä työ on. Työ, jota
ei enää suoriteta aikataulunsa mukaan, näytetään himmennettynä. `Ctrl+R` lukee kaiken uudelleen.

## Näppäimet

| Näppäin | Toiminto |
|---|---|
| `F4`, `Enter` | *Muokkaa*: crontabisi tai järjestelmätiedosto, jossa työ on, Navigatorin editorissa |
| `Ins` | *Uusi*: crontabisi editorissa rivin kanssa, joka kertoo, miten työ kirjoitetaan |
| `F3` | *Loki*: ajastimen palvelun loki, jota seurataan katselimessa (cron kirjoittaa töidensä tulosteen järjestelmälokiin tai lähettää sen sähköpostina) |
| `F5` | *Suorita nyt*: ajastimen palvelu käynnistetään heti; cron-työn komento laitetaan komentoriville, jotta voit lukea ja suorittaa sen |

## Crontabin muokkaaminen

`F4` jonkin työsi kohdalla (tai `Ins`) avaa crontabisi editorissa. Kun tallennat sen (`F2`), se asennetaan
`crontab`-komennolla, ja ikkuna lukee sen uudelleen. Jos cron hylkää sen -- virhe aikataulussa --, näytetään, mitä
cron sanoi, eikä mikään muutu: korjaa rivi ja tallenna uudelleen.

Järjestelmän crontabit avautuvat sellaisinaan; niiden tallentaminen vaatii rootin, jota editori tarjoaa (*Rootina*).
Ajastin on systemd-yksikkö: muokkaa sitä kohdassa `Työkalut > Laajennukset > Palvelut` (`F4`).
