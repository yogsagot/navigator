# API müştərisi

![API müştərisində sorğu: metod və URL, mühit, sorğunun səhifələri və geri gələn JSON](shots/api-request.svg)

API müştərisi HTTP sorğuları göndərir və geri gələni göstərir, Postman və Bruno kimi. Sorğuları Bruno-nun saxladığı
kimi saxlayır: **kolleksiya** içində `bruno.json` faylı olan qovluqdur, hər sorğu isə orada bir `.bru` mətn faylıdır;
beləliklə kolleksiyanı paneldə gəzmək, git-də saxlamaq və Bruno-da da açmaq olar.

`.bru` faylı üzərində `Enter` sorğunu öz pəncərəsində açır. Qalanı *Utilitlər > Plaginlər > API müştərisi*
menyusundadır:

| Bənd | Nə edir |
|---|---|
| *Yeni sorğu...* | Panelin qovluğunda, adı bir pəncərədə verilən sorğu. Heç bir kolleksiyada olmayan qovluq kolleksiyaya çevrilir |
| *cURL idxal et...* | Yapışdırılmış `curl` əmri, yeni sorğu kimi açılır |
| *Postman idxal et...* | Postman kolleksiyası (v2.1), panelin qovluğunda yeni qovluqda kolleksiyaya çevrilir |
| *OpenAPI idxal et...* | OpenAPI 3 sənədi (JSON və ya YAML) kolleksiyaya çevrilir: hər əməliyyat üçün bir sorğu, hər teq üçün bir qovluq, hər server üçün bir mühit |
| *Mühitlər...* | Panelin içində olduğu kolleksiyanın mühitləri |
| *Tarixçə...* | Göndərilənlər, ən yenisi əvvəldə |

## Sorğu pəncərəsi

Yuxarı sətirdə metod, URL və *Göndər* var; onun altındakı sətirdə sorğunun `{{variables}}` dəyişənlərinin
doldurulduğu **mühit**. Onların altında sorğunun səhifələri yerləşir:

- *Parametrlər*: sorğu sətri (query). URL-i izləyir, URL də onu izləyir.
- *Başlıqlar*: sorğunun öz başlıqları. Qovluqlarının və kolleksiyanın başlıqları (`folder.bru`, `collection.bru`)
  göndərilərkən əlavə olunur, sorğunun özününkü üstün tutulur.
- *Gövdə*: növü -- yoxdur, JSON, mətn, XML, URL ilə kodlanmış forma və ya multipart forma -- və redaktordakı mətni,
  yaxud sahələri. Dəyəri `@file(path)` olan multipart sahəsi həmin faylı göndərir.
- *Kimlik yoxlaması*: yoxdur, *inherit* (qovluğunku və ya kolleksiyanınkı), Basic, Bearer, başlıqda və ya sorğu
  sətrində API açarı, yaxud tokeni bir dəfə alınıb müddəti bitənə qədər saxlanan OAuth2 müştəri etimadnamələri.
- *Dəyişənlər*: sorğunun öz dəyişənləri.

Sətirlərdən ibarət səhifədə `Ins` sətir əlavə edir, `Enter` onu redaktə edir, `Del` silir, `Space` isə onu
göndərilən ilə saxlanılan, lakin göndərilməyən arasında dəyişir; siyahının yanındakı düymələr də eyni şeyi edir.

Səhifələrin altında geri gələn göstərilir: status, çəkdiyi vaxt və ölçü, sonra gövdə -- JSON girintili və rəngli,
Markdown və HTML `F3`-ün göstərdiyi kimi -- və başlıqlar. Heç nəyin təyin etmədiyi dəyişənin adı mühitin yanında
göstərilir və yazıldığı kimi göndərilir.

| Düymə | Nə edir |
|---|---|
| `Ctrl+Enter` | Sorğunu göndərir. *Sorğu > Dayandır* onu dayandırır |
| `F2` | Sorğunu öz `.bru` faylında saxlayır. Heç vaxt saxlanmamış sorğu ad soruşur |
| `F3` | Cavabın gövdəsi baxış pəncərəsində |
| `Shift+F3` | JSON gövdəsi `F3`-ün məlumat ağacı kimi |
| `Shift+F2` | Cavabın gövdəsini fayla saxlayır |

*Sorğu > cURL kimi kopyala* sorğunu dəyişənləri doldurulmuş və kimlik yoxlaması əlavə olunmuş `curl` əmri kimi
mübadilə buferinə qoyur. Saxlama pəncərənin göstərmədiyini də qoruyur: Bruno-da yaradılmış kolleksiya API
müştərisinin işə salmadığı skriptlərini və testlərini saxlayır.

## Dəyişənlər və mühitlər

URL-dəki, başlıqdakı, sahədəki və ya gövdədəki `{{name}}` sorğu göndəriləndə onu təyin edən bunlardan birincisindən
doldurulur: sorğunun öz dəyişənləri, qovluqlarınınkı (ən yaxını əvvəl), seçilmiş mühit, sonra kolleksiyanın özününkü.
`{{process.env.NAME}}` əvvəlcə `bruno.json`-un yanındakı `.env` faylını, sonra Navigator-un öz mühitini oxuyur.

*Mühitlər...* kolleksiyanın mühitlərini (`environments/NAME.bru`) və hər birinin dəyişənlərini sadalayır. *Sirr*
kimi işarələnmiş dəyişən dəyərini iş masasının açar dəstəsində saxlayır, heç vaxt faylda yox: fayl yalnız onun adını
çəkir, beləliklə kolleksiyanı parolları və tokenləri olmadan paylaşmaq olar. Açar dəstəsi yoxdursa, sirrin dəyərini
eyni adla `.env` faylına yazın.

## Tarixçə

Göndərilən hər sorğu geri aldığı ilə birlikdə saxlanır. *Tarixçə...* onları sadalayır; filtr içinə yazılanı olan
sətirləri saxlayır. `Enter` sorğunu göndərildiyi kimi, saxlanmamış və cavabı göstərilmiş halda açır; `F3` cavabı
göstərir; `Del` yazını silir. *Seçimlər > Parametrlər* bölməsinin *Başlanğıc* səhifəsindəki *Tarixçəni təmizlə* Navigator-un öz tarixçələri kimi onu da hər başlanğıcda boşaldır.

## Panellərdə

*Sütunları qur* pəncərəsində işarələnmiş *Metod* sütunu hər sorğunun metodunu adının yanında göstərir. `.bru` faylı
üzərində sağ klik *API müştərisində aç* və *cURL kimi kopyala* bəndlərini təklif edir; sorğu yazıldığı kimi.

## Parametrlər

*Seçimlər > Parametrlər > API müştərisi* gözləmə həddini, yönləndirmələrin izlənib-izlənməməsini və sertifikatların
yoxlanıb-yoxlanmamasını, oxunan ən böyük cavab gövdəsini, tarixçənin neçə sorğu saxladığını və `.bru` faylı üzərində
`Enter`-in onu burada açıb-açmamasını ehtiva edir. Plagin `httpx` tələb edir; o olmadan heç nə göndərilmir və sorğu
pəncərəsi nəyin quraşdırılmalı olduğunu deyir.
