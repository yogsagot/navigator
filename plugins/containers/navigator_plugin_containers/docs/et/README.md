# Konteinerid ja Android

Plugin Konteinerid ja Android avab paneelil töötava Dockeri või Podmani konteineri või Androidi telefoni või tahvelarvuti failid: saate neid sirvida, vaadata ja redigeerida ning kopeerida faile sinna ja sealt klahviga `F5`. See avab seal ka shelli. Iga samm käivitab käsu: `docker exec`, `podman exec` või `adb shell`, nii et käsk peab olema paigaldatud. Kirje, mille käsk puudub, on hall ja selle kohtspikker ütleb, mida paigaldada.

## Konteineri või seadme avamine

`Tööriistad > Ühendus > Dockeri konteiner...`, *Podmani konteiner...* või *Androidi seade (adb)...* (ka `Alt+F1`/`Alt+F2` loendi osas *Ühendus*) avab ühenduste halduri nagu teistel protokollidel. Teie salvestatud ühenduste all loetleb see, mis seal praegu on: töötavad konteinerid koos nende tõmmistega või ühendatud seadmed koos nende mudelitega. Valige üks ja vajutage *Ühenda*. `Ctrl+R` loeb loendi uuesti ja *Uus* jätab valitu salvestatud ühendusena alles.

| Rida | Mis see on |
|---|---|
| *Konteiner* | Konteineri nimi või ID |
| *Kasutaja* | Kellena konteineri sees käivitada (`exec -u`). Tühi tähendab konteineri enda kasutajat |
| *Seerianumber* | Seadme seerianumber, nagu `adb devices` selle loetleb. Võrgus oleval seadmel on juures ka port |
| *Kataloog* | Kust paneel alustab. Tühi tähendab konteineri töökataloogi või seadmel `/sdcard` |

Käsurealt: `nav docker://web/srv`, `nav podman://box/` või `nav adb://R58M123ABC/sdcard/DCIM`.

Seadmes peab olema USB-silumine sisse lülitatud ja selle arvuti jaoks lubatud. Seade, mis pole seda veel lubanud, on loetletud olekuga *unauthorized*; lubage see seadmes ja proovige uuesti.

## Mis töötab

Vaatamine, redigeerimine, sisse ja välja kopeerimine, kataloogide loomine, ümbernimetamine, kustutamine, atribuudid ja lingid töötavad kõik nagu serveris. Konteiner vajab oma failide lugemiseks shelli (`sh`) ja tavalisi tööriistu (`ls`, `stat`, `cat`); ilma nendeta ehitatud konteinerit ei saa avada, ja Navigator ütleb seda. Kui konteiner peatub ajal, mil seda näidatakse, suletakse ühendus ja paneel läheb tagasi kettale.

## Shell seal

`Tööriistad > Kaugkest > Dockeri konteiner...`, *Podmani konteiner...* või *Androidi seade (adb)...* valib koha samas ühenduste halduris ja avab seal aknas shelli: `docker exec -it` kasutaja sisselogimisshelliga või `adb shell`, valitud kataloogis. Aken sulgub, kui shell lõpeb, ja jääb alles, kui käsk ise ebaõnnestus, et saaksite lugeda, miks.
