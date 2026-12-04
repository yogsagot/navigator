# Müqayisə

## Qovluqları müqayisə

*Panel > Qovluqları müqayisə et* iki panelin fayllarını ada görə müqayisə edir.

![Qovluqları müqayisə et pəncərəsi: nəyin müqayisə ediləcəyi və fərqli fayllarla nə ediləcəyi](shots/compare-directories.svg)

- *Ölçünü müqayisə et*, *Vaxtı müqayisə et*, *Atributları müqayisə et* və *Məzmunu müqayisə et* eyni adlı iki faylın
  nəyə görə eyni sayılacağını seçir. Yalnız *Məzmunu müqayisə et* faylları oxuyur və daha çox vaxt aparır.
- *Seç* hər paneldə digərində cütü olmayan faylları işarələyir. İşarələnmiş faylları o biri tərəfə kopyalamaq digər
  qovluğu aktuallaşdırır.
- *Seçimi ləğv et* əvəzində həmin faylların işarəsini götürür.
- *Pəncərə, rekursiv* qovluqları içindəkilərlə birlikdə müqayisə edir və Sinxronlaşdır pəncərəsini açır.

## Sinxronlaşdırma

Sinxronlaşdır pəncərəsi yalnız bir tərəfdə olan və ya fərqlənən hər faylı siyahılayır, sol panelin qovluğu solda.
Hər sətrin bir əməli var: sağa kopyalamaq, sola kopyalamaq, silmək və ya buraxmaq. Pəncərə birini təklif edir,
*Sinxronlaşdır* menyusu isə onu kursorun altındakı sətir və ya bütün sətirlər üçün dəyişir.

![Sinxronlaşdır pəncərəsi: fərqlənən üç fayl, hər birinin kopyalanacağı istiqamət, hər iki tərəfdə ölçülər və tarixlər](shots/synchronize.svg)

- *Sinxronlaşdır*, `F5`, əməlləri əvvəlcə soruşaraq yerinə yetirir.
- *Faylları müqayisə et*, `Enter` və ya `F3`, sətrin iki faylını yan-yana göstərir.
- *Yenidən müqayisə et*, `Ctrl+R`, hər iki qovluğu yenidən oxuyur.
- *Yalnız solu göstər*, *Yalnız sağı göstər*, *Fərqliləri göstər* və *Eynilərini göstər* hansı sətirlərin
  siyahılanacağını seçir.
- *Ağac görünüşü*, `Ctrl+T`, sətirləri qovluqlar ağacı kimi siyahılayır.
- *Seçimlər* faylların necə müqayisə ediləcəyini və hansı fayllara baxılacağı üçün [fayl maskasını](panels.md#fayl-maskaları)
  təyin edir.

### Seçimlər

Sinxronlaşdır pəncərəsindəki *Seçimlər* nəyin və necə müqayisə ediləcəyini təyin edir. *OK* hər iki qovluğu yenidən
müqayisə edir.

- *Fayl maskası* baxılacaq faylları seçir; boşdursa, hər şeyi müqayisə edir. Nümunələr `;` ilə ayrılır. Nümunədən
  əvvəlki `-` onun fayllarını kənarda qoyur, nümunədən sonrakı `/` qovluqları göstərir: `*.py;-.git/`.
- *Vaxtlar eynidir* iki vaxtın nə qədər yaxın olmalı olduğunu bildirir: *Dəqiq, saniyəsinə qədər*, *2 saniyə daxilində
  (FAT)* və ya *Bir dəqiqə daxilində (FTP)*.
- *Və ya düz bir saat fərq* bir saat fərqli vaxtları da eyni sayır; yay vaxtına keçid FAT diskinə bunu edir.
- *Asimmetrik: sağ solun nüsxəsi olur* yalnız sağ tərəfdə olanı silməyi və fərqlənən hər faylı, hansının daha yeni
  olmasından asılı olmayaraq, sağa kopyalamağı təklif edir.

## Faylları müqayisə

*Fayl > Faylları müqayisə et* iki faylı fərqləri qeyd olunmaqla yan-yana göstərir. O, aktiv panelin iki işarələnmiş
faylını götürür. Heç biri işarələnməyibsə, kursorun altındakı faylı və digər paneldəki eyni adlı faylı, belə fayl
yoxdursa, digər panelin kursoru altındakı faylı götürür.

![Faylın iki versiyası yan-yana, dəyişdirilmiş və əlavə edilmiş sətirlər qeyd olunub](shots/compare-files.svg)
