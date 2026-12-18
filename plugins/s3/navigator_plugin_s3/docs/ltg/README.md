# Amazon S3

S3 spraudnis attaisa panelī kausus (buckets): Amazon S3 voi jebkurā pakolpuojumā, kurs runoj juo protokolā,
pīvadumam, MinIO, Ceph, Cloudflare R2, Backblaze B2, Wasabi voi DigitalOcean Spaces. Jūs var puorlyukuot, failus
apsavērt i redigēt, i kopēt failus turp i atpakaļ ar `F5`. Vajag Python pakūtnis `boto3`, kū atnas spraudņa
instalēšona.

## Kausa attaiseišona

`Reiki > Savīnuojumi > S3 (Amazon S3)...` (voi *S3* daļā *Savīnuojumi* lūgā `Alt+F1`/`Alt+F2`) attaisa savīnuojumu
puorvaldnīku taidu pošu kai cytim protokolim (Paleiga lopa *Savīnuojumi*), ar šom rindom:

| Rinda | Kas tei ir |
|---|---|
| *Golapunkts* | Pakolpuojuma adress. Jauns savīnuojums suok ar Amazon adresi `s3.amazonaws.com`; dar ari regionala, pīvadumam, `s3.eu-west-1.amazonaws.com`. Jebkura cyta adress, pīvadumam, `minio.lan:9000`, ir atsevišks pakolpuojums |
| *Pīkļuvis atslāga* | Kas jūs asat. Tukša lītoj jau īstateitūs AWS akreditacejis datus (vidi, `~/.aws`, instancis lūmu); `~/.aws` profila vuords lītoj itū profilu; jebkas cyts ir pīkļuvis atslāgys ID, i juos slapanuo atslāga teik vaicuota kai parole |
| *Kauss/dir.* | Kauss i direktoreja tymā, kur panels suok. Tukšs puorskaita kausus |
| *Šifrēt ar TLS (HTTPS)* | Atzeimuots, pakolpuojumu sasnādz car HTTPS (`s3://`); naatzeimuots, car vīnkuoršu HTTP (`s3+http://`), kai tys bīži ir ar MinIO blokus datorā |

Slapanū atslāgu var glabuot dorbavērsmys atslāgu saiškī, kod jei teik vaicuota; nikur cytur jei natiek īraksteita.

Nu komandrindys: `nav s3://s3.amazonaws.com/bucket/dir` voi `nav s3+http://KEY@minio.lan:9000/bucket`.

## Kas teik paruodeits

Saknē ir puorskaiteiti konta kausi. Atslāga, kurai nav atļauts jūs puorskaiteit, tūmār var attaiseit kausu piec
vuorda. Kausa īškīnē direktorejis ir objektu prefiksi da `/`.

- Fails, jū īkopejūt, teik augšuplādēts vasals: lels fails teik syuteits pa daļom, kamār jū lasa.
- Faila puorsaukšona jū nūkopej serverī i izdzēš originalu. Direktoreja teik nūkopēta i piec tam izdzāsta.
- Objektim nav īstotamu atļuoju, saiminīku voi saišu, i jūs laiks ir augšuplādis laiks.

## Kod tys naizadūd

Golapunkts, kuru navar sasnēgt, aiztaisa savīnuojumu, i panels atsagrīž iz disku. Napareiza slapanuo atslāga teik
vaicuota vēļreiz. Ka akreditacejis datu nav vyspuor, Navigator aicynoj nūruodeit pīkļuvis atslāgu voi īstateit jū
`~/.aws`.
