# Konteineri i Android

Konteineru i Android spraudnis attaisa panelī failus, kas ir struoduojūšā Docker voi Podman konteinerī voi Android
tālrunī voi planšetē: jūs var puorlyukuot, apsavērt i redigēt, i kopēt failus turp i atpakaļ ar `F5`. Tys attaisa ari
čaulu tur. Kotrs sūļs palaiž komandu: `docker exec`, `podman exec` voi `adb shell`, tod komandai ir juobyun
instalātai. Īraksts, kura komandys nav, ir pelēks, i juo padūms pasaka, kū vajag instalēt.

## Konteinera voi īreices attaiseišona

`Reiki > Savīnuojumi > Docker konteiners...`, *Podman konteiners...* voi *Android īreice (adb)...* (ari daļā
*Savīnuojumi* lūgā `Alt+F1`/`Alt+F2`) attaisa savīnuojumu puorvaldnīku taidu pošu kai cytim protokolim. Zam jiusu
saglobuotajim savīnuojumim jis puorskaita tū, kas tur ir itūšaļt: struoduojūšus konteinerus ar jūs attālim voi
pīslāgtuos īreices ar jūs modeļim. Izavielejit vīnu i spīdit *Savīnuot*. `Ctrl+R` vēļreiz nūlasa sarokstu, i
*Jauns* patur izavielātū kai saglobuotu savīnuojumu.

| Rinda | Kas tys ir |
|---|---|
| *Konteiners* | Konteinera vuords voi ID |
| *Lītuotuojs* | Kai kurs lītuotuojs dorbuotīs konteinerī (`exec -u`). Tukšs nūzeimoj paša konteinera lītuotuoju |
| *Serejis numers* | Īreices serejis numers, kai tū puorskaita `adb devices`. Teiklā asūšai īreicei ir ari ports |
| *Direktoreja* | Kur paneļs suok. Tukšs nūzeimoj konteinera dorba direktoreju voi `/sdcard` īreicē |

Nu komandrindys: `nav docker://web/srv`, `nav podman://box/` voi `nav adb://R58M123ABC/sdcard/DCIM`.

Īreicē ir juobyun īslēgtai USB atkļūdovuošonai i atļautai itam datoram. Īreice, kura tū vēļ nav atļuovuse, ir
puorskaiteita kai *unauthorized*; atļaunit tū īreicē i paraugit vēļreiz.

## Kas dorbojās

Apsavieršona, redigēšona, kopēšona turp i atpakaļ, direktoreju taiseišona, puorsaukšona, dzēšona, atributi i saitis
dorbojās tai pat kai serverī. Kab konteinera failus varātu nūlaseit, tymā vajag čaulys (`sh`) i parostūs reiku (`ls`,
`stat`, `cat`); konteinera, kurs bjūvāts bez jūs, navar attaiseit, i Navigator tū pasaka. Jo konteiners apsastuoj,
kamār tys ir redzams, savīnuojums teik aiztaiseits i paneļs atsagrīž iz disku.

## Čaula tur

`Reiki > Attuoluo čaula > Docker konteiners...`, *Podman konteiners...* voi *Android īreice (adb)...* izavielej vītu
tymā pošā savīnuojumu puorvaldnīkā i attaisa tur čaulu lūgā: `docker exec -it` ar lītuotuoja pīsaslēgšonys čaulu voi
`adb shell`, izavielātajā direktorejā. Lūgs aiztaisuos, kod čaula beidzās, i palik, jo pate komanda naizadeve, kab
varātu izlaseit, kuo deļ.
