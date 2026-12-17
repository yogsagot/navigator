# Varmuuskopiot

backups-laajennus avaa [restic](https://restic.net)- ja [BorgBackup](https://www.borgbackup.org)-säilöjä paneeliin.
Säilön tilannevedokset näytetään hakemistoina, ja kunkin sisällä on se, mitä se tallensi. `F3` näyttää tiedoston
sellaisena kuin se silloin oli, ja `F5` kopioi tiedostoja ja hakemistoja toiseen paneeliin: voit palauttaa vain
tarvitsemasi palauttamatta koko tilannevedosta. Säilössä ei voi muuttaa täältä mitään.

Laajennus ajaa itse `restic`- tai `borg`-komentoa, joten käyttämäsi työkalun on oltava asennettuna. Kun komento
puuttuu, sen valikkokohta on harmaana ja kertoo, mitä pitää asentaa.

## Säilön avaaminen

- `Työkalut > Yhteys > restic-säilö...` tai `borg-säilö...`, tai samat kohdat `Alt+F1`/`Alt+F2`-luettelon osassa
  *Yhteys*. Kirjoita säilö niin kuin antaisit sen työkalulle: hakemisto, kuten `/srv/backup`, tai etäsäilö, kuten
  `sftp:ann@nas:/srv/restic`, `s3:s3.amazonaws.com/bucket` tai `ssh://ann@nas/./borg`.
- Paneelissa säilön hakemiston kohdalla hiiren oikean painikkeen valikon *Laajennukset > Avaa varmuuskopiosäilönä*.

`Alt+H` (Katkaise yhteys) sulkee sen, kuten minkä tahansa yhteyden.

## Mitä näytetään

| Missä | Mitä |
|---|---|
| Juuri | restic: jokainen tilannevedos, nimettynä ottohetkensä ja lyhyen tunnisteensa mukaan (`2026-12-08_101500_ab12cd34`). borg: jokainen arkisto omalla nimellään |
| Tilannevedoksen sisällä | Sen tallentamat tiedostot ja hakemistot kokoineen, aikoineen ja oikeuksineen; linkit näyttävät, mihin ne osoittivat |

restic listaa yhden hakemiston kerrallaan, joten valtavakin tilannevedos aukeaa nopeasti. borg voi listata arkiston
vain kokonaan, joten ensimmäinen siirtyminen borg-arkistoon lukee kaikki sen tiedostonimet (kerran: luettelo
säilytetään). Suuren arkiston kanssa voi kestää hetki.

`F3` hakee ensin koko tiedoston, koska kumpikaan työkalu ei osaa lukea tiedostosta vain osaa.

## Salasanat

Kun säilö on salattu, Navigator kysyy sen salasanaa (borg kutsuu sitä salalauseeksi), ja *Tallenna avainnippuun*
säilyttää sen työpöydän avainnipussa. Se välitetään työkalulle sen ympäristön kautta (`RESTIC_PASSWORD`,
`BORG_PASSPHRASE`), ei koskaan komentorivillä, jonka muut ohjelmat voisivat nähdä.

Jos ympäristösi antaa jo työkalulle sen salasanan (`RESTIC_PASSWORD_FILE`, `RESTIC_PASSWORD_COMMAND`,
`BORG_PASSCOMMAND` ja vastaavat), mitään ei kysytä.

Laajennus lukee restic-säilöjä lukitsematta niitä (`--no-lock`), joten se voi selata niitä varmuuskopioinnin ollessa
käynnissä. borgin kohdalla käytetään 1.x-komentoriviä.
