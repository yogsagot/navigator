# Veb paylaşım

Veb paylaşım plagini faylları eyni şəbəkədəki telefona, planşetə və ya başqa kompüterə kabelsiz, buludsuz və
tətbiqsiz göndərir: Navigator faylları müvəqqəti veb səhifədə təqdim edir, digər cihaz isə QR kodu skan edərək onu
açır.

## Paylaşma

Faylları (və qovluqları) seçin və `Utilitlər > Plaginlər > Vebdə paylaş...` və ya sağ klik menyusunda (*Plaginlər*
altında) *Şəbəkədə paylaş...* seçin. Pəncərə açılır, orada:

- QR kod: səhifəni açmaq üçün onu telefonun kamerası ilə skan edin;
- ünvan, başqa kompüterin brauzerinə yazmaq üçün (*Ünvanı kopyala* onu mübadilə buferinə qoyur);
- nəyinsə neçə dəfə endirildiyi, başlıqda və ünvanın yanında.

Səhifə paylaşılanı sadalayır: endirmək üçün hər fayl, hər qovluq içindəkilərin zip-i kimi və birdən çox olduqda hamısı
bir zip kimi. Paylaşımı bitirmək üçün pəncərəni bağlayın və ya *Dayandır* düyməsini basın; Navigator bağlananda da
bitir. Paylaşım gedərkən Navigator-da işləməyə davam edə bilərsiniz.

## Təhlükəsizlik barədə bilməli olduqlarınız

- Ünvanda təsadüfi kod var. Onsuz – və ya səhv kodla – gələn cihaz *not found* alır və heç vaxt başqa heç nə təqdim
  edilmir: yalnız sizin seçdikləriniz, heç vaxt kompüterin başqa faylları. Paylaşılan qovluqdakı ondan kənara aparan
  keçid onun zip-inə daxil edilmir.
- Paylaşım yalnız lokal şəbəkədədir və yalnız pəncərəsi açıq olduqca davam edir.
- Səhifə adi HTTP-dir, HTTPS deyil: eyni şəbəkədə ünvanı görən hər kəs faylları götürə bilər. Ondan etibar etdiyiniz
  şəbəkədə istifadə edin (evdə, kafenin Wi-Fi-ında yox).
- Bu kompüterdəki firewall digər cihazları buraxmaya bilər: ünvanda göstərilən porta icazə verin və ya sabit port təyin
  edin (aşağıda) və ona icazə verin.

## Faylların qəbulu

`allow_upload` yandırılıbsa, səhifədə həm də *Send files here* (faylları bura göndərin) var: telefondan göndərilən
fayllar panelin qovluğuna öz adları ilə düşür (ad tutulubsa, nömrələnir), hər biri limitdən böyük olmamaqla. Əvvəlcə
söndürülüb.

## Parametrlər

`navigator.ini` faylında, `[plugin_share]` altında:

| Parametr | Nə edir |
|---|---|
| `allow_upload` | Səhifə ona göndərilən faylları qəbul edir (əvvəlcə söndürülüb) |
| `max_upload_mib` | Göndərilə bilən ən böyük fayl, MiB ilə (2048) |
| `address` | Paylaşımın ünvanı; boşdursa, bu kompüterin lokal şəbəkədəki ünvanı |
| `port` | Port; 0 (əvvəlcə) – istənilən boş port |

QR kod üçün `segno` Python paketi lazımdır; onsuz pəncərə yalnız ünvanı göstərir.
