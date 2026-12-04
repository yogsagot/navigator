# Vende të tjera përveç diskut

Një panel mund të shfaqë më shumë se dosjet e diskut tuaj. Kudo që është, skedarët shikohen, redaktohen, kopjohen dhe
fshihen në të njëjtën mënyrë.

## Arkivat

`Enter` mbi një arkiv, si një skedar zip ose tar, hyn brenda tij sikur të ishte një dosje. Kopjoni skedarë prej tij,
ose në të, me `F5`. [Arkivat](archives.md) trajton krijimin dhe nxjerrjen.

## Serverët, kontejnerët dhe pajisjet

*Mjetet > Lidhje* hap një panel në një makinë ose shërbim tjetër. Çdo zë mban një listë të lidhjeve që keni bërë, për
t'u lidhur sërish; [Lidhjet](connections.md) përshkruan kutinë e tij.

| Zëri | Çfarë arrin |
|---|---|
| *SSH (SFTP)*, `Alt+F11` | Një server nëpërmjet SSH |
| *FTP* | Një server FTP ose FTPS |
| *SMB* | Një ndarje Windows |
| *S3* | Një kovë në S3 ose në një shërbim të përputhshëm |
| *Kontejner Docker*, *Kontejner Podman* | Skedarët brenda një kontejneri që po ekzekutohet |
| *Pajisje Android* | Një telefon ose tablet, nëpërmjet `adb` |
| *E largët rclone* | Çdo e largët e caktuar në `rclone`, si Google Drive ose Dropbox |
| *Lidhje GVfs/KIO* | Çfarë arrin desktopi, si një telefon nëpërmjet MTP ose një server WebDAV |

Një zë është gri kur programi që i duhet nuk është i instaluar; këshilla e tij emërton programin.

Mund të shkruani edhe një adresë kur kërkohet një dosje, si `sftp://user@host/dir` ose `smb://host/share`.

*Mjetet > Guaskë e largët* hap një guaskë në server, në kontejner ose në pajisje. *Mjetet > Shkëputu*, `Alt+H`,
mbyll një lidhje; një panel që e shfaqte kthehet te disku.

## Vëllimet

*Disku > Vëllimet* liston disqet dhe median e heqshme, dhe i monton, çmonton dhe nxjerr.

![Dritarja Vëllimet: tri vëllime me llojin e tyre, sa plot janë, dhe hapësirën e lirë e madhësinë](shots/volumes.svg)

### Imazhet e diskut

`Enter` mbi një imazh disku, një skedar `.iso` ose `.img`, ose *Disku > Monto imazhin* me kursorin mbi të, e monton
vetëm për lexim dhe e hap në panel. *Disku > Çmonto imazhin*, brenda imazhit ose mbi të, e çmonton sërish dhe i kthen
panelet që ishin brenda tij te skedari i imazhit. Kjo kërkon udisks2, që e ekzekutojnë shumica e desktopeve; *ENTER
monton imazhet e diskut* në faqen [Panelet e skedarëve](settings.md#panelet-e-skedarëve) të cilësimeve e fik pjesën e `Enter`.

## Koshi

![Koshi në një panel: një dosje dhe katër skedarë që u fshinë, dhe nga erdhi ai nën kursor dhe kur u fshi](shots/trash.svg)

`F8` i zhvendos skedarët në disk te Koshi në vend që t'i fshijë, kur *F8 çon në kosh* është e shënuar në faqen
[Panelet e skedarëve](settings.md#panelet-e-skedarëve) të cilësimeve. Kutia [Fshirje](file-operations.md#fshi) ka atëherë
*Në kosh* të shënuar; hiqni shënimin për t'i fshirë skedarët përgjithmonë. [Zhbëj](file-operations.md#zhbëj),
`Ctrl+Z`, e kthen mbrapsht zhvendosjen e fundit te koshi.

*Disku > Koshi*, ose një klikim i dyfishtë mbi shportën, shfaq skedarët e koshit në panelin aktiv. Rreshti nën panel
tregon nga erdhi skedari nën kursor dhe kur u fshi.

- *Skedari > Rikthe nga koshi* i kthen skedarët e zgjedhur aty nga erdhën.
- `F8` aty i fshin përgjithmonë.
- `F5` i kopjon jashtë, si nga çdo dosje.

*Disku > Zbraz koshin* fshin çdo gjë në koshi përgjithmonë, pasi pyet.

## Faqerojtësit

`Alt+F1` dhe `Alt+F2` hapin një listë dosjesh faqerojtës për panelin e majtë dhe të djathtë, dhe `Alt+C` për
panelin aktiv. [Faqerojtësit](bookmarks.md) ka tastet e listës.
