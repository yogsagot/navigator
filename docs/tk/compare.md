# Deňeşdirmek

## Bukjalary deňeşdirmek

*Panel > Bukjalary deňeşdirmek* iki paneliň faýllaryny ady boýunça deňeşdirýär.

![Bukjalary deňeşdirmek gutusy: nämäni deňeşdirmeli we tapawutly faýllar bilen näme etmeli](shots/compare-directories.svg)

- *Ölçegi deňeşdirmek*, *Wagty deňeşdirmek*, *Atributy deňeşdir* we *Mazmuny deňeşdirmek* şol bir atly iki faýlyň nämä görä şol bir hasaplanýandygyny saýlaýar. Diňe *Mazmuny deňeşdirmek* faýllary okaýar we has köp wagt alýar.
- *Saýlamak* her panelde beýleki tarapda jübüti ýok faýllary belleýär. Bellenen faýllary beýleki tarapa göçürmek beýleki bukjany täzeleýär.
- *Saýlawy aýyrmak* şol faýllaryň belgilerini aýyrýar.
- *Penjirede, rekursiw* bukjalary içindäkileri bilen deňeşdirýär we Sinhronlamak penjiresini açýar.

## Sinhronlamak

Sinhronlamak penjiresi diňe bir tarapda bolan ýa-da tapawutlanýan her faýly sanawlaýar, çep paneliň bukjasy çepde. Her hatarda bir hereket bar: saga göçürmek, çepe göçürmek, pozmak ýa-da geçmek. Penjire birini teklip edýär, *Sinhronlamak* menýusy ony kursordaky hatar üçin ýa-da ähli hatarlar üçin birbada üýtgedýär.

![Sinhronlamak penjiresi: tapawutly üç faýl, her biri göçüriljek ugry we iki tarapdaky ölçegleri we senesi bilen](shots/synchronize.svg)

- *Sinhronlamak*, `F5`, hereketleri öňürti soraýyp ýerine ýetirýär.
- *Faýllary deňeşdirmek*, `Enter` ýa-da `F3`, hatardaky iki faýly ýanaşyk görkezýär.
- *Täzeden deňeşdirmek*, `Ctrl+R`, iki bukjany hem täzeden okaýar.
- *Diňe çepdäkini görkez*, *Diňe sagdakyny görkez*, *Tapawutlyny görkez* we *Deňi görkez* haýsy hatarlaryň sanawlanýandygyny saýlaýar.
- *Agaç görnüşi*, `Ctrl+T`, hatarlary bukjalaryň agajy hökmünde sanawlaýar.
- *Parametrler* faýllaryň nähili deňeşdirilýändigini we haýsy faýllara seredilýändigi üçin [faýl maskasyny](panels.md#faýl-maskalary) kesgitleýär.

### Parametrler

Sinhronlamak penjiresindäki *Parametrler* nämäniň we nähili deňeşdirilýändigini kesgitleýär. *OK* iki bukjany täzeden deňeşdirýär.

- *Faýl maskasy* seredilýän faýllary saýlaýar; boş bolsa hemmesini deňeşdirýär. Nagyşlar `;` bilen bölünýär. Nagyşyň öňündäki `-` onuň faýllaryny çykarýar, ondan soňky `/` bukjalaryň adyny berýär: `*.py;-.git/`.
- *Wagtlar deň* iki wagtyň nähili ýakyn bolmalydygyny aýdýar: *Takyk, sekunda çenli*, *2 sekundyň içinde (FAT)* ýa-da *Minudyň içinde (FTP)*.
- *Ýa-da takyk bir sagat tapawut* bir sagat tapawutly wagtlary hem deň hasaplaýar, tomusky wagt üýtgemegi FAT diskine şeýle edýär.
- *Asimmetrik: sag tarap çepiň nusgasy bolýar* diňe sag tarapda bar bolany pozmagy we tapawutly her faýly haýsysy täze bolsa-da saga göçürmegi teklip edýär.

## Faýllary deňeşdirmek

*Faýl > Faýllary deňeşdirmek* iki faýly tapawutlary bellenen halda ýanaşyk görkezýär. Ol işjeň paneliň iki bellenen faýlyny alýar. Hiç biri bellenmedik bolsa, kursordaky faýly we beýleki panelde şol atly faýly, ýa-da şol atly faýl ýok bolsa, beýleki paneliň kursordaky faýlyny alýar.

![Faýlyň iki wersiýasy ýanaşyk, üýtgän we goşulan setirler bellenen](shots/compare-files.svg)
