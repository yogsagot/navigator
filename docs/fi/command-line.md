# Navigatorin käynnistys

Komento on `nav`:

```sh
nav [LEFT] [RIGHT] [options]
```

`LEFT` ja `RIGHT` ovat hakemistot, joissa kaksi paneelia avautuu. Jos annetaan vain yksi, molemmat paneelit avautuvat
siihen; jos ei yhtään, molemmat avautuvat nykyiseen hakemistoon. Kumpi tahansa voi olla muun paikan kuin levyn osoite,
kuten `sftp://user@host/dir` tai `trash:///`, tai [laajennuksen](plugins.md) lisäämä osoite, esimerkiksi `ftp://host/`; katso [Muut
paikat kuin levy](drives.md).

Komentorivillä annettu valitsin pätee vain sille istunnolle. Se voittaa
[asetukset](settings.md), eikä sitä koskaan kirjoiteta niihin takaisin.

## Tiedostot ja paikat

| Valitsin | Toiminto |
|---|---|
| `-e FILE`, `--edit FILE` | Avaa tiedoston [muokkaimessa](editor.md) käynnistyksessä. Anna useammin kuin kerran useammalle tiedostolle. Vielä olematon nimi luodaan, kun tallennat |
| `--config PATH` | Lukee ja tallentaa asetukset muuhun tiedostoon kuin `~/.config/navigator/navigator.ini` |
| `--database PATH` | Pitää historiat ja kirjanmerkit muussa tiedostossa kuin `~/.local/state/navigator/navigator.db` |
| `--version` | Tulostaa version ja sen, mikä Navigatorin kopio on asennettu, ja poistuu |

Tiedostot, jotka sijaitsevat `navigator.ini`-tiedoston vieressä -- [käyttäjävalikko ja tiedostoliitokset](user-menu.md), näppäin-
sidokset, paletit -- eivät siirry `--config`-valitsimen mukana: ne pysyvät hakemistossa `~/.config/navigator`.

## Värit ja merkit

| Valitsin | Toiminto |
|---|---|
| `--theme NAME` | Käyttää toista väriteemaa |
| `--list-themes` | Tulostaa väriteemojen nimet ja poistuu |
| `--palette dos` | Näyttää kunkin värin sellaisena kuin DOS Navigatorin VGA-kortti sen näytti, päätteen oman väriteeman mukaan katsomatta |
| `--palette terminal` | Jättää kuusitoista väriä päätteen oman väriteeman varaan |
| `--reprogram-palette` | Asettaa päätteen kuusitoista väriä DOSin väreiksi Navigatorin toimiessa, päätteelle, jolle värejä ei voi antaa muulla tavoin |
| `--colors DEPTH` | Kuinka monta väriä pääte näyttää: `mono`, `8`, `16`, `256` tai `truecolor`. `auto` noudattaa `$COLORTERM`- ja `$TERM`-arvoja |
| `--glyphs SET` | Mitä merkkejä päätteen fontti piirtää: `ascii` piirtää kehykset `+`- ja `-`-merkeillä, `unicode` piirtää laatikoita, `nerd` lisää kuvakkeen kunkin tiedostonimen viereen Nerd Font -fontille. `auto` arvaa |
| `--marks LOOK` | Miltä valintaruudut ja valintapainikkeet näyttävät: `dos` on `[X]` ja `(•)`, `brackets` on `[✓]` ja `(●)`, `boxes`-tyylissä ei ole sulkeita |
| `--charset NAME` | Muun kuin UTF-8-päätteen merkistö, kuten `koi8-r`, `cp866` tai `iso8859-2`. Ilman sitä käytetään lokaalin merkistöä |
| `--graphics HOW` | Miten katselin piirtää kuvan: `kitty`, `sixel` tai `none` kuvan tavujen näyttämiseksi. Ilman sitä pääteltä kysytään |
| `--no-dim-modal` | Jättää valintaikkunan taustalla olevan täysvärisenä himmennyksen sijaan; `--dim-modal` kytkee sen takaisin päälle |

[Näppäimet ja värit](customizing.md#värit) kertoo teemoista lisää.

## Kieli ja suunta

| Valitsin | Toiminto |
|---|---|
| `--language CODE` | Otsikoiden ja viestien kieli, kuten `lv`, `ru`, `ja` tai `en`. Ilman sitä käytetään asetusten *Kieli*-arvoa, muuten `$LANG`-arvoa |
| `--direction auto` | Peilaa näytön, kun kieli kirjoitetaan oikealta vasemmalle, kuten heprea tai arabia. Ilman valitsinta käytetään asetusten *Tekstin suunta* -arvoa, joka alkaa tällä |
| `--direction rtl` | Peilaa näytön kielestä riippumatta, jotta se luetaan oikealta vasemmalle |
| `--direction ltr` | Ei koskaan peilaa näyttöä |
| `--bidi app` | Navigator asettelee oikealta vasemmalle kirjoitettavan tekstin itse ennen sen lähettämistä. Ilman valitsinta pääte tunnistetaan ja oikea tapa valitaan |
| `--bidi words` | Jokainen oikealta vasemmalle kirjoitettava sana lähetetään käännettynä päätteelle, kuten kittylle, joka kääntää sen takaisin |

Samat valinnat ovat asetusten [Käyttöliittymä](settings.md#käyttöliittymä)-sivulla.

## Kun jokin menee pieleen

| Valitsin | Toiminto |
|---|---|
| `--on-error dialog` | Odottamaton virhe näyttää ikkunan tietoineen, ja voit jatkaa |
| `--on-error crash` | Odottamaton virhe lopettaa Navigatorin ja tulostaa tiedot |

Kummassakin tapauksessa virhe lisätään tiedostoon `errors.log` tietokannan viereen: hakemistoon `~/.local/state/navigator` tai
`--database`-valitsimen nimeämään hakemistoon. Asetusten [Järjestelmä](settings.md#järjestelmä)-sivulla on sama valinta.

## Navigatorin sisällä

Kun kirjoitat `nav` Navigatorin omalle komentoriville, toista kopiota ei käynnistetä: se kertoo, että Navigator on jo
käynnissä ja että `Ctrl+O` palaa siihen.
