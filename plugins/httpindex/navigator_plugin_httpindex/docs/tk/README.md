# HTTP bukjalary

HTTP bukjalary plagini web serweriň bukja sanawyny panelde açýar: Apache, nginx, lighttpd, Caddy ýa-da
`python -m http.server` bir bukjadan ýasaýan sahypalary, meselem, bir distributiwiň aýnasy, gurluş serweriniň
ýüklemeleri ýa-da işdeşiňiziň paýlaşan bukjasy. Olaryň faýllary bukjanyň faýllary ýaly sanawlanýar. `F3` birini
görkezýär, `F5` faýllary beýleki panele göçürýär, `Enter` bolsa bukja girýär.

## Açmak

- `Gurallar > Baglanyşyk > HTTP bukja...` ýa-da `Alt+F1`/`Alt+F2` penjiresinde *Baglanyşyk* bölüminiň aşagyndaky
  *HTTP bukja...*: salgyny ýazyň, meselem, `https://mirror.example.org/pub/`.
- Başlanda buýruk setirinde: `nav https://mirror.example.org/pub/`.

`Alt+H` (Aýyrmak) ony islendik baglanyşyk ýaly ýapýar.

## Näme görkezilýär

Atlar sahypanyň salgylanmalaryndan alynýar: şol bukjadaky bir zada eltýän her salgylanma bir ýazgydyr, `/` bilen
gutarýany bolsa bukjadyr. Başga ýerlere eltýän salgylanmalar, sahypanyň tertiplemek salgylanmalary we onuň ene
bukjasy goşulmaýar. Wagt we ölçeg sahypanyň görkezişi ýalydyr. Köp serwer ölçegi tegelekleýär (`12K`), şonuň üçin
paneldäki ölçegler takmynan bolup biler; görlende ýa-da göçürilende ulanylýan ölçeg serweriň takyk ölçegidir.

Serwer rugsat berse, `F3` uly faýly bölekme-bölek okaýar, şonuň üçin uly faýl derrew açylýar. Bolmasa faýl ilki
doly alynýar. Hiç zat ýazyp bolmaýar: panele göçürmek, pozmak, adyny üýtgetmek we bukja döretmek elýeterli däl.

## Parollar

Parol soraýan serwer üçin salgyda ulanyjy ady bolmaly: `https://ann@files.example.org/private/`. Soňra Navigator
paroly soraýar, *Açarlar toplumyna ýazmak* bolsa ony iş stolunyň açarlar toplumynda saklaýar. Ol diňe şol serwere
iberilýär we serweriň gönükdirýän ýerine geçirilmeýär.

Parol gerek bolan islendik zat üçin `https://` salgylaryny saýlaň: `http://` arkaly parol şifrlenmezden geçýär.
