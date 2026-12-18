# Sähköposti

mail-laajennus avaa sähköpostitiedostoja samaan tapaan kuin Navigator avaa zip-tiedoston: `Enter` `.eml`-tiedostolla (yksi viesti) tai `.mbox`-tiedostolla (monen viestin postilaatikko) menee sen sisään. Katso sisältöä `F3`:lla ja kopioi liitteitä toiseen paneeliin `F5`:llä. Sisällä ei voi muuttaa mitään.

## Mitä sisällä on

`.mbox` sisältää yhden hakemiston kutakin viestiä kohden, numeroituna siinä järjestyksessä kuin viestit ovat tiedostossa, päiväyksineen ja aiheineen: `12 2026-12-01 Marraskuun lasku`. `.eml` sisältää samat tiedostot suoraan.

| Tiedosto | Mikä se on |
|---|---|
| `message.txt` | Keneltä ja kenelle viesti on, päiväys ja aihe, sitten viestin teksti |
| `message.html` | Viestin HTML-versio, jos sillä on sellainen (`F3` näyttää sen muotoiltuna) |
| `message.eml` | Viesti sellaisena kuin se on tiedostossa, otsakkeineen kaikkineen |
| Kukin liite | Omalla nimellään. Kaksi samannimistä liitettä numeroidaan (`data (2).csv`); nimetön liite on nimeltään `attachment-N` |
| Edelleenlähetetty viesti | Nimellä `Subject.eml`, jonka sisään `Enter` vuorostaan menee |

## Muut sähköpostitiedostot

Sähköpostitiedosto, jolla ei ole kumpaakaan näistä päätteistä (Thunderbirdin `Inbox`, Maildirin yksittäinen tiedosto), avataan painamalla sen kohdalla `Ctrl+PgDn` (`Tiedosto > Arkisto > Avaa arkisto`).

Suuri postilaatikko luetaan kerran avattaessa edistymisikkunan alla, jonka `Esc` keskeyttää.

## Asetukset

`[plugin_mail] enter_opens_mail` tiedostossa `navigator.ini` (aluksi päällä): pois päältä `Enter` `.eml`- tai `.mbox`-tiedostolla avaa sen kuten minkä tahansa muun tiedoston, sähköpostiohjelmassasi; `Ctrl+PgDn` menee yhä sisään. Muutos tulee voimaan seuraavalla käynnistyskerralla.
