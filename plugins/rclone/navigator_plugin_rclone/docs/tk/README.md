# rclone

rclone plagini `rclone` bilýän islendik uzak ammary panelde açýar -- Google Drive, OneDrive, Dropbox, Box, pCloud,
Mega, Backblaze B2, WebDAV serweri we ýene ýetmiş töweregi: olary gözden geçiriň, faýllary görüň we redaktirläň,
`F5` bilen içine we daşyna göçüriň. Oňa `rclone` buýrugy gerek; ol ýok bolsa, onuň elementi çal reňkde görkezilýär.

## Uzak ammary açmak

`Gurallar > Baglanyşyk > rclone uzak ammary...` (ýa-da `Alt+F1`/`Alt+F2` penjiresinde *Baglanyşyk* bölüminiň
aşagyndaky *rclone uzak ammary*) beýleki protokollaryňky ýaly baglanyşyk dolandyryjysyny açýar (Kömegiň
*Baglanyşyklar* sahypasy). Saklanan baglanyşyklaryňyzyň aşagynda ol `rclone config` sazlan ähli uzak ammarlary
görnüşi bilen sanawlaýar; birini saýlaň we *Birikmek* düwmesine basyň. `Ctrl+R` sanawy täzeden okaýar.

- *Uzak ammar* uzak ammaryň ady, edil `rclone config` ony nähili atlandyran bolsa, şonuň ýaly.
- *Bukja* panelin başlaýan ýeri; boş bolsa, uzak ammaryň köki.
- *Sazlamak...* uzak ammarlary sazlamak, üýtgetmek ýa-da aýyrmak üçin `rclone config`-i penjirede işledýär.

Şifrlenen görnüşde saklanýan rclone konfigurasiýasy parolyny bir gezek soraýar we ony iş stolunyň açarlar
toplumynda saklap bolýar.

Buýruk setirinden: `nav rclone://REMOTE/dir`.

## Näme işleýär

Sanawlamak, görmek, redaktirlemek, içine we daşyna göçürmek, bukja döretmek, adyny üýtgetmek we pozmak hyzmatyň
mümkinçilik berşi ýaly diskdäki ýaly işleýär: bukjanyň adyny üýtgedip bilmeýän uzak ammarda bukja göçürilýär we
asyl nusgasy pozulýar.
