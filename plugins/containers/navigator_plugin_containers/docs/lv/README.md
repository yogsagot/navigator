# Konteineri un Android

Spraudnis „Konteineri un Android” atver panelī failus, kas atrodas strādājošā Docker vai Podman konteinerā vai
Android tālrunī vai planšetdatorā: tos var pārlūkot, skatīt un rediģēt, kā arī kopēt failus turp un atpakaļ ar `F5`.
Tas atver arī čaulu tur. Katrs solis palaiž komandu: `docker exec`, `podman exec` vai `adb shell`, tāpēc komandai
jābūt instalētai. Ieraksts, kura komandas nav, ir pelēks, un tā uzvedne pasaka, ko instalēt.

## Konteinera vai ierīces atvēršana

`Rīki > Savienojumi > Docker konteiners...`, *Podman konteiners...* vai *Android ierīce (adb)...* (arī daļā
*Savienojumi* lodziņā `Alt+F1`/`Alt+F2`) atver savienojumu pārvaldnieku tādu pašu kā citiem protokoliem. Zem jūsu
saglabātajiem savienojumiem tas uzskaita to, kas tur ir pašlaik: strādājošos konteinerus ar to attēliem vai
pievienotās ierīces ar to modeļiem. Izvēlieties vienu un nospiediet *Savienot*. `Ctrl+R` nolasa sarakstu vēlreiz, un
*Jauns* patur izvēlēto kā saglabātu savienojumu.

| Rinda | Kas tā ir |
|---|---|
| *Konteiners* | Konteinera nosaukums vai ID |
| *Lietotājs* | Kā kurš lietotājs darboties konteinerā (`exec -u`). Tukšs nozīmē paša konteinera lietotāju |
| *Sērijas numurs* | Ierīces sērijas numurs, kā to uzskaita `adb devices`. Tīklā esošai ierīcei ir arī ports |
| *Direktorija* | Kur panelis sāk. Tukšs nozīmē konteinera darba direktoriju vai `/sdcard` ierīcē |

No komandrindas: `nav docker://web/srv`, `nav podman://box/` vai `nav adb://R58M123ABC/sdcard/DCIM`.

Ierīcē jābūt ieslēgtai USB atkļūdošanai un atļautai šim datoram. Ierīce, kas to vēl nav atļāvusi, ir uzskaitīta kā
*unauthorized*; atļaujiet to ierīcē un mēģiniet vēlreiz.

## Kas darbojas

Skatīšana, rediģēšana, kopēšana turp un atpakaļ, direktoriju veidošana, pārdēvēšana, dzēšana, atribūti un saites
darbojas tāpat kā serverī. Lai konteinera failus varētu nolasīt, tajā vajag čaulu (`sh`) un parastos rīkus (`ls`,
`stat`, `cat`); konteineru, kas būvēts bez tiem, nevar atvērt, un Navigator to pasaka. Ja konteiners apstājas, kamēr
tas ir redzams, savienojums tiek aizvērts un panelis atgriežas uz disku.

## Čaula tur

`Rīki > Attālā čaula > Docker konteiners...`, *Podman konteiners...* vai *Android ierīce (adb)...* izvēlas vietu tajā
pašā savienojumu pārvaldniekā un atver tur čaulu logā: `docker exec -it` ar lietotāja pieteikšanās čaulu vai
`adb shell`, izvēlētajā direktorijā. Logs aizveras, kad čaula beidzas, un paliek, ja pati komanda neizdevās, lai
varētu izlasīt, kāpēc.
