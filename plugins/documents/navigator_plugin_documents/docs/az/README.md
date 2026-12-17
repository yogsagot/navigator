# Sənədlər

documents plagini F3-ə kitabları, ofis sənədlərini, notebook-ları, reStructuredText və PDF fayllarını oxumağa imkan
verir. Onlar baxışın *Markup görünüşü* rejimində açılır və HTML səhifəsi kimi düzülür: başlıqlar, abzaslar,
siyahılar, çərçivə simvolları ilə çəkilmiş cədvəllər və keçə biləcəyiniz linklər. `Shift+F3` və ya
`Bax > Markup görünüşü` faylın öz baytlarına qayıdır.

| Fayllar | Nə göstərilir |
|---|---|
| `.epub` | EPUB kitabı: onun adı, sonra oxuma ardıcıllığı ilə hər fəsil |
| `.docx`, `.docm`, `.dotx`, `.dotm` | Word sənədi: başlıqlar, nömrəli və markerli siyahılar, cədvəllər, qalın və kursiv, linklər, sonra səhifəaltı və son qeydlər |
| `.odt`, `.ott` | OpenDocument mətni: başlıqlar, siyahılar, cədvəllər, linklər, sonra qeydlər |
| `.ods`, `.ots` | OpenDocument cədvəli: hər vərəq bir başlıq və xanalarının göstərdiyinin cədvəli kimi, ən çox 2000 sətir və 256 sütun |
| `.odp`, `.otp` | OpenDocument təqdimatı: hər slayd bir başlıq və onun mətni kimi |
| `.fb2`, `.fb2.zip` | FictionBook kitabı: adı, müəllifləri, annotasiyası, sonra fəsilləri, şeirləri və epiqrafları |
| `.ipynb` | Jupyter notebook-u: onun Markdown xanaları, nüvənin dilində rənglənmiş hər kod xanası və xananın çap etdikləri |
| `.rst`, `.rest` | reStructuredText səhifəsi: bölmələr, siyahılar, cədvəllər, hərfi bloklar və linklər, docutils ilə oxunur |
| `.pdf` | PDF-in mətni, səhifə-səhifə, pypdf ilə oxunur. Şəkillər buraxılır və `F7` PDF-in mətnini tapmır, çünki o, faylın içində sıxılmış şəkildədir |

Mətn prosessorunun düzdüyü şeylər — şriftlər, səhifə keçidləri, şəkillər, sütunlar — göstərilmir; şəklin təsviri
varsa, şəkil kvadrat mötərizədə həmin təsvir kimi görünür. 64 MiB-a qədər olan fayl açılır; yalnız onun mətni oxunur.

Adının dediyi şey olmayan və ya zədələnmiş fayl səbəbini deyən səhifə kimi açılır. Şifrələnmiş sənəd, eləcə də
hissələri faylın saxladığından qat-qat çox həcmə açılacaq sənəd də belə açılır.

## Parametrlər

*Seçimlər > Parametrlər > Sənədlər* F3-ün reStructuredText və PDF fayllarını tərtib olunmuş halda göstərib-göstərmədiyini
və hər formatın hansı fayl adlarını götürdüyünü `;` ilə ayrılmış maskalar kimi təyin edir. Söndürülmüş format faylın öz
mətni kimi açılır. Dəyişikliklər F3-ün açdığı növbəti fayldan qüvvəyə minir.
