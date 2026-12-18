# PDF gurallary

PDF gurallary paneldäki saýlanan PDF faýllary bilen işleýär: bellenen faýllar ýa-da kursoryň astyndaky faýl. Olar
`Gurallar > Plaginler > PDF özgertmeleri` içinde; *Sahypalary öwürmek* we *Sahypalary çykarmak* PDF-iň sag düwme
menýusynda hem bar (*Plaginler* bölüminde).

Her täze faýl asyl faýlyň gapdalynda, şol bir bukjada döredilýär we bar bolan faýlyň üstüne hiç haçan ýazylmaýar:
eýýäm bar bolan ada san goşulýar, meselem `merged (2).pdf`. Ýeke-täk kadadan çykma *Asylnyň ornuna ýazmak* saýlanan
*Sahypalary öwürmek*. Faýl ýa doly ýazylýar, ýa-da asla ýazylmaýar, uzak dowam edýän amal bolsa öz ösüşini görkezýär
we ony togtadyp bolýar.

## Birleşdirmek

`Birleşdirmek...` saýlanan PDF-leriň (iki ýa-da has köp) sahypalaryny biri-biriniň yzyndan täze faýla goýýar. Dialog
penjiresi olary sahypalarynyň yzygiderli geljek tertibinde görkezýär: birini *Ýokary* we *Aşak* bilen süýşüriň we täze
faýla at beriň (ilki `merged.pdf`).

## Sahypalara bölmek

Saýlanan her PDF-iň her sahypasy aýratyn faýla öwrülýär: `report.pdf` faýlyndan `report-001.pdf`, `report-002.pdf`
we ş.m. döreýär.

## Sahypalary çykarmak

Haýsy sahypalary diýip soraýar, soňra olary ýazylan tertibinde, olaryň adyny göterýän täze faýla ýazýar:
`report-p1-3,5.pdf`. Sahypalar çap ediş dialogyndaky ýaly ýazylýar: `1-3, 5, 8-` diýmek 1-den 3-e çenli sahypalar,
5-nji sahypa we 8-nji sahypadan ahyryna çenli; `3,1` 3-nji sahypany 1-nji sahypadan öň goýýar.

## Sahypalary öwürmek

Haýsy sahypalary (ilki hemmesi) we haýsy ugra diýip soraýar: sagat dili ugrunda 90 dereje, 180 dereje ýa-da sagat
diline garşy 90 dereje. Netije `report-rotated.pdf` faýlyna, *Asylnyň ornuna ýazmak* bilen bolsa faýlyň öz üstüne
ýazylýar.

## Şifrlemek we şifrini açmak

`Şifrlemek...` paroly iki gezek soraýar we `report-encrypted.pdf` faýlyny ýazýar, ol açylanda şol paroly soraýar.
`cryptography` Python paketi gurnalan bolsa AES-256 ulanylýar; ol bolmasa, has gowşak RC4 ulanylýar we bu barada size
aýdylýar.

`Şifrini açmak...` saýlanan şifrlenen PDF-leriň parolyny soraýar we `report-decrypted.pdf` faýlyny parolsyz ýazýar.

Parol talap edýän PDF-i birleşdirip, bölüp, ondan sahypa çykaryp ýa-da öwrüp bolmaýar: ilki onuň şifrini açyň.
