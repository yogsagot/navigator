# Kohad peale ketta

Paneel võib näidata rohkemat kui teie ketta katalooge. Kus iganes see on, vaadatakse, redigeeritakse, kopeeritakse
ja kustutatakse faile samamoodi.

## Arhiivid

`Enter` arhiivil, näiteks zip- või tar-failil, siseneb sellesse, nagu oleks see kataloog. Kopeerige faile sealt
välja või sinna sisse klahviga `F5`. [Arhiivid](archives.md) käsitleb loomist ja lahtipakkimist.

## Serverid, konteinerid ja seadmed

*Tööriistad > Ühendus* avab paneeli teisel masinal või teenusel. Iga kirje hoiab loendit tehtud ühendustest, et
uuesti ühendada; selle kasti kirjeldab [Ühendused](connections.md).

| Kirje | Mida see ulatab |
|---|---|
| *SSH (SFTP)*, `Alt+F11` | Server SSH kaudu |
| *FTP* | FTP- või FTPS-server |
| *SMB* | Windowsi jagatud kaust |
| *S3* | Ämber S3-s või ühilduvas teenuses |
| *Dockeri konteiner*, *Podmani konteiner* | Töötava konteineri failid |
| *Androidi seade* | Telefon või tahvelarvuti, `adb` kaudu |
| *rclone kaug* | Mis tahes kaug, mis on `rclone`-is seadistatud, näiteks Google Drive või Dropbox |
| *GVfs/KIO-ühendus* | Kõik, mida töölaud ulatab, näiteks telefon MTP kaudu või WebDAV-server |

Kirje on hall, kui selle vajalik programm pole paigaldatud; selle kohtspikker nimetab programmi.

Aadressi võib tippida ka sinna, kus küsitakse kataloogi, näiteks `sftp://user@host/dir` või
`smb://host/share`.

*Tööriistad > Kaugkest* avab shelli serveris, konteineris või seadmes. *Tööriistad > Katkesta ühendus*, `Alt+H`,
sulgeb ühenduse; paneel, mis seda näitas, läheb tagasi kettale.

## Köited

*Ketas > Köited* loetleb kettad ja irdkandjad ning haagib, lahutab ja väljastab need.

![Köidete aken: kolm köidet koos tüübi, täituvuse ning vaba ruumi ja suurusega](shots/volumes.svg)

### Kettatõmmised

`Enter` kettatõmmisel, failil `.iso` või `.img`, või *Ketas > Haagi tõmmis*, kui kursor on sellel, haagib selle
kirjutuskaitstuna ja avab paneelis. *Ketas > Lahuta tõmmis*, tõmmise sees või sellel, lahutab selle uuesti ja viib
tõmmise sees olnud paneelid tagasi tõmmisefaili juurde. See vajab udisks2, mida enamik töölaudu käitab; *ENTER
haagib kettatõmmiseid* seadete lehel [Failipaneelid](settings.md#failipaneelid) lülitab `Enter`-i osa välja.

## Prügikast

![Prügikast paneelis: kataloog ja neli kustutatud faili ning see, kust kursori all olev tuli ja millal see kustutati](shots/trash.svg)

`F8` teisaldab kettal olevad failid kustutamise asemel prügikasti, kui seadete lehel
[Failipaneelid](settings.md#failipaneelid) on märgitud *F8 teisaldab prügikasti*. Kasti [Kustuta](file-operations.md#kustutamine)
on siis märgitud *Teisalda prügikasti*; võtke märge ära, et failid päriselt kustutada.
[Tagasivõtmine](file-operations.md#tagasivõtmine), `Ctrl+Z`, võtab viimase prügikasti teisaldamise tagasi.

*Ketas > Prügikast* või topeltklõps prügikastil näitab prügikasti faile aktiivses paneelis. Rida paneeli all ütleb,
kust kursori all olev fail tuli ja millal see kustutati.

- *Fail > Taasta prügikastist* paneb valitud failid tagasi sinna, kust need tulid.
- `F8` seal kustutab need päriselt.
- `F5` kopeerib need välja, nagu mis tahes kataloogist.

*Ketas > Tühjenda prügikast* kustutab kõik prügikastis päriselt, pärast küsimist.

## Järjehoidjad

`Alt+F1` ja `Alt+F2` avavad järjehoidjatega kataloogide loendi vasaku ja parema paneeli jaoks ning `Alt+C`
aktiivse jaoks. [Järjehoidjad](bookmarks.md) annab loendi klahvid.
