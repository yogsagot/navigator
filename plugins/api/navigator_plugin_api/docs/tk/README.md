# API müşderisi

![API müşderisindäki sorag: usul we URL, gurşaw, soragyň sahypalary we yzyna gelen JSON](shots/api-request.svg)

API müşderisi HTTP soraglaryny iberýär we yzyna näme gelenini görkezýär, Postman we Bruno ýaly. Soraglary Bruno ýaly
saklaýar: **ýygyndy** içinde `bruno.json` faýly bolan bukjadyr, her sorag bolsa onuň içindäki `.bru` tekst faýlydyr,
şonuň üçin ýygyndyny panelde gözden geçirip, git-de saklap we Bruno-da hem açyp bolýar.

`.bru` faýlynda `Enter` soragy öz penjiresinde açýar. Galanlary *Gurallar > Plaginler > API müşderisi* içinde:

| Bölüm | Näme edýär |
|---|---|
| *Täze sorag...* | Paneliň bukjasynda sorag, ady penjirede berilýär. Hiç bir ýygyndyda bolmadyk bukja ýygyndy edilýär |
| *cURL import etmek...* | Goýlan `curl` buýrugy, täze sorag hökmünde açylýar |
| *Postman import etmek...* | Postman ýygyndysy (v2.1), paneliň bukjasynyň täze bukjasynda ýygyndy edilýär |
| *OpenAPI import etmek...* | OpenAPI 3 resminamasy (JSON ýa-da YAML) ýygyndy edilýär: her amal üçin sorag, her teg üçin bukja, her serwer üçin gurşaw |
| *Gurşawlar...* | Paneliň durýan ýygyndysynyň gurşawlary |
| *Taryh...* | Iberilenler, iň tazesi birinji |

## Sorag penjiresi

Ýokarky setirde usul, URL we *Ibermek* durýar; onuň aşagyndaky setirde soragyň `{{variables}}` doldurylýan
**gurşawy**. Olaryň aşagynda soragyň sahypalary:

- *Parametrler*: sorag setiri (query). Ol URL-e eýerýär, URL hem oňa.
- *Sözbaşylar*: soragyň öz sözbaşylary. Onuň bukjalarynyň we ýygyndynyň sözbaşylary (`folder.bru`,
  `collection.bru`) iberilende goşulýar, soragyň öz sözbaşylary üstün çykýar.
- *Mazmun*: onuň görnüşi -- ýok, JSON, tekst, XML, URL-kodlanan forma ýa-da multipart forma -- we onuň teksti,
  redaktorda, ýa-da onuň meýdanlary. Bahasy `@file(path)` bolan multipart meýdan şol faýly iberýär.
- *Tanamak*: ýok, *inherit* (bukjanyňky ýa-da ýygyndynyňky), Basic, Bearer, sözbaşyda ýa-da sorag setirinde API
  açary, ýa-da OAuth2 client credentials -- onuň tokeni bir gezek alynýar we möhleti gutarýança saklanýar.
- *Üýtgeýänler*: soragyň öz üýtgeýänleri.

Setirler sahypasynda `Ins` setir goşýar, `Enter` ony redaktirleýär, `Del` pozýar, `Space` bolsa ony iberilýän we
saklanýan, ýöne iberilmeýän ýagdaýlaryň arasynda çalyşýar, sanawyň ýanyndaky düwmeler ýaly.

Sahypalaryň aşagynda yzyna gelen: ýagdaýy, geçen wagt we ölçegi, soňra mazmuny -- JSON yzyna süýşürilen we reňkli,
Markdown we HTML `F3` görkezişi ýaly -- we sözbaşylar. Hiç zat bellemeýän üýtgeýäniň ady gurşawyň ýanynda
görkezilýär we ýazylyşy ýaly iberilýär.

| Düwme | Näme edýär |
|---|---|
| `Ctrl+Enter` | Soragy iberýär. *Sorag > Duruzmak* ony duruzýar |
| `F2` | Soragy öz `.bru` faýlyna ýazýar. Hiç haçan ýazylmadyk sorag at soraýar |
| `F3` | Jogabyň mazmuny görüji penjirede |
| `Shift+F3` | JSON mazmuny `F3`-iň maglumat agajy hökmünde |
| `Shift+F2` | Jogabyň mazmunyny faýla ýazýar |

*Sorag > cURL hökmünde göçürmek* soragy iş stolunyň buferine `curl` buýrugy hökmünde goýýar, üýtgeýänleri
doldurylan we tanamagy goşulan. Ýazmak penjiräniň görkezmeýän zadyny hem saklaýar: Bruno-da döredilen ýygyndy öz
skriptlerini we synaglaryny saklaýar, olary API müşderisi işletmeýär.

## Üýtgeýänler we gurşawlar

URL-däki, sözbaşydaky, meýdandaky ýa-da mazmundaky `{{name}}` sorag iberilende şulardan ony bellän birinjisinden
doldurylýar: soragyň öz üýtgeýänleri, onuň bukjalarynyňky (iň ýakyny birinji), saýlanan gurşaw, soňra ýygyndynyň
özüniňki. `{{process.env.NAME}}` `bruno.json`-yň ýanyndaky `.env` faýlyny, soňra Navigator-yň öz gurşawyny okaýar.

*Gurşawlar...* ýygyndynyň gurşawlaryny (`environments/NAME.bru`) we her biriniň üýtgeýänlerini sanaýar. *Gizlin*
diýlip bellenen üýtgeýän bahasyny faýlda däl, iş stolunyň açarlar toplumynda saklaýar: faýl diňe onuň adyny
agzaýar, şonuň üçin ýygyndyny parollarsyz we tokenlersiz paýlaşyp bolýar. Açarlar toplumy ýok bolsa, gizlin bahany
şol at bilen `.env` faýlyna ýazyň.

## Taryh

Iberilen her sorag alan jogaby bilen saklanýar. *Taryh...* olary sanaýar; süzgüç diňe oňa ýazylan zady saklaýan
setirleri galdyrýar. `Enter` soragy iberilişi ýaly, ýazylmadyk, jogaby bilen açýar; `F3` jogaby görkezýär; `Del`
ýazgyny pozýar. *Parametrler > Sazlamalar*-yň *Başlamak* sahypasyndaky *Taryhy arassalamak* ony Navigator-yň öz
taryhlary ýaly her başlanda boşadýar.

## Panellerde

*Usul* sütüni, *Sütünleri sazlamak* içinde bellenende, her soragyň usulyny adynyň ýanynda görkezýär. `.bru`
faýlynda sag basyş *API müşderisinde açmak* we *cURL hökmünde göçürmek* hödürleýär, sorag ýazylyşy ýaly.

## Sazlamalar

*Parametrler > Sazlamalar > API müşderisi* içinde garaşmak wagty, gönükdirmelere eýerilýärmi we sertifikatlar
barlanýarmy, okalýan iň uly jogap mazmuny, taryhyň näçe sorag saklaýandygy we `.bru` faýlynda `Enter` ony şu ýerde
açýarmy bar. Plagine `httpx` gerek; onsuz hiç zat iberilmeýär we sorag penjiresi näme gurnamalydygyny aýdýar.
