# rclone

Shtojca rclone hap në një panel çdo hapësirë të largët që njeh `rclone` -- Google Drive, OneDrive, Dropbox, Box,
pCloud, Mega, Backblaze B2, një server WebDAV dhe rreth shtatëdhjetë të tjera: mund t'i shfletoni, të shfaqni dhe të
redaktoni skedarë, dhe me `F5` t'i kopjoni brenda e jashtë. Ajo ka nevojë për komandën `rclone`; pa të zëri i saj
është gri.

## Hapja e një hapësire të largët

`Mjetet > Lidhje > E largët rclone...` (ose *E largët rclone* nën *Lidhja* në listën `Alt+F1`/`Alt+F2`) hap një
menaxher lidhjesh si ai i protokolleve të tjera (faqja *Lidhjet* e Ndihmës). Poshtë lidhjeve tuaja të ruajtura ai
liston çdo hapësirë të largët që ka konfiguruar `rclone config`, me llojin e saj; zgjidhni njërën dhe shtypni
*Lidhu*. `Ctrl+R` e lexon listën përsëri.

- *E largët* është emri i hapësirës së largët, saktësisht siç e ka emërtuar `rclone config`.
- *Dosja* është vendi ku fillon paneli; bosh do të thotë rrënja e hapësirës.
- *Konfiguro...* nis `rclone config` në një dritare, për t'i konfiguruar, ndryshuar ose hequr hapësirat.

Një konfigurim rclone i mbajtur i enkriptuar e kërkon fjalëkalimin e vet një herë, dhe ai mund të ruhet në
mbajtësen e çelësave të desktopit.

Nga rreshti i komandave: `nav rclone://REMOTE/dir`.

## Çfarë funksionon

Listimi, shfaqja, redaktimi, kopjimi brenda e jashtë, krijimi i dosjeve, riemërtimi dhe fshirja funksionojnë si në
disk, për aq sa e lejon shërbimi: një hapësirë që nuk mund të riemërtojë një dosje e kopjon atë dhe fshin origjinalin.
