# FTP

FTP spraudnis attaisa panelī FTP voi FTPS servera failus: jūs var puorlyukuot, apsavērt i redigēt, i kopēt failus
turp i atpakaļ ar `F5`. Nikuo nav vajadzeigs instalēt: FTP ir Python daļa.

## Servera attaiseišona

`Reiki > Savīnuojumi > FTP...` (voi *FTP* daļā *Savīnuojumi* lūgā `Alt+F1`/`Alt+F2`) attaisa savīnuojumu
puorvaldnīku taidu pošu kai cytim protokolim (Paleiga lopa *Savīnuojumi*), ar vīnu rindu vairuok:

- *Šifrēt ar TLS (FTPS)*: atzeimuots, seanss i dati īt car TLS (`ftps://`); naatzeimuots, vīnkuoršs FTP
  (`ftp://`). Jauns savīnuojums suok naatzeimuots.

Ka *Lītuotuojs* palikts tukšs, pīsaslēdz anonimi (anonymous). Parole teik vaicuota, kod servers jū grib, i jū var
glabuot dorbavērsmys atslāgu saiškī.

Nu komandrindys: `nav ftp://user@host/dir` voi `nav ftps://host/`.

## Kas dorbojās

Saroksta nūlaseišona, apsavieršona, redigēšona, kopēšona turp i atpakaļ, direktoreju taiseišona, puorsaukšona,
dzēšona i atļuoju maiņa dorbojās kai diskā. Servers, kurs sovus failus puorskaita ar `MLSD`, dūd jūs precizūs
laikus; vacuoka servera `LIST` teik nūlaseits, cik lobi var. Savīnuojums, kū servers puortrauc, teik taiseits nu
jauna.
