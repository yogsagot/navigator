# FTP

FTP spraudnis atver panelī FTP vai FTPS servera failus: tos var pārlūkot, skatīt un rediģēt, kā arī kopēt failus
turp un atpakaļ ar `F5`. Tam nekas nav jāinstalē: FTP ir daļa no Python.

## Servera atvēršana

`Rīki > Savienojumi > FTP...` (vai *FTP* daļā *Savienojumi* lodziņā `Alt+F1`/`Alt+F2`) atver savienojumu
pārvaldnieku tādu pašu kā citiem protokoliem (palīdzības lapa *Savienojumi*), ar vienu rindu vairāk:

- *Šifrēt ar TLS (FTPS)*: atzīmēts, sesija un dati iet caur TLS (`ftps://`); neatzīmēts, vienkāršs FTP
  (`ftp://`). Jauns savienojums sākas neatzīmēts.

Ja *Lietotājs* atstāts tukšs, pieslēdzas anonīmi (anonymous). Parole tiek prasīta, kad serveris to vēlas, un to var
glabāt darbvirsmas atslēgu saišķī.

No komandrindas: `nav ftp://user@host/dir` vai `nav ftps://host/`.

## Kas darbojas

Saraksta nolasīšana, skatīšana, rediģēšana, kopēšana turp un atpakaļ, direktoriju veidošana, pārdēvēšana, dzēšana un
atļauju maiņa darbojas kā uz diska. Serveris, kas uzskaita savus failus ar `MLSD`, dod to precīzos laikus; vecāka
servera `LIST` tiek nolasīts tik labi, cik iespējams. Savienojums, ko serveris pārtrauc, tiek izveidots no jauna.
