# Konteýnerler we Android

Konteýnerler we Android plagini işleýän Docker ýa-da Podman konteýneriniň içindäki ýa-da Android telefonyndaky
ýa-da planşetindäki faýllary panelde açýar: olary gözden geçiriň, görüň we redaktirläň, `F5` bilen faýllary içine
we daşyna göçüriň. Ol şol ýerde gabyk hem açýar. Her ädim buýruk işledýär: `docker exec`, `podman exec` ýa-da
`adb shell`, şonuň üçin şol buýruk gurnalan bolmaly. Buýrugy ýok element çal reňkde görkezilýär, onuň maslahaty
bolsa näme gurnamalydygyny aýdýar.

## Konteýneri ýa-da enjamy açmak

`Gurallar > Baglanyşyk > Docker konteýneri...`, *Podman konteýneri...* ýa-da *Android enjamy (adb)...* (olar
`Alt+F1`/`Alt+F2` penjiresinde *Baglanyşyk* bölüminiň aşagynda hem bar) beýleki protokollaryňky ýaly baglanyşyk
dolandyryjysyny açýar. Saklanan baglanyşyklaryňyzyň aşagynda ol häzir bar zatlary sanawlaýar: işleýän konteýnerleri
öz şekilleri bilen ýa-da birikdirilen enjamlary öz modelleri bilen. Birini saýlaň we *Birikmek* düwmesine basyň.
`Ctrl+R` sanawy täzeden okaýar, *Täze* bolsa saýlananyny saklanan baglanyşyk edip goýýar.

| Setir | Näme |
|---|---|
| *Konteýner* | Konteýneriň ady ýa-da ID-si |
| *Ulanyjy* | Konteýneriň içinde kim hökmünde işletmeli (`exec -u`). Boş bolsa, konteýneriň öz ulanyjysy |
| *Seriýa belgisi* | Enjamyň seriýa belgisi, `adb devices` ony nähili sanawlaýan bolsa şeýle. Tordaky enjamyň porty hem bolýar |
| *Bukja* | Panel nireden başlaýar. Boş bolsa, konteýneriň iş bukjasy ýa-da enjamda `/sdcard` |

Buýruk setirinden: `nav docker://web/srv`, `nav podman://box/` ýa-da `nav adb://R58M123ABC/sdcard/DCIM`.

Enjamda USB arkaly düzediş (USB debugging) açyk we bu kompýuter üçin rugsat berlen bolmaly. Entek rugsat bermedik
enjam *unauthorized* diýip sanawlanýar; enjamda rugsat beriň, soňra täzeden synanyşyň.

## Näme işleýär

Görmek, redaktirlemek, içine we daşyna göçürmek, bukja döretmek, adyny üýtgetmek, pozmak, atributlar we
baglanyşyklar serwerdäki ýaly hemmesi işleýär. Faýllaryny okamak üçin konteýnerde gabyk (`sh`) we adaty gurallar
(`ls`, `stat`, `cat`) bolmaly; olarsyz gurlan konteýneri açyp bolmaýar, Navigator muny aýdýar. Görkezilip durka
duran konteýner birikmäni ýapýar we panel diske yzyna gaýdýar.

## Şol ýerde gabyk

`Gurallar > Uzak gabyk > Docker konteýneri...`, *Podman konteýneri...* ýa-da *Android enjamy (adb)...* şol bir
baglanyşyk dolandyryjysynda ýer saýlaýar we şol ýerde penjirede gabyk açýar: ulanyjynyň giriş gabygy bilen
`docker exec -it` ýa-da `adb shell`, saýlanan bukjada. Gabyk gutaranda penjire ýapylýar, buýrugyň özi şowsuz
bolanda bolsa sebäbini okap bilmegiňiz üçin açyk galýar.
